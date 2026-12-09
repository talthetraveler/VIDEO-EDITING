# Dubai -> Tel Aviv route animation on the same map the engine draws (tools/geomap.py projection). Tal 2026-12-04: "From Dubai to
# Tel Aviv, and then make like a nice animation." Output: src/route.mp4 (1080x1920, 30 fps).
import math, subprocess, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
lon0, lon1, lat0, lat1 = 26, 64, 16, 40
w_in = lon1 - lon0
for _ in range(4):
    kx = math.cos(math.radians((lat0 + lat1) / 2))
    for (vl, vt, vw) in ((45, 28.5, 40), (44.0, 28.7, 31.0)):
        m = vw * 1.12
        lon0, lon1 = min(lon0, vl - m / 2), max(lon1, vl + m / 2)
        lat1 = min(85.0, max(lat1, vt + 720 / 1080 * kx * m)); lat0 = max(-85.0, min(lat0, vt - 1200 / 1080 * kx * m))
kx = math.cos(math.radians((lat0 + lat1) / 2))
TW = int(min(9000, 4400 * max(1.0, (lon1 - lon0) / w_in))); TH = int(TW * (lat1 - lat0) / ((lon1 - lon0) * kx))
base = Image.open("photos/_geo5_base.jpg").convert("RGB"); hl = Image.open("photos/_geo5_hl.png").convert("RGBA")
assert base.size == (TW, TH), (base.size, TW, TH)
base.paste(hl, (0, 0), hl)
P = lambda lon, lat: ((lon - lon0) / (lon1 - lon0) * TW, (lat1 - lat) / (lat1 - lat0) * TH)
DXB, TLV = P(55.30, 25.25), P(34.80, 32.10)
# window: both cities inside, route centred a little high (captions sit at ~60%)
cx, cy = (DXB[0] + TLV[0]) / 2, (DXB[1] + TLV[1]) / 2 + 120
W0 = (DXB[0] - TLV[0]) * 1.55          # source width of the window at the start; push in 8% over the shot
FPS, DUR = 30, 3.6
GOLD = (250, 204, 39)
font = ImageFont.truetype("fonts/" + [f for f in os.listdir("fonts") if f.lower().startswith("anton")][0], 64) if any(f.lower().startswith("anton") for f in os.listdir("fonts")) else ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", 60)
def arc(t):          # a gentle arc between the cities (bows north), t in 0..1
    x = DXB[0] + (TLV[0] - DXB[0]) * t; y = DXB[1] + (TLV[1] - DXB[1]) * t
    nx, ny = -(TLV[1] - DXB[1]), (TLV[0] - DXB[0]); L = math.hypot(nx, ny)
    bow = 0.16 * math.hypot(TLV[0] - DXB[0], TLV[1] - DXB[1]) * math.sin(math.pi * t)
    return x + nx / L * bow * (1 if ny < 0 else -1), y + ny / L * bow * (1 if ny < 0 else -1)
def plane(size):
    im = Image.new("RGBA", (size, size), (0, 0, 0, 0)); d = ImageDraw.Draw(im); s = size / 100
    body = [(50, 4), (55, 14), (55, 40), (95, 58), (95, 66), (55, 56), (54, 80), (66, 90), (66, 96), (50, 91), (34, 96), (34, 90), (46, 80), (45, 56), (5, 66), (5, 58), (45, 40), (45, 14)]
    d.polygon([(x * s, y * s) for x, y in body], fill=(255, 255, 255, 255))
    sh = im.split()[3].filter(ImageFilter.GaussianBlur(4)); shadow = Image.new("RGBA", im.size, (0, 0, 0, 0)); shadow.putalpha(sh.point(lambda v: v * 0.6))
    out = Image.new("RGBA", (size + 20, size + 20), (0, 0, 0, 0)); out.paste(shadow, (14, 16), shadow); out.paste(im, (10, 10), im); return out
PL = plane(130)
os.makedirs("_route/f", exist_ok=True)
N = int(FPS * DUR)
for i in range(N):
    u = i / (N - 1)
    z = 1 + 0.08 * u
    w = W0 / z; h = w * 1920 / 1080
    box = (int(cx - w / 2), int(cy - h * 0.42), int(cx + w / 2), int(cy - h * 0.42 + h))
    fr = base.crop(box).resize((1080, 1920), Image.LANCZOS).convert("RGBA")
    sc = 1080 / (box[2] - box[0])
    tr = lambda p: ((p[0] - box[0]) * sc, (p[1] - box[1]) * sc)
    d = ImageDraw.Draw(fr)
    prog = min(1, max(0, (u - 0.10) / 0.78))           # the flight takes 78% of the shot, eased
    e = prog * prog * (3 - 2 * prog)
    pts = [tr(arc(k / 120 * e)) for k in range(121)] if e > 0 else []
    for k in range(0, len(pts) - 1, 2):                # dashed gold line
        d.line([pts[k], pts[k + 1]], fill=GOLD + (255,), width=9)
    for (lab, p, dx, dy) in (("DUBAI", DXB, -40, 34), ("TEL AVIV", TLV, -40, -110)):
        q = tr(p); r = 14
        d.ellipse([q[0] - r, q[1] - r, q[0] + r, q[1] + r], fill=GOLD + (255,), outline=(20, 20, 20, 255), width=4)
        tb = d.textbbox((0, 0), lab, font=font); tw = tb[2] - tb[0]
        tx = min(1040 - tw, max(40, q[0] + dx - tw / 2 + 40)); ty = q[1] + dy
        d.text((tx + 3, ty + 4), lab, font=font, fill=(0, 0, 0, 200)); d.text((tx, ty), lab, font=font, fill=(255, 255, 255, 255))
    if e > 0:
        a, b = tr(arc(max(0, e - 0.01))), tr(arc(e if e > 0.01 else 0.01))
        ang = math.degrees(math.atan2(b[1] - a[1], b[0] - a[0]))
        p_ = PL.rotate(-ang - 90, resample=Image.BICUBIC, expand=True)
        fr.paste(p_, (int(b[0] - p_.width / 2), int(b[1] - p_.height / 2)), p_)
    fr.convert("RGB").save(f"_route/f/{i:03d}.jpg", quality=92)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", str(FPS), "-i", "_route/f/%03d.jpg", "-c:v", "libx264", "-crf", "16", "-pix_fmt", "yuv420p", "src/route.mp4"], check=True)
print("route ok", N, "frames")
