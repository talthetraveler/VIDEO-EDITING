"""Shared helpers for the fx/ clip generators (clipping, socialcard, retroscreen, maphop).

Every generator writes ONE 1080x1920, 30 fps, H.264, yuv420p, LIMITED-range (tv), bt709-tagged mp4 with no audio,
ready to drop into a story.py CLIPS entry:   "name": ("path/to/clip.mp4", 0, <dur>, 1.0)

Frames are drawn with PIL and piped raw into ffmpeg (no frame files on disk, one process, low RAM).
"""
import json, math, os, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H, FPS = 1080, 1920, 30
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "../../../.."))
WINF = "C:/Windows/Fonts/"
BRANDF = os.path.join(REPO, "assets/brand/fonts/")

# generic look-alike fonts that exist on this machine (Windows + assets/brand/fonts)
FONTS = {
    "serif": WINF + "pala.ttf", "serif-i": WINF + "palai.ttf", "serif-b": WINF + "palab.ttf", "serif-bi": WINF + "palabi.ttf",
    "georgia": WINF + "georgia.ttf", "georgia-i": WINF + "georgiai.ttf", "georgia-b": WINF + "georgiab.ttf",
    "mono": WINF + "cour.ttf", "mono-b": WINF + "courbd.ttf", "lucida": WINF + "lucon.ttf", "consolas": WINF + "consola.ttf",
    "sans": WINF + "segoeui.ttf", "sans-b": WINF + "segoeuib.ttf", "sans-sb": WINF + "seguisb.ttf", "sans-black": WINF + "seguibl.ttf",
    "arial": WINF + "arial.ttf", "arial-b": WINF + "arialbd.ttf", "tahoma": WINF + "tahoma.ttf", "tahoma-b": WINF + "tahomabd.ttf",
    "mssans": WINF + "micross.ttf", "times": WINF + "times.ttf", "verdana": WINF + "verdana.ttf",
    "anton": BRANDF + "Anton-Regular.ttf", "oswald": BRANDF + "Oswald.ttf", "bebas": BRANDF + "BebasNeue-Regular.ttf",
}
_fc = {}


def font(name, size):
    key = (name, int(size))
    if key not in _fc:
        path = FONTS.get(name, name)
        if not os.path.exists(path):                      # graceful fallback chain
            path = FONTS["sans-b"] if os.path.exists(FONTS["sans-b"]) else FONTS["arial-b"]
        _fc[key] = ImageFont.truetype(path, int(size))
    return _fc[key]


def rgb(c, a=None):
    """'#FACC27' / 'FACC27' / (r,g,b) -> (r,g,b) or (r,g,b,a)."""
    if isinstance(c, (tuple, list)):
        t = tuple(int(x) for x in c[:3])
    else:
        c = c.lstrip("#")
        t = tuple(int(c[i:i + 2], 16) for i in (0, 2, 4))
    return t if a is None else t + (int(a),)


def clamp(x, a=0.0, b=1.0):
    return a if x < a else b if x > b else x


def ease_out(u):
    u = clamp(u); return 1 - (1 - u) ** 3


def ease_io(u):
    u = clamp(u); return u * u * (3 - 2 * u)


def ramp(t, t0, dur):
    """0 before t0, linear 0->1 over dur, 1 after."""
    return clamp((t - t0) / dur) if dur > 0 else float(t >= t0)


def load_spec(argv, defaults):
    """`gen.py spec.json out.mp4` or `gen.py out.mp4 --key value ...` (values parsed as JSON when they parse)."""
    spec = dict(defaults)
    args = list(argv)
    if args and args[0].lower().endswith(".json"):
        with open(args.pop(0), encoding="utf-8") as f:
            spec.update(json.load(f))
    if not args:
        sys.exit(__import__("__main__").__doc__)
    out = args.pop(0)
    while args:
        k = args.pop(0).lstrip("-").replace("-", "_")
        v = args.pop(0) if args else "true"
        try:
            spec[k] = json.loads(v)
        except Exception:
            spec[k] = v
    return spec, out


# ---------------------------------------------------------------- textures
def paper(w, h, tint=(243, 240, 233), seed=1, grain=3.5, blotch=5.0):
    """Off-white paper: per-pixel grain + soft low-frequency blotches + a few fibres. RGB."""
    rng = np.random.default_rng(seed)
    base = np.empty((h, w, 3), np.float32); base[:] = tint
    small = rng.normal(0, 1, (max(2, h // 64), max(2, w // 64))).astype(np.float32)
    bl = np.asarray(Image.fromarray(((small - small.min()) / (np.ptp(small) + 1e-6) * 255).astype(np.uint8)).resize((w, h), Image.BICUBIC), np.float32) / 255 - 0.5
    base += (bl * blotch * 2)[..., None]
    base += rng.normal(0, grain, (h, w, 1)).astype(np.float32)
    im = Image.fromarray(np.clip(base, 0, 255).astype(np.uint8))
    d = ImageDraw.Draw(im)
    for _ in range(int(w * h / 60000)):                   # faint fibres
        x, y = rng.uniform(0, w), rng.uniform(0, h); a = rng.uniform(0, math.pi); L = rng.uniform(8, 30)
        d.line([(x, y), (x + L * math.cos(a), y + L * math.sin(a))], fill=tuple(int(v - 14) for v in tint), width=1)
    return im


def wood(w, h, seed=3, dark=(92, 48, 24), light=(150, 86, 46), plank=420):
    """A warm desk: vertical grain along y, plank seams. RGB."""
    rng = np.random.default_rng(seed)
    x = np.arange(w, dtype=np.float32)
    g = np.zeros(w, np.float32)
    for k, amp in ((7, 1.0), (23, 0.5), (71, 0.3), (190, 0.2)):
        ph = rng.uniform(0, 6.28); g += amp * np.sin(x / w * k * 6.28 + ph + 0.8 * np.sin(x / w * 3 * k + ph))
    g = (g - g.min()) / (np.ptp(g) + 1e-6)
    yv = rng.normal(0, 1, (h // 40 + 2, w // 6 + 2)).astype(np.float32)
    yv = np.asarray(Image.fromarray(((yv - yv.min()) / np.ptp(yv) * 255).astype(np.uint8)).resize((w, h), Image.BICUBIC), np.float32) / 255
    m = np.clip(0.65 * g[None, :] + 0.35 * yv, 0, 1)
    img = np.array(dark, np.float32)[None, None] * (1 - m[..., None]) + np.array(light, np.float32)[None, None] * m[..., None]
    img += rng.normal(0, 4, (h, w, 1))
    for sx in range(plank // 2, w, plank):
        img[:, sx:sx + 3] *= 0.55
    return Image.fromarray(np.clip(img, 0, 255).astype(np.uint8))


def vignette(im, strength=0.35):
    w, h = im.size
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    r = np.sqrt(((xx - w / 2) / (w / 2)) ** 2 + ((yy - h / 2) / (h / 2)) ** 2) / 1.414
    m = 1 - strength * np.clip(r, 0, 1) ** 2
    a = np.asarray(im.convert("RGB"), np.float32) * m[..., None]
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))


def torn_edge(w, amp=9, seed=2):
    """y offsets (0..amp) for a torn paper edge, one per x pixel."""
    rng = np.random.default_rng(seed)
    pts, x = [], 0
    while x < w + 20:
        pts.append((x, rng.uniform(0, amp) if rng.random() > 0.15 else rng.uniform(amp * 0.6, amp)))
        x += rng.uniform(4, 13)
    xs = np.array([p[0] for p in pts]); ys = np.array([p[1] for p in pts])
    return np.interp(np.arange(w), xs, ys)


# ---------------------------------------------------------------- backgrounds
class Background:
    """bg = video path | image path | 'paper' | 'wood' | '#hex'. frame(i) -> RGB 1080x1920.
    bg_filter: extra ffmpeg filters for a video (e.g. 'eq=brightness=-0.08,gblur=sigma=2')."""

    def __init__(self, bg, start=0.0, dur=10.0, vf="", dim=0.0, seed=1):
        self.proc = None; self.still = None; self.last = None; self.dim = dim
        if not bg or bg == "paper":
            self.still = vignette(paper(W, H, seed=seed), 0.25)
        elif bg == "wood":
            self.still = wood(W, H, seed=seed)
        elif isinstance(bg, str) and bg.startswith("#"):
            self.still = Image.new("RGB", (W, H), rgb(bg))
        elif os.path.splitext(bg)[1].lower() in (".jpg", ".jpeg", ".png", ".webp"):
            im = Image.open(bg).convert("RGB"); s = max(W / im.width, H / im.height)
            im = im.resize((math.ceil(im.width * s), math.ceil(im.height * s)), Image.LANCZOS)
            self.still = im.crop(((im.width - W) // 2, (im.height - H) // 2, (im.width - W) // 2 + W, (im.height - H) // 2 + H))
        else:
            chain = f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps={FPS},setsar=1" + ("," + vf if vf else "") + ",format=rgb24"
            self.proc = subprocess.Popen(["ffmpeg", "-v", "error", "-ss", str(start), "-t", str(dur + 0.5), "-i", bg, "-vf", chain,
                                          "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
        if self.still is not None and dim:
            self.still = Image.blend(self.still, Image.new("RGB", (W, H), 0), dim)

    def frame(self, i):
        if self.still is not None:
            return self.still.copy()
        buf = self.proc.stdout.read(W * H * 3)
        if len(buf) == W * H * 3:
            self.last = Image.frombytes("RGB", (W, H), buf)
            if self.dim:
                self.last = Image.blend(self.last, Image.new("RGB", (W, H), 0), self.dim)
        if self.last is None:
            raise SystemExit("background video gave no frames - check the path and bg_start")
        return self.last.copy()                            # short source: hold its last frame

    def close(self):
        if self.proc:
            self.proc.kill(); self.proc.stdout.close(); self.proc.wait()


# ---------------------------------------------------------------- output
class Encoder:
    def __init__(self, out, crf=16):
        os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
        self.out = out; self.n = 0
        self.p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                                   "-i", "-", "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p,setparams=range=tv:color_primaries=bt709:color_trc=bt709:colorspace=bt709",
                                   "-c:v", "libx264", "-preset", "medium", "-crf", str(crf), "-color_range", "tv",
                                   "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
                                   "-movflags", "+faststart", "-an", out], stdin=subprocess.PIPE)

    def write(self, im):
        if im.size != (W, H):
            raise ValueError(f"frame is {im.size}, expected {W}x{H}")
        self.p.stdin.write(im.convert("RGB").tobytes()); self.n += 1

    def close(self):
        self.p.stdin.close(); rc = self.p.wait()
        if rc:
            raise SystemExit(f"ffmpeg failed ({rc}) writing {self.out}")
        pr = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                             "stream=width,height,pix_fmt,color_range,color_space,r_frame_rate,nb_frames", "-of", "csv=p=0", self.out],
                            capture_output=True, text=True).stdout.strip()
        print(f"{self.out}: {self.n} frames ({self.n / FPS:.2f} s) | {pr}")


# ---------------------------------------------------------------- drawing helpers
def text_w(d, s, f, spacing=0):
    if not s:
        return 0
    return d.textlength(s, font=f) + spacing * max(0, len(s) - 1)


def draw_spaced(d, xy, s, f, fill, spacing=0):
    """draw text with extra letter spacing (small-caps headers)."""
    x, y = xy
    if not spacing:
        d.text((x, y), s, font=f, fill=fill); return
    for ch in s:
        d.text((x, y), ch, font=f, fill=fill); x += d.textlength(ch, font=f) + spacing


def wrap_words(d, text, f, maxw):
    """-> list of lines, each a list of (word, x0, x1) relative to the line start."""
    lines, cur, x = [], [], 0.0
    sp = d.textlength(" ", font=f)
    for wd in text.split():
        ww = d.textlength(wd, font=f)
        if cur and x + ww > maxw:
            lines.append(cur); cur, x = [], 0.0
        cur.append((wd, x, x + ww)); x += ww + sp
    if cur:
        lines.append(cur)
    return lines


def norm(w):
    return "".join(ch for ch in w.lower() if ch.isalnum() or ch in "$%")


def find_phrase(words, phrase):
    """words: list of (word, ...) in reading order -> indices of the first match of phrase (punctuation-insensitive)."""
    target = [norm(p) for p in phrase.split() if norm(p)]
    keys = [norm(w[0]) for w in words]
    for i in range(len(keys) - len(target) + 1):
        if keys[i:i + len(target)] == target:
            return list(range(i, i + len(target)))
    raise SystemExit(f"phrase not found in the text: {phrase!r}")


def hand_ellipse(cx, cy, rx, ry, prog, seed=5, rot=-4, overshoot=1.12, start=200):
    """points of a hand-drawn ellipse, drawn up to prog (0..1)."""
    rng = np.random.default_rng(seed)
    ph = rng.uniform(0, 6.28, 3)
    n = max(2, int(160 * prog))
    tot = 2 * math.pi * overshoot * prog
    cr, sr = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    pts = []
    for k in range(n + 1):
        a = math.radians(start) + tot * k / n
        wob = 1 + 0.035 * math.sin(2 * a + ph[0]) + 0.02 * math.sin(5 * a + ph[1]) + 0.05 * (k / max(1, n)) * prog   # spirals out a little
        x, y = rx * wob * math.cos(a), ry * wob * math.sin(a)
        pts.append((cx + x * cr - y * sr, cy + x * sr + y * cr))
    return pts


def stroke(d, pts, fill, width):
    if len(pts) < 2:
        return
    d.line(pts, fill=fill, width=int(width), joint="curve")
    r = width / 2
    for p in (pts[0], pts[-1]):
        d.ellipse([p[0] - r, p[1] - r, p[0] + r, p[1] + r], fill=fill)


def place(world, cx, cy, scale, rot_deg, ox=W / 2, oy=H / 2, size=(W, H), resample=Image.BICUBIC, fill=None):
    """Render `world` (RGBA) into a frame so world point (cx,cy) lands at (ox,oy), scaled and rotated (degrees, + = clockwise).
    Uses a box-filtered reduction first when shrinking a lot, so small type stays clean."""
    k = 1
    while scale * k * 2 <= 1.0 and min(world.size) // (k * 2) > 8:
        k *= 2
    src = world.reduce(k) if k > 1 else world
    s = scale * k; cx, cy = cx / k, cy / k
    a = math.radians(rot_deg); ca, sa = math.cos(a), math.sin(a)
    # inverse map: output (x,y) -> source
    ia, ib = ca / s, sa / s
    ic, id_ = -sa / s, ca / s
    c0 = cx - ia * ox - ib * oy
    f0 = cy - ic * ox - id_ * oy
    return src.transform(size, Image.AFFINE, (ia, ib, c0, ic, id_, f0), resample=resample, fillcolor=fill if fill is not None else ((0, 0, 0, 0) if src.mode == "RGBA" else (0, 0, 0)))


def shadow_of(rgba, blur=18, offset=(0, 14), opacity=0.45, pad=0):
    a = rgba.split()[3]
    sh = Image.new("RGBA", rgba.size, (0, 0, 0, 0))
    sh.putalpha(a.filter(ImageFilter.GaussianBlur(blur)).point(lambda v: int(v * opacity)))
    out = Image.new("RGBA", rgba.size, (0, 0, 0, 0))
    out.alpha_composite(sh, (offset[0], offset[1]))
    return out


def with_alpha(im, a):
    if a >= 0.999:
        return im
    im = im.copy(); al = im.split()[3].point(lambda v: int(v * a)); im.putalpha(al); return im


# ---------------------------------------------------------------- layout: a "doc" is paper + a list of positioned words
class Doc:
    def __init__(self):
        self.items = []          # (text, x, y, fontname, size, fill, spacing)
        self.words = []          # (word, x0, top, x1, size, line_id)

    def text(self, s, x, y, fname, size, fill=(22, 20, 18), spacing=0, line=None, words=True):
        self.items.append((s, x, y, fname, size, fill, spacing))
        if words and line is not None:
            d = ImageDraw.Draw(Image.new("L", (1, 1))); f = font(fname, size); cx = x
            for wd in s.split(" "):
                if wd:
                    ww = text_w(d, wd, f, spacing)
                    self.words.append((wd, cx, y, cx + ww, size, line))
                    cx += ww + text_w(d, " ", f) + spacing * 2
                else:
                    cx += text_w(d, " ", f)

    def boxes(self, phrase, pad_x=0.10, top=0.10, bot=1.12):
        """per-line rectangles covering the phrase, in reading order."""
        idx = find_phrase(self.words, phrase)
        lines = {}
        for i in idx:
            wd, x0, y, x1, s, ln = self.words[i]
            if ln not in lines:
                lines[ln] = [x0, y + top * s, x1, y + bot * s, s]
            else:
                lines[ln][2] = x1
        return [(b[0] - pad_x * b[4], b[1], b[2] + pad_x * b[4], b[3]) for b in lines.values()]


def draw_items(layer, doc, alpha=1.0, upto_line=None):
    d = ImageDraw.Draw(layer)
    for (s, x, y, fn, size, fill, sp) in doc.items:
        draw_spaced(d, (x, y), s, font(fn, size), tuple(fill[:3]) + (int(255 * alpha),), sp)


def wipe(d, rects, prog, color, off=(0, 0)):
    """highlighter: fills the rects left->right across lines by total length * prog."""
    rects = [(r[0] - off[0], r[1] - off[1], r[2] - off[0], r[3] - off[1]) for r in rects]
    total = sum(r[2] - r[0] for r in rects)
    left = total * clamp(prog)
    for (x0, y0, x1, y1) in rects:
        if left <= 0:
            break
        w = min(x1 - x0, left)
        d.rectangle([x0, y0, x0 + w, y1], fill=color)
        left -= w




def word_rects(doc, phrase, pad_x=0.08, top=0.10, bot=1.12):
    """one rect per word of the phrase; a word's rect runs on to the next word on the same line, so the bar is continuous."""
    idx = find_phrase(doc.words, phrase)
    out = []
    for j, i in enumerate(idx):
        wd, x0, y, x1, s, ln = doc.words[i]
        if j + 1 < len(idx) and doc.words[idx[j + 1]][5] == ln:
            x1 = doc.words[idx[j + 1]][1]
        out.append((x0 - (pad_x * s if j == 0 or doc.words[idx[j - 1]][5] != ln else 0), y + top * s,
                    x1 + (pad_x * s if j + 1 == len(idx) or doc.words[idx[j + 1]][5] != ln else 0), y + bot * s))
    return out


def highlight(d, doc, h, t, color, fps=FPS, default_frames=9, off=(0, 0), **kw):
    """h = {"text": phrase, "t": start s, "frames": n}  -> one linear left-to-right wipe over n frames, or
       h = {"text": phrase, "times": [s per word]}       -> each word fills on its own spoken time (in sync with the narrator)."""
    rects = word_rects(doc, h["text"], **kw)
    rects = [(r[0] - off[0], r[1] - off[1], r[2] - off[0], r[3] - off[1]) for r in rects]
    if "times" in h:
        ts = list(h["times"])
        for j, r in enumerate(rects):
            t0 = ts[min(j, len(ts) - 1)]
            t1 = ts[j + 1] if j + 1 < len(ts) else t0 + 0.2
            u = clamp((t - t0) / max(1 / fps, min(t1 - t0, 0.3)))
            if u > 0:
                d.rectangle([r[0], r[1], r[0] + (r[2] - r[0]) * u, r[3]], fill=color)
    else:
        wipe(d, rects, ramp(t, h["t"], h.get("frames", default_frames) / fps), color)
