# Journey animations for the Abu Hatzira story, on the engine's own vector map (tools/geomap.py look).
# Tal 2026-12-04: "journeys get an animated route" (Flight 1073: plane on a gold arc). A man on foot here, so a walker, not a plane.
#   python _route/make_route.py walk   -> src/route1.mp4  Tafilalt -> Algeria -> Tunisia -> Libya -> Damanhur, then a faint line on to
#                                         the Holy Land he never reached (Wikipedia: left Morocco 1879 via Algeria, Tunisia, Libya).
#   python _route/make_route.py gaza   -> src/route2.mp4  Damanhur -> along the coast -> Gaza (the Gaza family's own account, AFP 2021).
# The camera follows the walker. Run inside v1/.
import math, os, subprocess, sys
sys.path.insert(0, os.path.join(os.getcwd(), "../../../tools"))
from geomap import geo_zoom
from PIL import Image, ImageDraw, ImageFont, ImageFilter

GOLD = (250, 204, 39)
CFG = {
    "walk": dict(box=(-12, 40, 20, 47), hl=["Morocco", "Egypt"], dur=4.2, ww=15.0, ww1=11.0,
                 path=[(-4.26, 31.28), (-1.0, 33.2), (3.0, 35.4), (10.2, 36.6), (11.0, 34.0), (13.2, 32.8), (20.1, 32.1), (25.0, 31.6), (29.9, 31.2), (30.47, 31.03)],
                 ghost=[(30.47, 31.03), (32.5, 31.2), (35.2, 31.78)],
                 labels=[("TAFILALT", -4.26, 31.28, 0, 70), ("DAMANHUR", 30.47, 31.03, 0, 70), ("EGYPT", 30.0, 27.0, 1, 0), ("MOROCCO", -6.0, 32.6, 1, 0), ("HOLY LAND", 35.2, 31.78, 2, -110)],
                 out="src/route1.mp4"),
    "gaza": dict(box=(24, 42, 24, 38), hl=[], dur=3.4, ww=7.5, ww1=6.0,
                 path=[(30.47, 31.03), (31.4, 31.25), (32.3, 31.1), (33.0, 31.08), (33.8, 31.13), (34.25, 31.3), (34.45, 31.52)],
                 ghost=[],
                 labels=[("DAMANHUR", 30.47, 31.03, 0, 70), ("GAZA", 34.45, 31.52, 0, 34)],
                 out="src/route2.mp4"),
}
C = CFG[sys.argv[1]]
lon0, lon1, lat0, lat1 = C["box"]
spec = {"box": C["box"], "view0": ((lon0 + lon1) / 2, (lat0 + lat1) / 2, 20), "view1": ((lon0 + lon1) / 2, (lat0 + lat1) / 2, 20),
        "hl": [("countries.geojson", "NAME", n) for n in C["hl"]], "lines": [], "res": 6000}
pre = f"_route/{sys.argv[1]}"
geo_zoom("r", 0, 1, spec, pre)
# the same box growth as geomap.geo_zoom (so P() matches the picture it drew)
w_in = lon1 - lon0
for _ in range(4):
    kx = math.cos(math.radians((lat0 + lat1) / 2))
    for (vl, vt, vw) in (spec["view0"], spec["view1"]):
        m = vw * 1.12
        lon0, lon1 = min(lon0, vl - m / 2), max(lon1, vl + m / 2)
        lat1 = min(85.0, max(lat1, vt + 720 / 1080 * kx * m)); lat0 = max(-85.0, min(lat0, vt - 1200 / 1080 * kx * m))
kx = math.cos(math.radians((lat0 + lat1) / 2))
TW = int(min(9000, 6000 * max(1.0, (lon1 - lon0) / w_in))); TH = int(TW * (lat1 - lat0) / ((lon1 - lon0) * kx))
base = Image.open(pre + "_base.jpg").convert("RGB"); hl = Image.open(pre + "_hl.png").convert("RGBA")
assert base.size == (TW, TH), (base.size, TW, TH)
base.paste(hl, (0, 0), hl)
P = lambda lon, lat: ((lon - lon0) / (lon1 - lon0) * TW, (lat1 - lat) / (lat1 - lat0) * TH)
pts = [P(*p) for p in C["path"]]
seg = [math.dist(pts[i], pts[i + 1]) for i in range(len(pts) - 1)]
L = sum(seg)
def at(e):          # point at fraction e of the path length
    d = e * L
    for i, s in enumerate(seg):
        if d <= s or i == len(seg) - 1:
            f = min(1, d / s) if s else 0
            return (pts[i][0] + (pts[i + 1][0] - pts[i][0]) * f, pts[i][1] + (pts[i + 1][1] - pts[i][1]) * f)
        d -= s
fonts = "fonts"
anton = [f for f in os.listdir(fonts) if f.lower().startswith("anton")]
font = ImageFont.truetype(os.path.join(fonts, anton[0]), 66) if anton else ImageFont.truetype("C:/Windows/Fonts/impact.ttf", 66)
fsmall = ImageFont.truetype(os.path.join(fonts, anton[0]), 54) if anton else ImageFont.truetype("C:/Windows/Fonts/impact.ttf", 52)
sym = ImageFont.truetype("C:/Windows/Fonts/seguisym.ttf", 150)
wk = Image.new("RGBA", (220, 220), (0, 0, 0, 0)); ImageDraw.Draw(wk).text((20, -10), "\U0001F6B6", font=sym, fill=(255, 255, 255, 255))
wk = wk.crop(wk.getbbox()).transpose(Image.FLIP_LEFT_RIGHT)          # the glyph faces left; he walks east
sh = Image.new("RGBA", (wk.width + 30, wk.height + 30), (0, 0, 0, 0)); a = wk.split()[3].filter(ImageFilter.GaussianBlur(5))
blk = Image.new("RGBA", wk.size, (0, 0, 0, 0)); blk.putalpha(a.point(lambda v: v * 0.7)); sh.paste(blk, (12, 14), blk); sh.paste(wk, (6, 6), wk)
WK = sh
FPS, DUR = 30, C["dur"]
N = int(FPS * DUR)
os.makedirs(pre + "_f", exist_ok=True)
deg = TW / (lon1 - lon0)
for i in range(N):
    u = i / (N - 1)
    prog = min(1, max(0, (u - 0.08) / 0.80)); e = prog * prog * (3 - 2 * prog)
    wx, wy = at(e)
    ww = (C["ww"] + (C["ww1"] - C["ww"]) * u) * deg          # window width in map px, a slow push in
    wh = ww * 1920 / 1080
    cx = min(max(wx, P(lon0, 0)[0] + ww / 2), TW - ww / 2); cy = wy
    box = (int(cx - ww / 2), int(cy - wh * 0.40), int(cx + ww / 2), int(cy - wh * 0.40 + wh))
    fr = base.crop(box).resize((1080, 1920), Image.LANCZOS).convert("RGBA")
    sc = 1080 / (box[2] - box[0]); tr = lambda p: ((p[0] - box[0]) * sc, (p[1] - box[1]) * sc)
    d = ImageDraw.Draw(fr)
    if C["ghost"] and e >= 0.999:          # the leg he never walked: faint grey dashes
        gp = [tr(P(*p)) for p in C["ghost"]]
        for j in range(len(gp) - 1):
            n = 14
            for k in range(0, n, 2):
                a_ = (gp[j][0] + (gp[j + 1][0] - gp[j][0]) * k / n, gp[j][1] + (gp[j + 1][1] - gp[j][1]) * k / n)
                b_ = (gp[j][0] + (gp[j + 1][0] - gp[j][0]) * (k + 1) / n, gp[j][1] + (gp[j + 1][1] - gp[j][1]) * (k + 1) / n)
                d.line([a_, b_], fill=(200, 200, 200, 150), width=7)
    trail = [tr(at(e * k / 160)) for k in range(161)] if e > 0 else []
    for k in range(0, len(trail) - 1, 2):
        d.line([trail[k], trail[k + 1]], fill=GOLD + (255,), width=10)
    for (lab, lon, lat, kind, dy) in C["labels"]:
        q = tr(P(lon, lat))
        if kind == 2 and not (C["ghost"] and e >= 0.999):
            continue
        if not (0 <= q[0] <= 1080 and 0 <= q[1] <= 1920):          # off screen: never pull a label to the edge
            continue
        if kind == 0:
            r = 15; d.ellipse([q[0] - r, q[1] - r, q[0] + r, q[1] + r], fill=GOLD + (255,), outline=(20, 20, 20, 255), width=4)
        f_ = font if kind == 0 else fsmall
        tb = d.textbbox((0, 0), lab, font=f_); tw = tb[2] - tb[0]
        tx = min(1040 - tw, max(40, q[0] - tw / 2 - (60 if lab == 'GAZA' else 0))); ty = q[1] + dy if kind != 1 else q[1]
        col = (255, 255, 255, 255) if kind == 0 else ((250, 204, 39, 230) if kind == 1 else (220, 220, 220, 200))
        if -100 < tx < 1080 and -100 < ty < 1920:
            d.text((tx + 3, ty + 4), lab, font=f_, fill=(0, 0, 0, 200)); d.text((tx, ty), lab, font=f_, fill=col)
    if e > 0:
        p = tr((wx, wy)); bob = 6 * math.sin(i * 0.9)
        fr.paste(WK, (int(p[0] - WK.width / 2), int(p[1] - WK.height + 10 + bob)), WK)
    fr.convert("RGB").save(f"{pre}_f/{i:03d}.jpg", quality=92)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", str(FPS), "-i", f"{pre}_f/%03d.jpg", "-c:v", "libx264", "-crf", "16", "-pix_fmt", "yuv420p", C["out"]], check=True)
print("route ok", C["out"], N, "frames")
