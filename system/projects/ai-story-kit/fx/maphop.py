"""maphop.py - a map hop between two named places: pin drops on A, its label types on, a plane flies a dashed trail to B
(the camera follows it or frames both), B's pin drops and its label types, optional hold. Satellite-ish look (NASA Blue
Marble in tools/maps, teal grade, drifting cloud layer) or the house vector look (tools/geomap.py colours, Natural Earth).
1080x1920 30 fps H.264 yuv420p (tv, bt709). Generalises ai-story-hayun/v1/_route/make_route.py.

Measured from @theobsession DeoY3BsSaH- (Togi): 42 frames at 24 fps, illustrated satellite map with drifting clouds, red
pin drops on Los Angeles while "Los Ca..." types on, the camera pans west over the Pacific following a white plane with a
dashed trail, "Japan" slides in, pin, plane settles. No caption over it.

  PYTHONUTF8=1 python fx/maphop.py spec.json OUT.mp4 [--key value ...]

  {"a": {"name": "Los Angeles", "lat": 34.05, "lon": -118.24}, "b": {"name": "Japan", "lat": 35.68, "lon": 139.69},
   "style": "sat" | "house", "mode": "follow" | "fit", "view_deg": 60, "dur": 2.6, "fly": [0.45, 1.9],
   "pin_color": "#E0483C", "accent": "#FACC27", "label_size": 78, "label_font": "sans-b", "caps": false,
   "clouds": true, "bow": 0.10, "y": 0.46, "hold": 0.0}
  view_deg = degrees of longitude across the frame (smaller = closer). "fit" frames both places and pushes in 4 %.
  The NASA picture is 10.7 px per degree: below ~20 deg across it goes soft - use style "house" for short hops.
  A route that crosses the date line (LA -> Tokyo) flies the short way, west over the Pacific.
"""
import math, os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance
from fxlib import W, H, FPS, font, rgb, ease_io, ease_out, clamp, load_spec, Encoder, place, text_w

HERE = os.path.dirname(os.path.abspath(__file__))
TOOLS = os.path.abspath(os.path.join(HERE, "../../../tools"))
sys.path.insert(0, TOOLS)
DEF = dict(a=None, b=None, style="sat", mode="follow", view_deg=None, dur=2.6, fly=None, pin_color=None, accent="#FACC27",
           label_size=86, label_font=None, caps=None, clouds=True, bow=0.10, y=0.46, hold=0.0, crf=16, seed=4)
Image.MAX_IMAGE_PIXELS = None


def sat_base(lon0, lon1, lat0, lat1, tw, th):
    src = Image.open(os.path.join(TOOLS, "maps/world-nasa-8192.jpg")).convert("RGB")
    k = src.width / 360.0
    tiled = Image.new("RGB", (src.width * 3, src.height)); [tiled.paste(src, (src.width * j, 0)) for j in range(3)]
    box = ((lon0 + 180 + 360) * k, (90 - lat1) * k, (lon1 + 180 + 360) * k, (90 - lat0) * k)
    im = tiled.resize((tw, th), Image.LANCZOS, box=box)
    a = np.asarray(im, np.float32)
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    water = np.clip((b - np.maximum(r, g * 0.8)) / 40.0, 0, 1)[..., None] * 0.85    # deep blue ocean -> illustrated teal
    lum = ((r + g + b) / 3)[..., None]
    teal = np.array([30, 132, 134], np.float32) * (0.72 + lum / 110.0)
    out = a * (1 - water) + teal * water
    im = Image.fromarray(np.clip(out * 1.05 + 4, 0, 255).astype(np.uint8))
    im = ImageEnhance.Color(im).enhance(1.2)
    return im.filter(ImageFilter.UnsharpMask(radius=3, percent=60, threshold=2))


def house_base(lon0, lon1, lat0, lat1, tw, th):
    import geomap
    im = Image.new("RGB", (tw, th), geomap.OCEAN); d = ImageDraw.Draw(im)
    P = lambda lon, lat: ((lon - lon0) / (lon1 - lon0) * tw, (lat1 - lat) / (lat1 - lat0) * th)
    lw = max(2, tw // 1400)
    feats = geomap._feat("countries.geojson")
    for pass_ in ("fill", "line"):
        for f in feats:
            for poly in geomap._polys(f["geometry"]):
                ring = poly[0]
                xs = [p[0] for p in ring]; ys = [p[1] for p in ring]
                for off in (-360, 0, 360):
                    if max(xs) + off < lon0 - 2 or min(xs) + off > lon1 + 2 or max(ys) < lat0 - 2 or min(ys) > lat1 + 2:
                        continue
                    pts = [P(x + off, y) for x, y in ring]
                    if pass_ == "fill":
                        d.polygon(pts, fill=geomap.LAND)
                    else:
                        d.line(pts + [pts[0]], fill=geomap.BORDER, width=lw)
    return im


def clouds(seed, T=1200):
    """a seamless tile of a few puffy cloud banks (RGBA, T x T screen px)."""
    rng = np.random.default_rng(seed)
    h = T // 2                                              # drawn at half res
    m = Image.new("L", (h, h), 0); d = ImageDraw.Draw(m)
    for _ in range(3):                                      # three banks per tile
        cx, cy = rng.uniform(0, h), rng.uniform(0, h)
        for _ in range(int(rng.integers(14, 24))):
            r = rng.uniform(h * 0.025, h * 0.065)
            x, y = cx + rng.normal(0, h * 0.07), cy + rng.normal(0, h * 0.03)
            for ox in (-h, 0, h):
                for oy in (-h, 0, h):
                    d.ellipse([x + ox - r, y + oy - r * 0.8, x + ox + r, y + oy + r * 0.8], fill=int(rng.uniform(200, 255)))
    m = m.filter(ImageFilter.GaussianBlur(h * 0.008))
    m = m.point(lambda v: int(min(235, v * 0.95)))
    out = Image.new("RGBA", (h, h), (250, 252, 255, 0)); out.putalpha(m)
    sh = Image.new("RGBA", (h, h), (0, 20, 30, 0)); sh.putalpha(m.filter(ImageFilter.GaussianBlur(h * 0.02)).point(lambda v: int(v * 0.35)))
    tile = Image.new("RGBA", (h, h), (0, 0, 0, 0)); tile.alpha_composite(sh); tile.alpha_composite(out)
    return tile.resize((T, T), Image.BICUBIC)


def tile_over(fr, tile, ox, oy):
    T = tile.width
    x0 = -int(ox % T); y0 = -int(oy % T)
    for y in range(y0, H, T):
        for x in range(x0, W, T):
            fr.alpha_composite(tile.crop((max(0, -x), max(0, -y), T, T)), (max(0, x), max(0, y)))


def pin(size, color):
    S = 4; D = size * S
    im = Image.new("RGBA", (D, int(D * 1.35)), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    r = D * 0.42; cx, cy = D / 2, D * 0.45
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=color + (255,))
    d.polygon([(cx - r * 0.82, cy + r * 0.55), (cx + r * 0.82, cy + r * 0.55), (cx, D * 1.32)], fill=color + (255,))
    d.ellipse([cx - r * 0.38, cy - r * 0.38, cx + r * 0.38, cy + r * 0.38], fill=tuple(int(c * 0.55) for c in color) + (255,))
    im = im.reduce(S)
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); sh.putalpha(im.split()[3].filter(ImageFilter.GaussianBlur(4)).point(lambda v: int(v * 0.5)))
    out = Image.new("RGBA", (im.width + 12, im.height + 12), (0, 0, 0, 0)); out.alpha_composite(sh, (8, 10)); out.alpha_composite(im, (2, 2))
    return out                                             # the tip is at (width/2 - 4, height - 12) roughly


def plane(size):
    """top view, white, with a soft shadow (from make_route.py)."""
    im = Image.new("RGBA", (size, size), (0, 0, 0, 0)); d = ImageDraw.Draw(im); s = size / 100
    body = [(50, 4), (55, 14), (55, 40), (95, 58), (95, 66), (55, 56), (54, 80), (66, 90), (66, 96), (50, 91), (34, 96), (34, 90), (46, 80),
            (45, 56), (5, 66), (5, 58), (45, 40), (45, 14)]
    d.polygon([(x * s, y * s) for x, y in body], fill=(255, 255, 255, 255))
    d.line([(50 * s, 10 * s), (50 * s, 86 * s)], fill=(200, 205, 215, 255), width=max(1, int(2 * s)))
    sh = im.split()[3].filter(ImageFilter.GaussianBlur(4)); shadow = Image.new("RGBA", im.size, (0, 0, 0, 0)); shadow.putalpha(sh.point(lambda v: int(v * 0.55)))
    out = Image.new("RGBA", (size + 24, size + 24), (0, 0, 0, 0)); out.alpha_composite(shadow, (16, 18)); out.alpha_composite(im, (12, 12)); return out


def label_img(text, fname, size):
    f = font(fname, size); d = ImageDraw.Draw(Image.new("L", (1, 1)))
    bb = d.textbbox((0, 0), text or " ", font=f)
    w, h = bb[2] + 30, bb[3] + 30
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); ImageDraw.Draw(im).text((10, 8), text, font=f, fill=(0, 0, 0, 255))
    sh = im.split()[3].filter(ImageFilter.GaussianBlur(7)).point(lambda v: int(v * 0.75))
    out = Image.new("RGBA", (w, h), (0, 0, 0, 0)); s_ = Image.new("RGBA", (w, h), (0, 0, 0, 0)); s_.putalpha(sh)
    out.alpha_composite(s_, (2, 4)); ImageDraw.Draw(out).text((10, 8), text, font=f, fill=(255, 255, 255, 255))
    return out, bb


def render(spec, out):
    A, B = spec["a"], spec["b"]
    if not A or not B:
        raise SystemExit("need a and b: {\"name\", \"lat\", \"lon\"}")
    la, lb = A["lon"], B["lon"]
    while lb - la > 180: lb -= 360                         # fly the short way round
    while lb - la < -180: lb += 360
    house = spec["style"] == "house"
    pcol = rgb(spec["pin_color"] or (spec["accent"] if house else "#E0483C"))
    lfont = spec["label_font"] or ("anton" if house else "sans-b")
    caps = spec["caps"] if spec["caps"] is not None else house
    mid_lat = (A["lat"] + B["lat"]) / 2; kx = max(0.2, math.cos(math.radians(mid_lat)))
    dist = math.hypot((lb - la) * kx, B["lat"] - A["lat"])          # degrees on screen (lat units)
    vd = spec["view_deg"] or (max(18.0, dist * 1.5) if spec["mode"] == "fit" else max(18.0, min(70.0, dist * 0.75)))
    if spec["mode"] == "fit":
        vd = max(vd, abs(lb - la) * 1.9, abs(B["lat"] - A["lat"]) / kx * 1080 / 1920 * 1.6)
    s = W / vd                                              # px per degree of longitude
    sy = s / kx                                             # px per degree of latitude
    vis_lat = H / sy
    lon0, lon1 = min(la, lb) - vd * 0.65, max(la, lb) + vd * 0.65
    lat1 = min(85.0, max(A["lat"], B["lat"]) + vis_lat * 0.62); lat0 = max(-85.0, min(A["lat"], B["lat"]) - vis_lat * 0.62)
    tw, th = int((lon1 - lon0) * s), int((lat1 - lat0) * sy)
    if tw * th > 40e6:
        raise SystemExit(f"world {tw}x{th} too big: raise view_deg or use mode fit")
    if not house and vd < 20:
        print(f"note: view_deg {vd:.1f} is past the satellite picture's sharpness (~20 deg); consider style house")
    base = (house_base if house else sat_base)(lon0, lon1, lat0, lat1, tw, th)
    cl = clouds(spec["seed"]) if spec["clouds"] and not house else None
    P = lambda lon, lat: ((lon - lon0) * s, (lat1 - lat) * sy)
    pa, pb = P(la, A["lat"]), P(lb, B["lat"])
    def arc(u):                                             # gentle bow (north of the straight line)
        x = pa[0] + (pb[0] - pa[0]) * u; y = pa[1] + (pb[1] - pa[1]) * u
        nx, ny = -(pb[1] - pa[1]), (pb[0] - pa[0]); L = math.hypot(nx, ny) or 1
        if ny > 0: nx, ny = -nx, -ny
        bow = spec["bow"] * math.hypot(pb[0] - pa[0], pb[1] - pa[1]) * math.sin(math.pi * u)
        return x + nx / L * bow, y + ny / L * bow
    D = spec["dur"] + spec["hold"]
    f0, f1 = spec["fly"] or [0.45, min(spec["dur"] - 0.55, 0.45 + 1.45)]
    PIN = pin(78, pcol); PL = plane(170)
    na = A["name"].upper() if caps else A["name"]; nb = B["name"].upper() if caps else B["name"]
    enc = Encoder(out, spec["crf"]); N = round(D * FPS)
    oy = H * spec["y"]
    mid = ((pa[0] + pb[0]) / 2, (pa[1] + pb[1]) / 2)
    side = {}
    for i in range(N):
        t = i / FPS
        e = ease_io((t - f0) / max(0.1, f1 - f0))
        if spec["mode"] == "fit":
            cam, sc = mid, 1.0 + 0.04 * (t / D)
        else:
            cam, sc = arc(e), 1.0
        fr = place(base, cam[0], cam[1], sc, 0, W / 2, oy, resample=Image.BILINEAR, fill=(8, 30, 44))
        scr = lambda p: ((p[0] - cam[0]) * sc + W / 2, (p[1] - cam[1]) * sc + oy)
        fr = fr.convert("RGBA")
        if cl is not None:                                  # clouds on a faster layer (parallax) + drift
            tile_over(fr, cl, cam[0] * 1.3 * sc + t * 30, cam[1] * 1.3 * sc + 400)
        d = ImageDraw.Draw(fr)
        if e > 0:                                           # dashed trail, white with a faint shadow
            pts = [scr(arc(k / 160 * e)) for k in range(161)]
            acc, on = 0.0, True
            seg = [pts[0]]
            for p0, p1 in zip(pts, pts[1:]):
                L = math.hypot(p1[0] - p0[0], p1[1] - p0[1]); acc += L
                seg.append(p1)
                if acc >= (20 if on else 14):
                    if on and len(seg) > 1:
                        d.line([(x + 2, y + 3) for x, y in seg], fill=(0, 0, 0, 70), width=7)
                        d.line(seg, fill=(255, 255, 255, 240), width=6)
                    on = not on; acc = 0.0; seg = [p1]
        for (pt, name, t_pin) in ((pa, na, 0.05), (pb, nb, f1 - 0.12)):
            kf = (t - t_pin) * FPS
            if kf < 0:
                continue
            q = scr(pt)
            if name not in side:                              # label on the side away from the trail, shrunk to fit the frame
                other = scr(pb if pt is pa else pa)
                right = other[0] < q[0] if abs(other[0] - q[0]) > 40 else True
                ls = spec["label_size"]
                room = (W - 30 - (q[0] + 34)) if right else (q[0] - 54 - 30)
                while ls > 60 and text_w(d, name, font(lfont, ls)) > room:
                    ls -= 2
                if text_w(d, name, font(lfont, ls)) > room:   # no room either side: centre it above the pin
                    right, ls = None, spec["label_size"]
                side[name] = (right, ls)
            drop = (1 - ease_out(kf / 6)) * 70
            fr.alpha_composite(PIN, (int(q[0] - PIN.width / 2 + 4), int(q[1] - PIN.height + 12 - drop)))
            nch = min(len(name), max(0, int(kf - 3) + 1)) if kf >= 3 else 0          # one character a frame
            if nch:
                right, ls = side[name]
                li, bb = label_img(name[:nch], lfont, ls)
                full_w = text_w(d, name, font(lfont, ls))
                if right is None:
                    lx = min(W - 30 - full_w, max(30, q[0] - full_w / 2)); ly = q[1] - PIN.height - ls * 1.35
                else:
                    lx = q[0] + 34 if right else q[0] - 34 - full_w - 20; ly = q[1] - PIN.height * 0.62 - ls * 0.62
                fr.alpha_composite(li, (int(lx - 10), int(ly)))
        if f0 <= t:                                         # the plane, nose along the path; parks on B
            u = e
            a_, b_ = scr(arc(max(0.0, u - 0.01))), scr(arc(max(0.01, u)))
            ang = math.degrees(math.atan2(b_[1] - a_[1], b_[0] - a_[0]))
            pr = PL.rotate(-ang - 90, resample=Image.BICUBIC, expand=True)
            if t <= f1 + 0.4:
                al = 1.0 if t <= f1 else 1 - (t - f1) / 0.4
                p_ = pr if al >= 1 else Image.fromarray((np.asarray(pr) * np.array([1, 1, 1, al])).astype(np.uint8))
                fr.alpha_composite(p_, (int(b_[0] - pr.width / 2), int(b_[1] - pr.height / 2)))
        enc.write(fr.convert("RGB"))
    enc.close()


if __name__ == "__main__":
    spec, out = load_spec(sys.argv[1:], DEF)
    render(spec, out)
