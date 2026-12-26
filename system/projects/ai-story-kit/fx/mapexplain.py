"""mapexplain.py - a whole map explainer from ONE json: one drifting map camera, country fills, landing labels, numbered
chapters, arrows, pins, strips, one-line captions. Technique measured from @mapwise01 DagGoFTp_P7 (see
skills/tal-video-editor/formats/map-explainer.md for the numbers, the script skeleton and the JSON of every device).

  PYTHONUTF8=1 python fx/mapexplain.py SPEC.json OUT.mp4            render (video + sound when the spec has "vo")
  ... SPEC.json OUT.mp4 --range 3.0 5.5                             only those seconds, silent
  ... SPEC.json OUT.jpg --still 1.2,3.4,6.0 [--width 360]           stills side by side
  ... SPEC.json --check                                             which places every fill really draws, caption widths, times

Map: NASA Blue Marble shaded relief + bathymetry as web-mercator tiles from NASA GIBS (z0-z8, 500 m), graded here to the
teal "satellite" or the dark grey look, cached on A:. Borders: Natural Earth 10m admin-0. Both public domain (README.md).
Times: seconds, or "@word", "@word#2", "@word-0.3", "@word.end+0.1" looked up in the narration's words.json.
"""
import colorsys, ctypes, json, math, os, pickle, re, subprocess, sys, time, urllib.request
from collections import OrderedDict
os.environ.setdefault("OMP_NUM_THREADS", "2"); os.environ.setdefault("NUMBA_NUM_THREADS", "1")
HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.environ.get("MAPDATA", "A:/CLAUDE WORK/The_Social_Accords/_tools/mapdata")
os.environ.setdefault("NUMBA_CACHE_DIR", DATA + "/numba")
import cv2
import numpy as np
from numba import njit
from PIL import Image, ImageDraw, ImageFilter, ImageFont
cv2.setNumThreads(2)

W, H, FPS = 1080, 1920, 30
GIBS = "https://gibs.earthdata.nasa.gov/wmts/epsg3857/best/BlueMarble_ShadedRelief_Bathymetry/default/GoogleMapsCompatible_Level8/{z}/{y}/{x}.jpeg"
NE = "https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/{}.geojson"
WF = "C:/Windows/Fonts/"; TF = os.path.join(HERE, "../tal/fonts/")
FONTS = {"label": (os.path.join(HERE, "fonts/Poppins-Bold.ttf"), None), "serif": (WF + "timesbd.ttf", None), "serif-r": (WF + "times.ttf", None),
         "caption": (TF + "Inter.ttf", 640), "strip": (TF + "EBGaramond.ttf", 560), "italic": (WF + "timesi.ttf", None)}


# ------------------------------------------------------------------ small maths
def clamp(x, a=0.0, b=1.0): return a if x < a else b if x > b else x
def smooth(u): u = clamp(u); return u * u * (3 - 2 * u)
def eout(u): u = clamp(u); return 1 - (1 - u) ** 3
def back(u, s=1.5): u = clamp(u) - 1; return 1 + (s + 1) * u ** 3 + s * u ** 2
def lerp(a, b, u): return a + (b - a) * u
def bgr(c):
    c = c.lstrip("#"); return tuple(int(c[i:i + 2], 16) for i in (4, 2, 0))
def merc(lon, lat): return (lon + 180) / 360, (1 - math.asinh(math.tan(math.radians(clamp(lat, -85.05, 85.05)))) / math.pi) / 2


# ------------------------------------------------------------------ pixel ops (numba, one thread)
@njit(cache=True, fastmath=True)
def px_fill(d, m, src, shade, op):
    for y in range(d.shape[0]):
        for x in range(d.shape[1]):
            a = m[y, x]
            if a:
                k = a * op / 255.0; s = shade[y, x] / 255.0
                for c in range(3): d[y, x, c] = int(d[y, x, c] * (1 - k) + src[y, x, c] * s * k)
@njit(cache=True, fastmath=True)
def px_color(d, m, b, g, r, op):
    col = (b, g, r)
    for y in range(d.shape[0]):
        for x in range(d.shape[1]):
            a = m[y, x]
            if a:
                k = a * op / 255.0
                for c in range(3): d[y, x, c] = int(d[y, x, c] * (1 - k) + col[c] * k)
@njit(cache=True, fastmath=True)
def px_glow(d, m, b, g, r, op):
    col = (b / 255.0, g / 255.0, r / 255.0)
    for y in range(d.shape[0]):
        for x in range(d.shape[1]):
            a = m[y, x]
            if a:
                k = min(1.0, a * op / 255.0)
                for c in range(3):
                    v = d[y, x, c] / 255.0                              # screen, with a little cover so it shows on bright sand
                    v = v * (1 - 0.55 * k); d[y, x, c] = int(255 * (1 - (1 - v) * (1 - col[c] * k)))
@njit(cache=True, fastmath=True)
def px_mul(d, m):
    for y in range(d.shape[0]):
        for x in range(d.shape[1]):
            k = m[y, x]
            for c in range(3): d[y, x, c] = int(d[y, x, c] * k) >> 8
@njit(cache=True, fastmath=True)
def px_rgba(d, s, op):
    for y in range(d.shape[0]):
        for x in range(d.shape[1]):
            a = s[y, x, 3]
            if a:
                k = 1 - a * op / 255.0
                for c in range(3): d[y, x, c] = min(255, int(d[y, x, c] * k + s[y, x, c] * op))
@njit(cache=True, fastmath=True)
def px_tint(s, b, g, r, gain, floor):
    out = np.empty_like(s); col = (b, g, r)
    for y in range(s.shape[0]):
        for x in range(s.shape[1]):
            l = (s[y, x, 0] * 29 + s[y, x, 1] * 150 + s[y, x, 2] * 77) / 65280.0
            k = min(1.25, floor + l * gain)
            for c in range(3): out[y, x, c] = min(255, int(col[c] * k))
    return out


# ------------------------------------------------------------------ map tiles
class Tiles:
    def __init__(self, look):
        self.look, self.mem, self.last = look, OrderedDict(), None
        self.fill = np.array([44, 32, 4] if look == "sat" else [6, 5, 5], np.uint8)

    def raw(self, z, x, y):
        p = f"{DATA}/tiles/{z}/{x}_{y}.jpg"
        if not os.path.exists(p):
            os.makedirs(os.path.dirname(p), exist_ok=True)
            for k in range(5):
                try:
                    b = urllib.request.urlopen(urllib.request.Request(GIBS.format(z=z, x=x, y=y), headers={"User-Agent": "map-render"}), timeout=30).read()
                    open(p + ".part", "wb").write(b); os.replace(p + ".part", p); break
                except Exception as e:
                    if k == 4: raise SystemExit(f"tile {z}/{x}/{y}: {e}")
                    time.sleep(1.5 * (k + 1))
        return cv2.imread(p)

    def grade(self, im):
        a = im.astype(np.float32); b, g, r = a[..., 0], a[..., 1], a[..., 2]
        wat = np.clip((b - np.maximum(r, g) - 2) / 16, 0, 1)
        if self.look == "sat":
            xs = [15, 45, 80, 110, 135, 170, 230]                       # sea floor brightness -> the reference's teal ramp
            sea = np.dstack([np.interp(b, xs, v) for v in ([38, 54, 74, 100, 122, 142, 190], [26, 42, 62, 90, 116, 140, 190], [8, 14, 22, 36, 54, 84, 160])])
            l = (b * .11 + g * .59 + r * .30)[..., None]
            land = l + (a - l) * np.array([0.86, 0.84, 0.86], np.float32)
            land = land * np.array([.90, .99, 1.02], np.float32); land = 255 * np.clip(land / 255, 0, 1) ** 0.92 * 1.08
            out = land * (1 - wat[..., None]) + sea * wat[..., None]
        else:
            l = b * .11 + g * .59 + r * .30
            land = 18 + 108 * np.clip(l / 215, 0, 1) ** 0.95
            v = land * (1 - wat) + (4 + l * .10) * wat
            out = np.dstack([v * 1.02, v, v])
        return np.clip(out, 0, 255).astype(np.uint8)

    def tile(self, z, x, y):
        k = (z, x, y)
        if k in self.mem: self.mem.move_to_end(k); return self.mem[k]
        t = self.grade(self.raw(z, x, y)); self.mem[k] = t
        if len(self.mem) > 520: self.mem.popitem(last=False)
        return t

    def draw(self, cam):
        n = clamp(math.ceil(math.log2(cam.S / 256) - 0.35), 0, 8); z = int(n); N = 2 ** z; q = 256 * N
        c = cam.corners() * q
        x0, y0 = np.floor(c.min(0) / 256).astype(int); x1, y1 = np.floor(c.max(0) / 256).astype(int)
        y0, y1 = max(-1, y0), min(N, y1)
        key = (z, x0, y0, x1, y1)
        if self.last and self.last[0] == key: st = self.last[1]
        else:
            st = np.empty(((y1 - y0 + 1) * 256, (x1 - x0 + 1) * 256, 3), np.uint8); st[:] = self.fill
            for ty in range(max(0, y0), min(N - 1, y1) + 1):
                for tx in range(x0, x1 + 1): st[(ty - y0) * 256:(ty - y0 + 1) * 256, (tx - x0) * 256:(tx - x0 + 1) * 256] = self.tile(z, tx % N, ty)
            self.last = (key, st)
        A = cam.M[:, :2] / q; M = np.column_stack([A, cam.M[:, 2] + cam.M[:, :2] @ np.array([x0, y0]) / N])
        up = cam.S / q
        f = cv2.warpAffine(st, M, (W, H), flags=cv2.INTER_CUBIC if up > 1.15 else cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        amt = (0.55 if self.look == "sat" else 0.9) * (1 if up < 1.4 else 1.25)
        return cv2.addWeighted(f, 1 + amt, cv2.GaussianBlur(f, (0, 0), 2.2 * max(1, min(3, up))), -amt, 0)


class Cam:
    def __init__(self, lon, lat, w, rot=0.0, cy=0.47):
        self.lon, self.lat, self.w, self.rot = lon, lat, w, rot
        self.S = W / w * 360; self.X = np.array(merc(lon, lat)); a = math.radians(rot)
        R = np.array([[math.cos(a), -math.sin(a)], [math.sin(a), math.cos(a)]]) * self.S
        self.M = np.column_stack([R, np.array([W / 2, H * cy]) - R @ self.X]); self.Ri = np.linalg.inv(R)

    def corners(self): return (np.array([[0, 0], [W, 0], [W, H], [0, H]], float) - self.M[:, 2]) @ self.Ri.T
    def pts(self, X): return X @ self.M[:, :2].T + self.M[:, 2]
    def ll(self, lon, lat): return self.pts(np.array(merc(lon, lat)))


class Camera:
    """keys: {"t": arrival, "dur": move length, "at": [lon, lat], "w": degrees across, "rot": deg, "cut": true, "hop": log zoom-out on the way}"""
    def __init__(self, keys, T, cy):
        self.k, self.cy = [dict(x, t=T(x["t"])) for x in keys], cy

    def after(self, k, t):                                      # it never stops: +2.4 % zoom a second, a hair of rotation
        d = max(0.0, t - k["t"]); return [k["at"][0], k["at"][1], k["w"] * math.exp(-k.get("drift", .024) * d), k.get("rot", 0) + k.get("drot", .35) * d]

    def state(self, t):
        i = 0
        for j, k in enumerate(self.k):
            if t >= (k["t"] - (0 if k.get("cut") or j == 0 else k.get("dur", .9))) - 1e-6: i = j
        k = self.k[i]
        if i == 0 or k.get("cut") or t >= k["t"]: return self.after(k, t)
        d = k.get("dur", .9); a = self.after(self.k[i - 1], k["t"] - d); u = smooth((t - k["t"] + d) / d)
        w = math.exp(lerp(math.log(a[2]), math.log(k["w"]), u)); f = u
        if abs(math.log(k["w"] / a[2])) > .15: f = (w - a[2]) / (k["w"] - a[2])     # zoom towards / away from a fixed point
        A, B = merc(a[0], a[1]), merc(*k["at"]); X, Y = lerp(A[0], B[0], f), lerp(A[1], B[1], f)
        return [X * 360 - 180, math.degrees(math.atan(math.sinh(math.pi * (1 - 2 * Y)))), w * math.exp(k.get("hop", 0) * math.sin(math.pi * u)), lerp(a[3], k.get("rot", 0), u)]

    def at(self, t): return Cam(*self.state(t), self.cy)


# ------------------------------------------------------------------ borders
class Geo:
    def __init__(self):
        p = f"{DATA}/ne10.pkl"
        if not os.path.exists(p):
            out = {}
            for key, f in (("c", "ne_10m_admin_0_countries"), ("d", "ne_10m_admin_0_disputed_areas")):
                s = f"{DATA}/src/{f}.geojson"
                if not os.path.exists(s): os.makedirs(os.path.dirname(s), exist_ok=True); urllib.request.urlretrieve(NE.format(f), s)
                for ft in json.load(open(s, encoding="utf8"))["features"]:
                    q, g = ft["properties"], ft["geometry"]; P = [g["coordinates"]] if g["type"] == "Polygon" else g["coordinates"]
                    rings = [np.array([merc(a[0], a[1]) for a in r]) for poly in P for r in poly]
                    k = q["ADM0_A3"] if key == "c" else "d:" + (q.get("NAME") or q.get("BRK_NAME") or "?")
                    if k in out: out[k]["rings"] += rings
                    else: out[k] = dict(name=q.get("NAME"), cont=q.get("CONTINENT"), rings=rings)
            pickle.dump(out, open(p, "wb"))
        self.g = pickle.load(open(p, "rb")); self.by = {v["name"].lower(): k for k, v in self.g.items() if v["name"] and not k.startswith("d:")}

    def key(self, n):
        k = n if n in self.g else self.by.get(n.lower())
        if not k: raise SystemExit(f"no country called {n!r} in Natural Earth (use the A3 code or the NE name)")
        return k

    def shape(self, sp):
        """"ISR" | ["EGY", ...] | {"countries": [...], "continent": "Africa", "add": ["d:West Bank"], "cut": ["d:..."], "box": [lon0, lat0, lon1, lat1]}
        box keeps only the parts inside it (France without its overseas land, for example)"""
        if isinstance(sp, str): sp = [sp]
        if isinstance(sp, list): sp = {"countries": sp}
        ks = [self.key(n) for n in sp.get("countries", [])] + [k for k, v in self.g.items() if sp.get("continent") and v["cont"] == sp["continent"] and not k.startswith("d:")] + sp.get("add", [])
        names = [self.g[k]["name"] for k in ks]
        R = [self.g[k]["rings"] for k in ks]
        if sp.get("box"):
            x0, y1 = merc(sp["box"][0], sp["box"][1]); x1, y0 = merc(sp["box"][2], sp["box"][3]); R = [[q for q in rs if x0 <= q[:, 0].mean() <= x1 and y0 <= q[:, 1].mean() <= y1] for rs in R]
        if len(ks) == 1 and not sp.get("cut"): return Shape(R[0], names)
        allp = np.vstack([r for rs in R for r in rs]); lo, hi = allp.min(0), allp.max(0); q = 4600 / (hi - lo).max()
        wh = np.ceil((hi - lo) * q).astype(int) + 9; m = np.zeros((wh[1], wh[0]), np.uint8); I = lambda r: np.round((r - lo) * q * 16 + 64).astype(np.int32)
        for rs in R: a = np.zeros_like(m); cv2.fillPoly(a, [I(r) for r in rs], 255, shift=4); m |= a
        m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((3, 3), np.uint8))
        for k in sp.get("cut", []): cv2.fillPoly(m, [I(r) for r in self.g[k]["rings"]], 0, shift=4)
        cs, _ = cv2.findContours(m, cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE)
        return Shape([(cv2.approxPolyDP(c, .8, True)[:, 0] - 4) / q + lo for c in cs if len(c) > 8], names, parts=[r for rs in R for r in rs])


class Shape:
    def __init__(self, rings, names, parts=None):
        self.names = names; self.rings = sorted([np.asarray(r, float) for r in rings], key=len, reverse=True); self.parts = parts; self.cache = {}
        a = np.vstack(self.rings); self.lo, self.hi = a.min(0), a.max(0)

    def lod(self, S, which="rings"):
        b = (which, int(math.log2(S) * 2))
        if b not in self.cache:
            eps = .5 / S; out = []
            for r in getattr(self, which) or []:
                o = r[0]; s = cv2.approxPolyDP(((r - o) * 1e4).astype(np.float32).reshape(-1, 1, 2), eps * 1e4, True)[:, 0] / 1e4 + o
                if len(s) > 2 and (np.ptp(s, 0).max() * S > 1.5): out.append(s)
            self.cache[b] = out
        return self.cache[b]

    def screen(self, cam, which="rings"):
        c = cam.corners(); lo, hi = c.min(0), c.max(0); L = []
        for r in self.lod(cam.S, which):
            a, b = r.min(0), r.max(0)
            if b[0] > lo[0] and a[0] < hi[0] and b[1] > lo[1] and a[1] < hi[1]: L.append(cam.pts(r))
        return L

    def mask(self, cam):
        m = np.zeros((H, W), np.uint8); L = self.screen(cam)
        if L: cv2.fillPoly(m, [np.round(p * 16).astype(np.int32) for p in L], 255, cv2.LINE_AA, 4)
        return m, L


# ------------------------------------------------------------------ helpers that draw on the frame
def bbox(m, pad=0):
    x, y, w, h = cv2.boundingRect(m)
    return (max(0, x - pad), max(0, y - pad), min(W, x + w + pad), min(H, y + h + pad)) if w else None

def blur4(m, s):                                                # wide soft blur at quarter size
    k = cv2.resize(m, None, fx=.25, fy=.25, interpolation=cv2.INTER_AREA); k = cv2.GaussianBlur(k, (0, 0), max(.4, s / 4), borderType=cv2.BORDER_CONSTANT)
    return cv2.resize(k, (m.shape[1], m.shape[0]), interpolation=cv2.INTER_LINEAR)

def on(fr, m, col, op=1.0):
    b = bbox(m)
    if b and op > 0: px_color(fr[b[1]:b[3], b[0]:b[2]], m[b[1]:b[3], b[0]:b[2]], *col, op)

def shadow(fr, m, dx, dy, s, op):
    b = bbox(m, 40)
    if not b: return
    r = m[b[1]:b[3], b[0]:b[2]]; r = cv2.warpAffine(r, np.float32([[1, 0, dx], [0, 1, dy]]), (r.shape[1], r.shape[0]))
    if s: r = cv2.GaussianBlur(r, (0, 0), s)
    px_color(fr[b[1]:b[3], b[0]:b[2]], r, 0, 0, 0, op)

def poly(m, p, v=255): cv2.fillPoly(m, [np.round(np.asarray(p) * 16).astype(np.int32)], v, cv2.LINE_AA, 4)

def warp(fr_shape, spr, M):
    """sprite -> (clipped box, warped)"""
    h, w = spr.shape[:2]; c = (np.array([[0, 0, 1], [w, 0, 1], [w, h, 1], [0, h, 1]]) @ M.T)
    x0, y0 = np.floor(c.min(0)).astype(int) - 1; x1, y1 = np.ceil(c.max(0)).astype(int) + 1
    x0, y0, x1, y1 = max(0, x0), max(0, y0), min(W, x1), min(H, y1)
    if x1 - x0 < 1 or y1 - y0 < 1: return None, None
    k = math.hypot(M[0, 0], M[1, 0])
    while k < .5 and min(spr.shape[:2]) > 4:
        spr = cv2.resize(spr, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA); sx, sy = w / spr.shape[1], h / spr.shape[0]
        M = np.column_stack([M[:, 0] * sx, M[:, 1] * sy, M[:, 2]]); w, h = spr.shape[1], spr.shape[0]; k *= 2
    A = M.copy(); A[:, 2] -= (x0, y0)
    return (x0, y0, x1, y1), cv2.warpAffine(spr, A, (x1 - x0, y1 - y0), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT)

_f = {}
def font(name, size):
    k = (name, int(size))
    if k not in _f:
        p, wg = FONTS.get(name, (name, None)); f = ImageFont.truetype(p, int(size))
        if wg:
            ax = f.get_variation_axes(); f.set_variation_by_axes([wg if b"eight" in (a["name"] if isinstance(a["name"], bytes) else a["name"].encode()) else a["default"] if "eight" in str(a["name"]) else a["default"] for a in ax])
        _f[k] = f
    return _f[k]


class Glyphs:
    """one line of text as separate letters: every letter has a sharp mask, a blurred one (for the fly-in) and a glow"""
    Q = 2
    def __init__(self, text, fname, size, track=0.0, glow=0, rough=0, wob=0, seed=3):
        f = font(fname, size * self.Q); rng = np.random.default_rng(seed); self.size = size; self.ch = []; x = 0.0; q = self.Q
        asc, desc = f.getmetrics(); pad = int((glow * 2.6 + 8) * q)
        for i, c in enumerate(text):
            adv = f.getlength(text[:i + 1]) - f.getlength(text[:i])
            if c != " ":
                w = int(f.getlength(c)) + 2 * pad + int(size * q * .3); h = asc + desc + 2 * pad
                im = Image.new("L", (w, h), 0); ImageDraw.Draw(im).text((pad + size * q * .15, pad), c, font=f, fill=255); m = np.asarray(im).copy()
                if rough:
                    n = cv2.resize(rng.random((h // 5 + 1, w // 5 + 1)).astype(np.float32), (w, h), interpolation=cv2.INTER_CUBIC)
                    m = np.clip((cv2.GaussianBlur(m, (0, 0), rough * q).astype(np.float32) / 255 + (n - .5) * .62 - .43) * 5 * 255, 0, 255).astype(np.uint8)
                y, xx = np.where(m > 200)
                self.ch.append(dict(c=c, i=i, m=m, b=cv2.GaussianBlur(m, (0, 0), size * q * .045), g=self.halo(m, glow * q) if glow else None, solid=m, x=x / q - pad / q - size * .15 + w / q / 2, w=w, h=h,
                                    ink=(float(xx.min()), float(xx.max())) if len(xx) else (0, w), dy=rng.normal(0, wob) * size, dr=rng.normal(0, wob) * 60))
            x += adv + track * size * q
        self.width = (x - track * size * q) / q; self.capmid = (asc - f.getbbox("H", anchor="ls")[3] * 0 - (-f.getbbox("H", anchor="ls")[1]) / 2 + pad) / q

    @staticmethod
    def halo(m, s):
        k = 4; d = cv2.resize(m, None, fx=1 / k, fy=1 / k, interpolation=cv2.INTER_AREA).astype(np.float32)
        a = cv2.GaussianBlur(d, (0, 0), max(.5, s * .28 / k)) * 1.0 + cv2.GaussianBlur(d, (0, 0), s / k) * 2.1
        return cv2.resize(np.clip(a, 0, 255).astype(np.uint8), (m.shape[1], m.shape[0]), interpolation=cv2.INTER_LINEAR)


def text_block(fr, lines, pos, scale, ang, st):
    """lines: [(Glyphs, dx, dy, colour, glow colour, per-letter u list or None, fill)]; pos = screen point of the block's middle; ang in degrees"""
    a = math.radians(ang); R = np.array([[math.cos(a), -math.sin(a)], [math.sin(a), math.cos(a)]]); src = None; jobs = []
    for G, dx, dy, col, gc, U, tex in lines:
        for n, c in enumerate(G.ch):
            u = 1.0 if U is None else U[n]
            if u <= 0: continue
            e = eout(u); k = scale * lerp(.55, 1, e); q = G.Q
            loc = np.array([dx + c["x"] - G.width / 2 + (1 - e) * .28 * G.size, dy + c["dy"] + (1 - e) * .75 * G.size]) * scale
            th = a + math.radians(c["dr"] + (1 - e) * 38); r = np.array([[math.cos(th), -math.sin(th)], [math.sin(th), math.cos(th)]]) * (k / q)
            o = np.asarray(pos) + R @ loc; M = np.column_stack([r, o - r @ np.array([c["w"] / 2, G.capmid * q])]); jobs.append((c, M, u, e, col, gc, tex))
    op = st.get("op", 1.0)
    for c, M, u, e, col, gc, tex in jobs:
        if gc is not None and c["g"] is not None:
            b, g = warp(None, c["g"], M)
            if b: px_glow(fr[b[1]:b[3], b[0]:b[2]], g, *gc, op * e * st.get("glow_op", .95))
    sh = st.get("shadow", .55)
    for c, M, u, e, col, gc, tex in jobs:
        if sh:
            S = M.copy(); S[:, 2] += np.array([.035, .05]) * st["size"] * scale
            b, g = warp(None, c["b"], S)
            if b: px_color(fr[b[1]:b[3], b[0]:b[2]], g, 0, 0, 0, op * sh * e)
    if any(j[6] == "map" for j in jobs): src = cv2.convertScaleAbs(fr, alpha=1.55, beta=62)
    for c, M, u, e, col, gc, tex in jobs:
        spr = c["b"] if u < .72 else c["m"]; blur = st.get("mb")
        if blur:                                                 # letters rushing at the lens: average three shutter positions
            Ms = []
            for f in blur ** np.linspace(0, 1, 7): D = M.copy(); D[:, :2] *= f; D[:, 2] = np.asarray(st["mb_o"]) + (M[:, 2] - st["mb_o"]) * f; Ms.append(D)
            acc = np.zeros((H, W), np.uint16)
            for D in Ms:
                b, g = warp(None, spr, D)
                if b: acc[b[1]:b[3], b[0]:b[2]] += g
            on(fr, (acc // 7).astype(np.uint8), col, op * e); continue
        b, g = warp(None, spr, M)
        if not b: continue
        z = fr[b[1]:b[3], b[0]:b[2]]
        if tex == "map": px_fill(z, g, src[b[1]:b[3], b[0]:b[2]], np.full(g.shape, 255, np.uint8), op * e)
        else: px_color(z, g, *col, op * e)


# ------------------------------------------------------------------ the devices
class El:
    z = 5
    def __init__(self, e, V):
        self.e, self.V = e, V; self.t0 = V.T(e["t"]); self.t1 = V.T(e["end"]) if "end" in e else V.dur + 9; self.z = e.get("z", self.z); self.init()
    def init(self): pass
    def life(self, t, i=.2, o=.25): return clamp((t - self.t0) / i if i else 1) * clamp((self.t1 - t) / o if o else 1)
    def geo(self, cam, at): return cam.ll(*at)
    def pinned(self, cam):                                       # labels are printed on the map: they zoom and turn with it
        r = self.e.get("ref"); k = 1.0; a = 0.0
        if self.e.get("scale", "map") == "map":
            s = self.V.cam.state(self.V.T(r) if r is not None else self.t0 + .6); k = s[2] / cam.w; a = (cam.rot - s[3]) if self.e.get("turn", True) else 0
        return k, a
    def sfx(self): return []


class Fill(El):
    """{"type":"fill","shape":"ISR","color":"#F5C400","style":"flat|tint|gradient|image","in":"grow|rough|fade|flash|stagger|cut","line":"#fff",...}"""
    z = 1
    def init(self):
        e = self.e; self.s = self.V.geo.shape(e["shape"]); self.style = e.get("style", "flat"); self.kind = e.get("in", "grow")
        self.cols = [(self.V.T(a), bgr(c)) for a, c in e["colors"]] if "colors" in e else [(self.t0, bgr(e.get("color", "#F5C400")))]
        rng = np.random.default_rng(e.get("seed", 5)); th = np.linspace(0, 2 * np.pi, 720, False); n = np.zeros(720)
        for k in (range(2, 7) if self.kind != "rough" else list(range(2, 7)) + list(range(18, 150, 3))): n += rng.normal(0, .05 if k < 7 else .011) * np.sin(k * th + rng.uniform(0, 6.3))
        self.blob = np.column_stack([np.cos(th), np.sin(th)]) * (1 + n)[:, None]
        self.o = np.array(merc(*e["from"])) if "from" in e else (self.s.rings[0].min(0) + self.s.rings[0].max(0)) / 2
        self.R = np.linalg.norm(np.array([self.s.lo, self.s.hi, [self.s.lo[0], self.s.hi[1]], [self.s.hi[0], self.s.lo[1]]]) - self.o, axis=1).max() * 1.35
        self.img = None
        if self.style == "image": self.img = flag_or_image(e)
        if self.kind == "stagger": self.subs = [self.V.geo.shape(n) for n in e["shape"]]

    def draw(self, fr, cam, t):
        e, d = self.e, self.e.get("dur", .55); u = (t - self.t0) / d; op = e.get("op", 1.0) * clamp((self.t1 - t) / e.get("out", .3))
        if self.kind == "stagger":
            m = np.zeros((H, W), np.uint8); L = self.s.screen(cam); n = len(self.subs)
            for i, s in enumerate(self.subs):
                k = clamp((t - self.t0 - i * d / n) / .2)
                if k > 0: m = np.maximum(m, (s.mask(cam)[0] * k).astype(np.uint8)) if k < 1 else np.maximum(m, s.mask(cam)[0])
        else: m, L = self.s.mask(cam)
        if not L: return
        if self.kind in ("grow", "rough") and u < 1:
            b = np.zeros((H, W), np.uint8); r = self.R * (smooth(u) if e.get("ease") else clamp(u)) * cam.S; a = math.radians(cam.rot)
            poly(b, self.blob @ np.array([[math.cos(a), math.sin(a)], [-math.sin(a), math.cos(a)]]) * r + cam.pts(self.o)); m = cv2.min(m, b)
        elif self.kind == "fade": op *= clamp((t - self.t0) / .2)
        bx = bbox(m, 60)
        if not bx: return
        x0, y0, x1, y1 = bx; M = m[y0:y1, x0:x1]; F = fr[y0:y1, x0:x1]
        col = self.cols[0][1]
        for (ta, ca), (tb, cb) in zip(self.cols, self.cols[1:]):
            if t >= ta: col = tuple(lerp(a, b, clamp((t - tb) / .18 + 1)) for a, b in zip(ca, cb))
        if len(self.cols) > 1 and t >= self.cols[-1][0]: col = self.cols[-1][1]
        if self.kind == "flash":                                 # fades up to white, then settles in its colour (reference 61.9-62.2 s)
            op *= clamp(u * 3); col = tuple(lerp(255, c, smooth((u - .4) / .6)) for c in col)
        k = e.get("shadow", .5)
        if k: shadow(fr, m, 5, 7, 6, k * op)
        if self.style == "tint": src = px_tint(F, *col, e.get("gain", 1.5), e.get("floor", .32))
        elif self.style == "gradient":
            c2 = bgr(e["color2"]); p = cam.pts(np.array([self.s.lo, self.s.hi])); g = np.clip((np.arange(y0, y1) - p[:, 1].min()) / max(1, np.ptp(p[:, 1])), 0, 1)[:, None]
            src = np.repeat((np.array(col) * (1 - g) + np.array(c2) * g).astype(np.uint8)[:, None], x1 - x0, 1)
        elif self.style == "image":
            ih, iw = self.img.shape[:2]; span = self.s.hi - self.s.lo; q = max(span[0] / iw, span[1] / ih); o = (self.s.lo + self.s.hi) / 2 - np.array([iw, ih]) * q / 2
            A = np.column_stack([cam.M[:, :2] * q, cam.pts(o) - (x0, y0)]); src = cv2.warpAffine(self.img, A, (x1 - x0, y1 - y0), flags=cv2.INTER_AREA, borderMode=cv2.BORDER_REPLICATE)
        else: src = np.empty_like(F); src[:] = np.clip(col, 0, 255).astype(np.uint8)
        i = e.get("inner", .55); shade = np.full(M.shape, 255, np.uint8)
        if i: b = blur4(M, e.get("inner_px", 16)); shade = np.clip(255 * (1 - i) + np.clip(b.astype(np.float32) - 120, 0, 130) * (255 * i / 130), 0, 255).astype(np.uint8)
        px_fill(F, M, src, shade, op)
        if e.get("borders") and self.s.parts:                    # thin inner borders
            l = np.zeros((H, W), np.uint8); [cv2.polylines(l, [np.round(p * 16).astype(np.int32)], True, 255, e.get("borders_px", 2), cv2.LINE_AA, 4) for p in self.s.screen(cam, "parts")]
            on(fr, cv2.min(l, m), bgr(e["borders"]), op * clamp((t - self.t0 - d * .7) / .3))
        if e.get("line", "#FFFFFF"): self.outline(fr, cam, t, L, op, m if u < 1 and self.kind in ("grow", "rough") else None)

    def outline(self, fr, cam, t, L, op, clip):
        e = self.e; l = np.zeros((H, W), np.uint8); zk = clamp((self.s.hi - self.s.lo).max() * cam.S / 800, .5, 1); lw = max(2, round(e.get("line_px", 3) * zk)); tr = e.get("trace")       # trace: [start, dur] draws the border like a pen
        p = 1.0 if not tr else smooth((t - self.V.T(tr[0])) / tr[1])
        if p <= 0: return
        for r in L:
            q = np.vstack([r, r[:1]])
            if tr and p < 1:
                s = np.r_[0, np.cumsum(np.hypot(*np.diff(q, axis=0).T))]; q = q[:max(2, np.searchsorted(s, s[-1] * p))]
            if e.get("dots"):
                s = np.r_[0, np.cumsum(np.hypot(*np.diff(q, axis=0).T))]; at = np.arange(0, s[-1], 15)
                for x, y in zip(np.interp(at, s, q[:, 0]), np.interp(at, s, q[:, 1])):
                    if -9 < x < W + 9 and -9 < y < H + 9: cv2.circle(l, (int(x * 16), int(y * 16)), int(4.2 * 16), 255, -1, cv2.LINE_AA, 4)
            else: cv2.polylines(l, [np.round(q * 16).astype(np.int32)], False, 255, lw, cv2.LINE_AA, 4)
        if clip is not None: l = cv2.min(l, cv2.dilate(clip, np.ones((5, 5), np.uint8)))
        c = bgr(e.get("line", "#FFFFFF")); g = e.get("glow", 0) * zk ** 1.5        # a small shape on screen gets a thinner line and less glow, or the glow eats it
        if g:
            G = cv2.convertScaleAbs(blur4(l, g), alpha=4.2); G2 = cv2.convertScaleAbs(blur4(l, g * 3), alpha=5.5); gc = bgr(e.get("glow_color", e.get("line", "#FFFFFF")))
            px_glow(fr, G2, *gc, .42 * zk * op); px_glow(fr, G, *gc, .75 * op)
        on(fr, l, c, op * e.get("line_op", .95))

    def sfx(self): return [("swell", self.t0, .8)] if self.kind in ("grow", "rough") else [("pop", self.t0, .5)]


def flag_or_image(e):
    if "stripes" in e:                                           # simple flags, with cloth folds
        n = len(e["stripes"]); im = np.zeros((360 if e.get("dir", "h") == "h" else 240, 480, 3), np.float32)
        for i, c in enumerate(e["stripes"]):
            if e.get("dir", "h") == "h": im[i * 360 // n:(i + 1) * 360 // n] = bgr(c)
            else: im[:, i * 480 // n:(i + 1) * 480 // n] = bgr(c)
    else: im = cv2.imread(e["image"]).astype(np.float32)
    if im is None: raise SystemExit("cannot read " + e["image"])
    if e.get("folds", "stripes" in e):
        y, x = np.mgrid[0:im.shape[0], 0:im.shape[1]] / im.shape[1]; w = np.sin(x * 13 + y * 7 + 1.2 * np.sin(y * 6)); im = im * (.84 + .16 * w)[..., None] + 26 * np.clip(w - .72, 0, 1)[..., None]
    return np.clip(im, 0, 255).astype(np.uint8)


class Text(El):
    """{"type":"text","lines":[{"t":"Three Different","size":92},{"t":"Things","glow":"#FF1E46","dx":150}],"at":[lon,lat]|"xy":[.5,.3],"in":"land|scatter|fade|cut","outro":"scatter|fly|fade|cut"}"""
    z = 6
    def init(self):
        e = self.e; L = e["lines"] if "lines" in e else [e]; self.L = []; y = 0; self.kind = e.get("in", "scatter"); self.out = e.get("outro", "scatter")
        for l in L:
            if isinstance(l, str): l = {"text": l}
            s = l.get("size", e.get("size", 90)); gl = l.get("glow", e.get("glow")); g = Glyphs(l["text"], l.get("font", e.get("font", "serif")), s, l.get("track", e.get("track", -.01)), glow=e.get("glow_px", s * .26) if gl else 0)
            self.L.append([g, l.get("dx", 0), y, bgr(l.get("color", e.get("color", "#FFFFFF"))), bgr(gl) if gl else None, None, l.get("fill", e.get("fill"))]); y += s * e.get("lead", .92)
        for x in self.L: x[2] -= (y - s * e.get("lead", .92)) / 2
        q = e.get("quote_color")
        self.q = bgr(q) if q else None; self.size = max(x[0].size for x in self.L); self.n = sum(len(x[0].ch) for x in self.L)
        self.d_in = e.get("dur", .62 if self.kind == "land" else .4); self.d_out = e.get("out", .68 if self.out == "fly" else .3)
        fc = e.get("focus"); self.f = np.zeros(2)                # the point inside a letter that fills the screen when it lands / flies
        if self.kind == "land" or self.out == "fly":
            best = None
            for g, dx, dy, *_ in self.L:
                for c in g.ch:
                    if fc and c["c"] != fc: continue
                    dt = cv2.distanceTransform((c["m"] > 200).astype(np.uint8), cv2.DIST_L2, 5); v = dt.max(); py, px = np.unravel_index(dt.argmax(), dt.shape)
                    if best is None or v > best[0]: best = (v, np.array([dx + c["x"] - g.width / 2 + (px - c["w"] / 2) / g.Q, dy + py / g.Q - g.capmid]))
            self.f = best[1]; self.kmax = min(60.0, 1250 * 2 / max(4, best[0]) )
        if e.get("map_wipe"): self.kind = "cut"

    def draw(self, fr, cam, t):
        e = self.e; k, a = self.pinned(cam) if "at" in e else (1.0, 0.0); a += e.get("rot", 0)
        pos = cam.ll(*e["at"]) + np.array(e.get("off", [0, 0])) * k if "at" in e else np.array(e.get("xy", [.5, .3])) * (W, H)
        st = dict(size=self.size, op=1.0, shadow=e.get("shadow", .6), glow_op=e.get("glow_op", .95)); ui = clamp((t - self.t0) / self.d_in); uo = clamp((self.t1 - t) / self.d_out); s = 1.0
        z = None
        if self.kind == "land" and ui < 1: z = 1 - smooth(ui) if e.get("ease") == "io" else (1 - ui) ** 2.2
        if self.out == "fly" and uo < 1: z = smooth(1 - uo) if uo > .02 else 1.0
        if z is not None:
            ln = math.log(max(3, self.kmax * e.get("fill_screen", .42))); s = math.exp(ln * z); ra = math.radians(a); f = np.array([[math.cos(ra), -math.sin(ra)], [math.sin(ra), math.cos(ra)]]) @ self.f * k
            tgt = lerp(pos + f, np.array([W / 2, H / 2]), min(1, z * 1.6)); pos = tgt - f * s
            v = math.exp(-ln * .085) if .04 < z < .97 else 1.0
            if v < .95: st["mb"], st["mb_o"] = max(.90, v), (W / 2, H / 2)
        if self.kind == "fade": st["op"] *= ui
        if self.out == "fade": st["op"] *= uo
        if e.get("map_wipe"):
            v = self.V.cam.state(max(self.t0, t - .5 / FPS))[2] / self.V.cam.state(t + .5 / FPS)[2]                # zoom ratio of this frame = the shutter
            if abs(math.log(v)) > .025: st["mb"], st["mb_o"] = max(.86, v ** 1.0 if v < 1 else 1 / v), tuple(cam.ll(*e["at"]))
        lines = []; i0 = 0
        for g, dx, dy, col, gc, _, tex in self.L:
            n = len(g.ch); U = None
            if self.kind == "scatter" and t < self.t0 + self.d_in + .05:
                sg = (self.d_in - .2) / max(1, self.n - 1); U = [clamp((t - self.t0 - (i0 * .55 + j) * sg) / .2) for j in range(n)]
            if self.out == "scatter" and self.t1 - t < self.d_out:                       # leaves the way it came, last letter first
                sg = (self.d_out - .16) / max(1, n - 1); U = [clamp((self.t1 - t - j * sg) / .16) for j in range(n)]
            if self.q:                                                                   # quotation marks in their own colour
                for idx in (0, n - 1):
                    if g.ch[idx]["c"] in "“”\"":
                        h = Glyphs.__new__(Glyphs); h.__dict__.update(g.__dict__); h.ch = [g.ch[idx]]; lines.append((h, dx, dy, self.q, gc, None if U is None else [U[idx]], tex))
                h = Glyphs.__new__(Glyphs); h.__dict__.update(g.__dict__); keep = [j for j in range(n) if g.ch[j]["c"] not in "“”\""]; h.ch = [g.ch[j] for j in keep]
                lines.append((h, dx, dy, col, gc, None if U is None else [U[j] for j in keep], tex))
            else: lines.append((g, dx, dy, col, gc, U, tex))
            i0 += n
        text_block(fr, lines, pos, k * s, a, st)

    def sfx(self):
        L = [("whoosh", self.t0 - .05, 1.0), ("boom", self.t0 + self.d_in * .45, .9)] if self.kind == "land" or self.e.get("map_wipe") else [("letters", self.t0, .55)] if self.kind == "scatter" else [("pop", self.t0, .5)]
        return L + ([("whoosh", self.t1 - self.d_out, .9)] if self.out == "fly" else [])


class Equation(El):
    """{"type":"equation","a":"Hebrew","b":"Israeli","glow_a":"#FF1E46","glow_b":"#18C038","xy":[.5,.28],"slash":"@mean"}"""
    z = 6
    def init(self):
        e = self.e; s = e.get("size", 104); self.g = [Glyphs(e["a"], "serif", s, -.01, s * .32), Glyphs("=", "serif-r", s, 0), Glyphs(e["b"], "serif", s, -.01, s * .32)]; gap = s * .34
        w = [x.width for x in self.g]; tot = sum(w) + 2 * gap; k = min(1, W * .92 / tot); x = -tot / 2; self.k = k; self.x = []
        for q in w: self.x.append(x + q / 2); x += q + gap
        self.s, self.ts = s, self.V.T(e["slash"])

    def draw(self, fr, cam, t):
        e = self.e; pos = np.array(e.get("xy", [.5, .28])) * (W, H); a = e.get("rot", -4); C = [bgr(e.get("glow_a", "#FF1E46")), None, bgr(e.get("glow_b", "#18C038"))]; L = []
        for j, g in enumerate(self.g):
            U = [clamp((t - self.t0 - i * .03 - (.1 if j == 2 else .05 * j)) / .2) * clamp((self.t1 - t) / .2) for i in range(len(g.ch))]; L.append((g, self.x[j], 0, (255, 255, 255), C[j], U, None))
        text_block(fr, L, pos, self.k, a, dict(size=self.s, shadow=.6, glow_op=1.0))
        u = eout((t - self.ts) / .2)
        if u > 0:
            m = np.zeros((H, W), np.uint8); r = math.radians(a); c = pos + np.array([math.cos(r), math.sin(r)]) * self.x[1] * self.k; h = self.s * .52 * self.k; v = np.array([math.sin(math.radians(24)), -math.cos(math.radians(24))]); n = np.array([-v[1], v[0]]) * self.s * .062
            A, B = c + v * h, c + v * h - v * 2 * h * u; poly(m, [A - n, A + n, B + n, B - n]); shadow(fr, m, 3, 4, 2, .5); on(fr, m, bgr("#E00814"), clamp((self.t1 - t) / .2))
    def sfx(self): return [("letters", self.t0, .6), ("slash", self.ts, 1.0)]


class Strip(El):
    """{"type":"strip","text":"9 MILLION","xy":[.5,.26],"size":112,"color":"#1C1B1E","ink":"#FBF3DC","rot":-1.2}  numbers and names on torn paper"""
    z = 7
    def init(self):
        e = self.e; s = e.get("size", 112); self.g = Glyphs(e["text"], "strip", s, .02, 0, rough=.9 * s / 112, wob=.022, seed=e.get("seed", 4)); self.w, self.h = self.g.width / 2 + s * .28, s * .56
        rng = np.random.default_rng(e.get("seed", 4)); n = 46; j = lambda k: np.convolve(rng.normal(0, 1, k + 4), [.25, .5, .25], "same")[2:-2] * s * .035
        x = np.linspace(-1, 1, n); self.top, self.bot, self.x = -self.h + j(n), self.h + j(n), x; self.sd = [j(7), j(7)]

    def draw(self, fr, cam, t):
        e = self.e; k = 1.0; a = e.get("rot", -1.2)
        if "at" in e: k, da = self.pinned(cam); a += da; pos = cam.ll(*e["at"]) + np.array(e.get("off", [0, 0])) * k
        else: pos = np.array(e.get("xy", [.5, .26])) * (W, H); k = math.exp(.03 * (t - self.t0))
        u = back((t - self.t0) / .3, .6) * smooth((self.t1 - t) / .22); r = math.radians(a); R = np.array([[math.cos(r), math.sin(r)], [-math.sin(r), math.cos(r)]]) * k
        if u > .02:
            w = self.w * u; y = np.linspace(-self.h, self.h, 7)
            P = np.vstack([np.column_stack([self.x * w, self.top]), np.column_stack([w + self.sd[0], y]), np.column_stack([self.x[::-1] * w, self.bot[::-1]]), np.column_stack([-w + self.sd[1], y[::-1]])]) @ R + pos
            m = np.zeros((H, W), np.uint8); poly(m, P); shadow(fr, m, 16 * k, 18 * k, 0, .42); on(fr, m, bgr(e.get("color", "#1C1B1E")), e.get("op", .97))
        n = len(self.g.ch); U = [clamp((t - self.t0 - .05 - i * .3 / n) / .2) * clamp((self.t1 - t - i * .1 / n) / .15) for i in range(n)]
        text_block(fr, [(self.g, 0, 0, bgr(e.get("ink", "#FBF3DC")), None, U, None)], pos, k, a, dict(size=self.g.size, shadow=.0))
    def sfx(self): return [("snap", self.t0, .9), ("letters", self.t0 + .08, .4)]


def mask_pin(q=4):
    s = 100 * q; m = np.zeros((int(s * 1.42), s), np.uint8); c = (s / 2, s * .46); r = s * .40
    th = np.radians(np.linspace(150, 390, 80)); arc = np.column_stack([c[0] + r * np.cos(th), c[1] + r * np.sin(th)]); tip = np.array([[s / 2, s * 1.34]]); L, Rr = arc[0], arc[-1]
    bez = lambda a, b, cc: np.array([(1 - u) ** 2 * a + 2 * u * (1 - u) * cc + u * u * b for u in np.linspace(0, 1, 20)])
    P = np.vstack([arc, bez(Rr, tip[0], np.array([s * .70, s * .98])), bez(tip[0], L, np.array([s * .30, s * .98]))]); cv2.fillPoly(m, [P.astype(np.int32)], 255, cv2.LINE_AA)
    cv2.circle(m, (int(c[0]), int(c[1])), int(r * .47), 0, -1, cv2.LINE_AA); return m


class Pins(El):
    """{"type":"pins","at":[[lon,lat],...],"color":"#FFFFFF","size":64,"stagger":.045,"marks":{"0":"#FACC27"}}"""
    z = 4; M = None
    def init(self): Pins.M = Pins.M if Pins.M is not None else mask_pin(); self.P = [np.array(merc(*p)) for p in self.e["at"]]
    def draw(self, fr, cam, t):
        e = self.e; s = e.get("size", 64); sg = e.get("stagger", .045); k0 = clamp(self.pinned(cam)[0], .6, 1.6)
        for i in sorted(range(len(self.P)), key=lambda j: self.P[j][1]):
            u = clamp((t - self.t0 - i * sg) / .24); o = clamp((self.t1 - t - i * .015) / .25)
            if u <= 0 or o <= 0: continue
            k = s / 400 * back(u, 1.9) * k0; p = cam.pts(self.P[i]); M = np.array([[k, 0, p[0] - 200 * k], [0, k, p[1] - 1.34 * 400 * k]])
            S = M.copy(); S[:, 2] += (4, 6); b, g = warp(None, self.M, S)
            if b: px_color(fr[b[1]:b[3], b[0]:b[2]], g, 0, 0, 0, .35 * o)
            b, g = warp(None, self.M, M)
            if b: px_color(fr[b[1]:b[3], b[0]:b[2]], g, *bgr(e.get("marks", {}).get(str(i), e.get("color", "#FFFFFF"))), o)
    def sfx(self): return [("pop", self.t0 + i * self.e.get("stagger", .045), .55) for i in range(min(8, len(self.P)))]


class Arrow(El):
    """{"type":"arrow","path":[[lon,lat],...],"style":"dash|ladder|solid","color":"#E10600","px":[10,26],"head":64,"dur":1.2,"tip_glow":"#D8F02A"}  path = 2, 3 or 4 bezier points"""
    z = 3
    def init(self):
        P = [np.array(merc(*p)) for p in self.e["path"]]
        while len(P) < 4: P = [P[0], *[lerp(a, b, .5) for a, b in zip(P, P[1:])], P[-1]] if len(P) == 3 else [P[0], lerp(P[0], P[-1], .5), P[-1]]
        u = np.linspace(0, 1, 260)[:, None]; self.B = (1 - u) ** 3 * P[0] + 3 * u * (1 - u) ** 2 * P[1] + 3 * u * u * (1 - u) * P[2] + u ** 3 * P[3]

    def draw(self, fr, cam, t):
        e = self.e; st = e.get("style", "dash"); k = clamp(self.pinned(cam)[0], .45, 2.2) if e.get("scale", "map") == "map" else 1.0; w0, w1 = [x * k for x in e.get("px", [10, 26])]; hd = e.get("head", 64) * k
        p = smooth((t - self.t0) / e.get("dur", 1.0)) if e.get("ease", "io") == "io" else clamp((t - self.t0) / e.get("dur", 1.0)); b = smooth(1 - (self.t1 - t) / e.get("out", .4)) if e.get("outro", "tail") == "tail" else 0; op = clamp((self.t1 - t) / .25) if e.get("outro") == "fade" else clamp((self.t1 - t) / .08)
        P = cam.pts(self.B); s = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]; T = s[-1]; end = max(hd * .5, T * p); beg = T * b * p
        at = lambda d: np.array([np.interp(d, s, P[:, 0]), np.interp(d, s, P[:, 1])])
        def nrm(d): v = at(min(T, d + 6)) - at(max(0, d - 6)); v = v / (np.hypot(*v) + 1e-9); return v, np.array([-v[1], v[0]])
        m = np.zeros((H, W), np.uint8); wd = lambda d: lerp(w0, w1, clamp(d / T))
        body = end - hd * .72
        def seg(a, c, rnd):
            ds = np.linspace(a, c, max(3, int((c - a) / 14) + 2)); q = [(at(d), nrm(d)[1], wd(d) / 2) for d in ds]; poly(m, [x + n * r for x, n, r in q] + [x - n * r for x, n, r in q[::-1]])
            if rnd: [cv2.circle(m, tuple(np.round(q[j][0] * 16).astype(int).tolist()), int(q[j][2] * 16), 255, -1, cv2.LINE_AA, 4) for j in (0, -1)]
        if body > beg:
            if st == "solid": seg(beg, body + 2, False)
            else:
                on_, off = (np.array(e.get("dash", [46, 26] if st == "dash" else [15, 13])) * k); d = 0.0
                while d < body:
                    a, c = max(d, beg), min(d + on_, body); r = wd(d) / 2 if st == "dash" else 0
                    if c - a > 3: seg(a + min(r, (c - a) * .4), c - min(r, (c - a) * .4), st == "dash")
                    d += on_ + off
        tip = at(end); v, n = nrm(end - hd * .4); h = min(1, p * 6) * hd
        if end > beg: poly(m, [tip + v * h * .15, tip - v * h * .85 + n * h * .56, tip - v * h * .85 - n * h * .56])
        g = e.get("tip_glow")
        if g and p > .9:
            x = np.zeros((H, W), np.uint8); cv2.circle(x, tuple(np.round(at(T)).astype(int).tolist()), int(60 * k), 255, -1); px_glow(fr, blur4(x, 34 * k), *bgr(g), .85 * clamp((p - .9) / .1) * op)
        sh = e.get("lift", 1.0) * k; shadow(fr, m, 11 * sh, 17 * sh, 2, .5 * op); on(fr, m, bgr(e.get("color", "#E10600")), op)
    def sfx(self): return [("whoosh", self.t0, .55)]


class Leader(El):
    """{"type":"leader","at":[lon,lat],"text":"HEBREW","len":330,"dx":0,"strip":false}  dot on the place, thin line up, name on top"""
    z = 5
    def init(self):
        e = self.e; e2 = dict(e, xy=[.5, .3], end=e.get("end", 9e9)); self.s = Strip(dict(e2, size=e.get("size", 54), rot=e.get("rot", -4)), self.V) if e.get("strip") else None
        self.g = None if self.s else Glyphs(e["text"], "label", e.get("size", 42), 0.0)
    def draw(self, fr, cam, t):
        e = self.e; op = clamp((self.t1 - t) / .08); u = eout((t - self.t0) / .16); p = cam.ll(*e["at"]); q = p + np.array([e.get("dx", 6), -e.get("len", 330)]) * u; m = np.zeros((H, W), np.uint8)
        cv2.line(m, tuple(np.round(p * 16).astype(int).tolist()), tuple(np.round(q * 16).astype(int).tolist()), 255, 3, cv2.LINE_AA, 4); cv2.circle(m, tuple(np.round(p * 16).astype(int).tolist()), int(11 * 16 * u), 255, -1, cv2.LINE_AA, 4); on(fr, m, (255, 255, 255), op)
        if self.s: self.s.e = dict(self.s.e, xy=[q[0] / W, (q[1] - 36) / H]); self.s.t0 = self.t0 + .08; self.s.draw(fr, cam, t)
        elif u > .5: text_block(fr, [(self.g, 0, 0, (255, 255, 255), None, None, None)], (clamp(q[0], self.g.width / 2 + 30, W - self.g.width / 2 - 30), q[1] - 34), 1, 0, dict(size=42, shadow=.6, op=op))
    def sfx(self): return [("pop", self.t0, .9)]


class Cutout(El):
    """{"type":"cutout","image":"x.png","at":[lon,lat] (the point it stands on)|"xy":[..],"h":620,"from":[lon,lat],"name":"...","rays":["#C8102E","#FFF3D0"]}  person or object standing on the map"""
    z = 5
    def init(self):
        e = self.e; im = np.asarray(Image.open(e["image"]).convert("RGBA")).astype(np.float32)
        if e.get("rays") or e.get("name"): im = np.asarray(person_card(Image.fromarray(im.astype(np.uint8)), e.get("rays"), e.get("name"))).astype(np.float32)
        al = im[..., 3:] / 255; self.im = np.dstack([im[..., 2::-1] * al, im[..., 3]]).astype(np.uint8); self.a = self.im[..., 3].copy()
    def draw(self, fr, cam, t):
        e = self.e; h, w = self.a.shape; u = clamp((t - self.t0) / e.get("dur", .5)); o = smooth((self.t1 - t) / .3); g = (smooth(u) if "from" not in e else 1) * (o if e.get("outro", "shrink") == "shrink" else 1); op = clamp(u * 5) * (1 if e.get("outro", "shrink") == "shrink" else o)
        if "at" in e: k, a = self.pinned(cam); pos = cam.ll(*e["at"])
        else: k, a = 1.0, 0; pos = np.array(e["xy"]) * (W, H)
        if "from" in e: pos = lerp(cam.ll(*e["from"]), pos, smooth(u))
        s = e.get("h", 600) / h * k * g
        if s < .01: return
        r = math.radians(e.get("rot", 0) + a * .5 + 1.2 * math.sin((t - self.t0) * 2.2)); R = np.array([[math.cos(r), -math.sin(r)], [math.sin(r), math.cos(r)]]) * s; M = np.column_stack([R, pos - R @ np.array([w / 2, h])])
        S = M.copy(); S[:, 2] += np.array([14, 16]) * k * g; b, q = warp(None, self.a, S)
        if b: px_color(fr[b[1]:b[3], b[0]:b[2]], cv2.GaussianBlur(q, (0, 0), 7), 0, 0, 0, .55 * op)
        b, q = warp(None, self.im, M)
        if b: px_rgba(fr[b[1]:b[3], b[0]:b[2]], q, op)
    def sfx(self): return [("whoosh", self.t0, .5), ("pop", self.t0 + .3, .7)]


def person_card(p, rays, name):
    """a cut-out bust in front of a sunburst disc with a torn name plate under it"""
    w, h = p.size; D = int(w * 1.02); T = Image.new("RGBA", (int(w * 1.2), h + int(w * .16)), (0, 0, 0, 0)); cx, cy = T.width // 2, int(D * .52)
    if rays:
        q = Image.new("RGBA", (D * 2, D * 2), (0, 0, 0, 0)); d = ImageDraw.Draw(q); d.ellipse([0, 0, 2 * D - 1, 2 * D - 1], fill=rays[1])
        for i in range(12): d.pieslice([0, 0, 2 * D - 1, 2 * D - 1], i * 30, i * 30 + 15, fill=rays[0])
        T.alpha_composite(q.resize((D, D), Image.LANCZOS), (cx - D // 2, cy - D // 2))
    T.alpha_composite(p, (cx - w // 2, 0))
    if name:
        s = int(w * .13); f = font("italic", s); tw = f.getlength(name)
        while tw > T.width * .94: s -= 1; f = font("italic", s); tw = f.getlength(name)
        d = ImageDraw.Draw(T); y = h - int(s * .4); rng = np.random.default_rng(2); X = np.linspace(cx - tw / 2 - s * .4, cx + tw / 2 + s * .4, 30)
        d.polygon([(x, y + rng.normal(0, s * .05)) for x in X] + [(x, y + s * 1.45 + rng.normal(0, s * .05)) for x in X[::-1]], fill=(12, 12, 14, 255)); d.text((cx, y + s * .68), name, font=f, fill=(248, 242, 224, 255), anchor="mm")
    return T


class Chapter(El):
    """{"type":"chapter","n":1,"t":"@First-0.1","end":"@mean","color":"#0F94E6"}  disc draws like a clock, flies top-left, its ring fills while the chapter runs"""
    z = 9
    def init(self): e = self.e; self.g = Glyphs(str(e["n"]), "serif", 132); self.r = 108; self.fly = self.V.T(e["fly"]) if "fly" in e else self.t0 + .5
    def draw(self, fr, cam, t):
        e = self.e; c = lerp(np.array([W * .5, H * .515]), np.array(e.get("home", [.152, .107])) * (W, H), smooth((t - self.fly) / .6)); r = self.r; q = 4; n = (r + 30) * 2
        u = smooth((t - self.t0) / .36) * smooth((self.t1 - t) / .42); m = np.zeros((n * q, n * q), np.uint8); cc = (n * q // 2, n * q // 2)
        if u <= 0: return
        if u >= .999: cv2.circle(m, cc, r * q, 255, -1)
        else: cv2.ellipse(m, cc, (r * q, r * q), -90, 0, 360 * u, 255, -1)
        m = cv2.resize(m, (n, n), interpolation=cv2.INTER_AREA); full = np.zeros((H, W), np.uint8); b, g = warp(None, m, np.array([[1, 0, c[0] - n / 2], [0, 1, c[1] - n / 2]]))
        full[b[1]:b[3], b[0]:b[2]] = g; shadow(fr, full, 0, 4, 8, .35); on(fr, full, bgr(e.get("color", "#0F94E6")), .97)
        no = clamp((t - self.t0 - .26) / .25) * clamp((self.t1 - .3 - t) / .15)
        if no > 0: text_block(fr, [(self.g, 0, 0, (246, 252, 255), None, None, None)], c + (0, 2), 1, 0, dict(size=60, shadow=.35, op=no))
        p = clamp((t - self.fly - .5) / max(.1, self.t1 - .42 - self.fly - .5)); o = clamp((self.t1 - .3 - t) / .15)
        if p > 0 and o > 0:                                       # progress ring
            l = np.zeros((n * q, n * q), np.uint8); cv2.ellipse(l, cc, (int((r + 1) * q), int((r + 1) * q)), -90, 0, 360 * p, 255, int(4.5 * q), cv2.LINE_AA); l = cv2.resize(l, (n, n), interpolation=cv2.INTER_AREA)
            z = fr[b[1]:b[3], b[0]:b[2]]; _, l = warp(None, l, np.array([[1, 0, c[0] - n / 2], [0, 1, c[1] - n / 2]])); px_glow(z, cv2.convertScaleAbs(cv2.GaussianBlur(l, (0, 0), 5), alpha=2), 255, 250, 235, .7 * o); px_color(z, l, 255, 255, 252, o)
    def sfx(self): return [("tick", self.t0, .9), ("whoosh", self.fly, .6)]


class Icon(El):
    """{"type":"icon","name":"magen|crescent|cross","at":[..],"off":[0,-150],"size":150,"color":"#FFFFFF","glow":"#4EA8FF"}  plain vector symbol; rides with a label"""
    z = 7
    def init(self):
        q = 1024; m = np.zeros((q, q), np.uint8); c = q / 2; R = q * .36; n = self.e.get("name", "magen"); T = lambda a: np.array([[c + R * math.sin(math.radians(a + k)), c - R * math.cos(math.radians(a + k))] for k in (0, 120, 240)])
        if n == "magen": [cv2.polylines(m, [np.round(T(a)).astype(np.int32)], True, 255, int(q * .058), cv2.LINE_AA) for a in (0, 180)]
        elif n == "crescent":
            cv2.circle(m, (int(c * .93), int(c)), int(R), 255, -1, cv2.LINE_AA); cv2.circle(m, (int(c * 1.13), int(c * .93)), int(R * .84), 0, -1, cv2.LINE_AA)
            cv2.fillPoly(m, [np.array([[c * 1.26 + (R * .36 if i % 2 == 0 else R * .14) * math.sin(i * math.pi / 5), c * .94 - (R * .36 if i % 2 == 0 else R * .14) * math.cos(i * math.pi / 5)] for i in range(10)]).astype(np.int32)], 255, cv2.LINE_AA)
        else: cv2.rectangle(m, (int(c - R * .14), int(c - R)), (int(c + R * .14), int(c + R)), 255, -1); cv2.rectangle(m, (int(c - R * .62), int(c - R * .52)), (int(c + R * .62), int(c - R * .24)), 255, -1)
        self.m = m; self.g = Glyphs.halo(m, 64)
    def draw(self, fr, cam, t):
        e = self.e; k, a = self.pinned(cam) if "at" in e else (1, 0); r = math.radians(a + e.get("rot", 0)); R = np.array([[math.cos(r), -math.sin(r)], [math.sin(r), math.cos(r)]]); op = self.life(t, .05)
        pos = (cam.ll(*e["at"]) if "at" in e else np.array(e["xy"]) * (W, H)) + R @ np.array(e.get("off", [0, 0])) * k; s = e.get("size", 150) / 737 * k; M = np.column_stack([R * s, pos - R * s @ np.array([512, 512])])
        for spr, f in ((self.g, "g"), (self.m, "m")):
            b, q = warp(None, spr, M)
            if b: (px_glow if f == "g" else px_color)(fr[b[1]:b[3], b[0]:b[2]], q, *bgr(e.get("glow", "#4EA8FF") if f == "g" else e.get("color", "#FFFFFF")), op * (.9 if f == "g" else 1))


TYPES = dict(fill=Fill, text=Text, equation=Equation, strip=Strip, pins=Pins, arrow=Arrow, leader=Leader, cutout=Cutout, chapter=Chapter, icon=Icon)


# ------------------------------------------------------------------ the video
class Video:
    def __init__(self, path):
        self.dir = os.path.dirname(os.path.abspath(path)); os.chdir(self.dir); S = self.S = json.load(open(path, encoding="utf8"))
        self.words = json.load(open(S["words"], encoding="utf8")) if S.get("words") else []
        self.dur = S.get("dur") or self.words[-1]["e"] + .5; self.geo = Geo(); self.cam = Camera(S["camera"], self.T, S.get("cam_y", .47))
        self.looks = [(self.T(a), b) for a, b in S.get("looks", [[0, "sat"]])]; self.tiles = {}
        self.els = sorted([TYPES[e["type"]](e, self) for e in S["elements"] if not e.get("off_")], key=lambda x: x.z); self.caps = self.captions(S.get("captions", []))
        y, x = np.mgrid[0:H, 0:W].astype(np.float32); d = np.sqrt(((x / W - .5) / .80) ** 2 + ((y / H - .47) / .72) ** 2); self.vig = np.clip(256 * (1 - .62 * np.clip(d - .28, 0, 1) ** 1.35 * 1.5), 60, 256).astype(np.int32)

    def T(self, v):
        if not isinstance(v, str): return float(v)
        m = re.fullmatch(r"@([^#.+\-]+)(?:#(\d+))?(\.end)?([+-][\d.]+)?", v)
        if not m: return float(v)
        n = lambda s: re.sub(r"[^a-z0-9]", "", s.lower()); hit = [w for w in self.words if n(w["w"]) == n(m[1])]
        if len(hit) < int(m[2] or 1): raise SystemExit(f"time {v!r}: the narration has {len(hit)} x {m[1]!r}")
        w = hit[int(m[2] or 1) - 1]; return max(0, (w["e"] if m[3] else w["s"]) + float(m[4] or 0))

    def captions(self, L):
        out = []; i = 0; n = lambda s: re.sub(r"[^a-z0-9]", "", s.lower())
        for c in L:
            ws = c.split()
            for k, w in enumerate(ws):
                if i + k >= len(self.words) or n(w) != n(self.words[i + k]["w"]): raise SystemExit(f"caption {c!r}: word {w!r} is not what is said ({self.words[min(i + k, len(self.words) - 1)]['w']!r})")
            out.append([self.words[i]["s"] - .04, self.words[i + len(ws) - 1]["e"], c]); i += len(ws)
        if L and i != len(self.words): raise SystemExit(f"captions stop at word {i} of {len(self.words)}")
        for a, b in zip(out, out[1:]):
            if b[0] - a[1] < .35: a[1] = b[0]
        self.capim = {}
        for a in out:
            s = self.S.get("cap_size", 62); f = font("caption", s); tr = -.018 * s; w = sum(f.getlength(x) + tr for x in a[2])
            if w > W * .86: raise SystemExit(f"caption too wide ({w:.0f} px): {a[2]!r}")
            im = Image.new("L", (int(w) + 60, 110), 0); d = ImageDraw.Draw(im); x = 30.0
            for j, ch in enumerate(a[2]): d.text((x, 20), ch, font=f, fill=255); x += f.getlength(a[2][:j + 1]) - f.getlength(a[2][:j]) + tr
            m = np.asarray(im); self.capim[a[2]] = (m, cv2.GaussianBlur(m, (0, 0), 2.2), w)
        return out

    def frame(self, t):
        look = [b for a, b in self.looks if t >= a - 1e-6][-1]; T = self.tiles.setdefault(look, Tiles(look)); cam = self.cam.at(t); fr = T.draw(cam)
        if look == "dark": self.grid(fr, cam)
        late = False
        for e in self.els:
            if not late and e.z >= 3: px_mul(fr, self.vig); late = True                 # the vignette darkens map and fills, never the lettering
            if e.t0 - 1e-6 <= t < e.t1: e.draw(fr, cam, t)
        if not late: px_mul(fr, self.vig)
        for a, b, c in self.caps:
            if a <= t < b:
                m, s, w = self.capim[c]; y = int(H * self.S.get("cap_y", .777)) - 62; x = (W - m.shape[1]) // 2; z = fr[y + 4:y + 4 + m.shape[0], x + 3:x + 3 + m.shape[1]]; px_color(z, s, 0, 0, 0, .8); px_color(fr[y:y + m.shape[0], x:x + m.shape[1]], m, 255, 255, 255, 1.0)
        return fr

    def grid(self, fr, cam):
        c = cam.corners(); lo, hi = c.min(0), c.max(0); st = 5 / 360; m = np.zeros((H, W), np.uint8); wv = lambda v, k: v + st * .045 * np.sin(v * 310 + k)
        for ax in (0, 1):
            for k in range(int(lo[ax] / st) - 1, int(hi[ax] / st) + 2):
                v = np.linspace(lo[1 - ax], hi[1 - ax], 40); P = np.empty((40, 2)); P[:, ax] = k * st + st * .05 * np.sin(v * 260 + k * 1.7); P[:, 1 - ax] = v
                cv2.polylines(m, [np.round(cam.pts(P) * 16).astype(np.int32)], False, 255, 2 if cam.w > 25 else 3, cv2.LINE_AA, 4)
        px_glow(fr, m, 190, 190, 190, .085)

    def check(self):
        print(f"{self.dur:.2f} s, {len(self.els)} elements, {len(self.caps)} captions, widest {max([v[2] for v in self.capim.values()] or [0]):.0f} px of {W}")
        for e in self.els:
            x = f" shape = {e.s.names} lon {e.s.lo[0]*360-180:.2f}..{e.s.hi[0]*360-180:.2f}" if isinstance(e, Fill) else ""
            print(f"  {e.t0:6.2f}-{min(e.t1, self.dur):6.2f} {e.e['type']:8s} {str(e.e.get('text') or e.e.get('lines') or e.e.get('a') or e.e.get('n') or '')[:60]}{x}")
            if isinstance(e, (Strip, Text)) and "xy" in e.e and e.e["xy"][1] > .70: print("     ! this sits on the caption")


# ------------------------------------------------------------------ sound: narration + small synthesised effects
def sound(V, out):
    sr = 48000; n = int((V.dur + .5) * sr); fx = np.zeros(n); rng = np.random.default_rng(1)
    def noise(d, f0, f1, bw=.6):
        k = int(d * sr); x = rng.normal(0, 1, k); y = np.zeros(k); lo = bp = 0.0; f = np.geomspace(f0, f1, k); g = 2 * np.sin(np.pi * np.minimum(f, sr / 7) / sr); return _svf(x, g, bw)
    env = lambda k, a, p: np.minimum(1, np.linspace(0, 1, k) / a) * (1 - np.linspace(0, 1, k)) ** p
    def make(kind):
        if kind == "whoosh": x = noise(.55, 350, 3800); return x * env(len(x), .55, 1.3) * .5
        if kind == "swell": x = noise(.6, 200, 900); return x * env(len(x), .6, 1.5) * .35
        if kind == "boom": t = np.arange(int(.7 * sr)) / sr; return np.sin(2 * np.pi * (44 * t + 50 * (1 - np.exp(-t * 16)) / 16)) * np.exp(-t * 6.5) * .9
        if kind == "pop": t = np.arange(int(.09 * sr)) / sr; return np.sin(2 * np.pi * (520 * t + 3200 * t * t)) * np.exp(-t * 55) * np.minimum(1, t * 900) * .55
        if kind == "tick": x = noise(.05, 3000, 2200, .3); return x * np.exp(-np.linspace(0, 9, len(x))) * .7
        if kind == "snap": x = noise(.13, 2600, 700, .5); return x * np.exp(-np.linspace(0, 7, len(x))) * .8
        if kind == "slash": x = noise(.24, 900, 5200, .4); return x * env(len(x), .4, 2) * .8
        if kind == "letters":
            y = np.zeros(int(.4 * sr))
            for i in range(7): x = noise(.03, 4200, 3000, .3) * np.exp(-np.linspace(0, 8, int(.03 * sr))) * rng.uniform(.3, .6); p = int(i * .045 * sr); y[p:p + len(x)] += x
            return y
    last = {}
    for k, t, g in sorted([s for e in V.els if e.e.get("sfx", True) for s in e.sfx()], key=lambda s: s[1]):
        if t - last.get(k, -9) < .04 or t > V.dur: continue
        last[k] = t; x = make(k) * g; p = max(0, int(t * sr)); x = x[:n - p]; fx[p:p + len(x)] += x
    import soundfile as sf
    d = os.path.dirname(os.path.abspath(out)); f1, f2 = d + "/_sfx.wav", d + "/_mix.wav"; sf.write(f1, np.tanh(fx * .55), sr)
    vo = V.S.get("vo"); g = V.S.get("sfx_db", -13); inp = (["-i", vo] if vo else ["-f", "lavfi", "-t", str(V.dur), "-i", "anullsrc=r=48000"]) + ["-i", f1]; mus = V.S.get("music")
    fc = f"[0:a]aresample=48000,highpass=f=70,loudnorm=I=-15:TP=-2:LRA=7,aresample=48000,apad[v];[1:a]volume={g}dB[s];"
    if mus: inp += ["-stream_loop", "-1", "-i", mus]; fc += f"[2:a]aresample=48000,volume={V.S.get('music_db', -22)}dB[m];[v][s][m]amix=3:normalize=0[o]"
    else: fc += "[v][s]amix=2:normalize=0[o]"
    subprocess.run(["ffmpeg", "-v", "error", "-y", *inp, "-filter_complex", fc, "-map", "[o]", "-t", f"{V.dur:.3f}", "-ar", "48000", "-ac", "2", f2], check=True)
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", f2, "-af", "loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"], capture_output=True, text=True).stderr; I = float(re.search(r'"input_i" : "([-\d.]+)"', r)[1])
    os.remove(f1); return f2, -14.0 - I

@njit(cache=True)
def _svf(x, g, q):
    lo = bp = 0.0; y = np.zeros(len(x))
    for i in range(len(x)): hp = x[i] - lo - q * bp; bp += g[i] * hp; lo += g[i] * bp; y[i] = bp
    return y * .5


def main():
    a = sys.argv[1:]
    try: ctypes.windll.kernel32.SetPriorityClass(ctypes.windll.kernel32.GetCurrentProcess(), 0x40)     # Idle
    except Exception: pass
    if not a: sys.exit(__doc__)
    out = os.path.abspath(a[1]) if len(a) > 1 and not a[1].startswith("--") else None; V = Video(a[0]); opt = lambda k, n=1: a[a.index(k) + 1:a.index(k) + 1 + n] if k in a else None
    if "--check" in a: return V.check()
    if "--still" in a:
        w = int((opt("--width") or [420])[0]); L = []
        for s in opt("--still")[0].split(","):
            f = cv2.resize(V.frame(V.T(s)), (w, w * 16 // 9), interpolation=cv2.INTER_AREA); cv2.putText(f, s, (4, 14), 0, .45, (0, 0, 255), 1, cv2.LINE_AA); L.append(f)
        cv2.imwrite(out, np.hstack(L), [1, 92]); return
    r = opt("--range", 2); t0, t1 = map(float, r) if r else (0.0, V.dur); snd = None; gain = 0
    if not r and (V.S.get("vo") or V.S.get("sfx", True)): snd, gain = sound(V, out)
    cmd = ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-"] + (["-i", snd] if snd else []) + ["-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p,setparams=range=tv:color_primaries=bt709:color_trc=bt709:colorspace=bt709",
           "-c:v", "libx264", "-preset", "medium", "-crf", str(V.S.get("crf", 20)), "-threads", "2", "-color_range", "tv", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-movflags", "+faststart"] + (["-af", f"volume={gain:.2f}dB,alimiter=limit=0.84:level=0", "-c:a", "aac", "-b:a", "192k", "-shortest"] if snd else ["-an"]) + [out]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE); n = round((t1 - t0) * FPS); s = time.time()
    for i in range(n):
        p.stdin.write(V.frame(t0 + i / FPS).tobytes())
        if i % 60 == 59: print(f"{i + 1}/{n} {(time.time() - s) / (i + 1):.2f} s/frame", flush=True)
    p.stdin.close()
    if p.wait(): sys.exit("ffmpeg failed")
    if snd: os.remove(snd)
    print(f"{out}: {n} frames, {time.time() - s:.0f} s")


if __name__ == "__main__": main()
