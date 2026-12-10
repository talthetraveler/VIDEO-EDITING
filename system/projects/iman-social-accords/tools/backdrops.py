# backdrops.py - the V2 backgrounds in the "Levels of editing" (Alliance reel) finish, drawn in code, 1080x1920 PNG:
#   violet.png    lavender -> deep violet gradient, soft ink blooms in two corners, fine grain (the Alliance signature)
#   magenta.png   pink -> magenta gradient, same treatment
#   parchment.png warm paper with fibres, stains, darker edges and two torn-paper strips (top-left, bottom-right)
#   newsprint.png parchment with real headline screenshots printed faintly into it (multiply, desaturated)
# Every backdrop keeps the top-right corner dark enough for the white SA wordmark (checked on stills).
import os, random, sys
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance, ImageChops, ImageOps

W, H = 1080, 1920
OUT = sys.argv[1] if len(sys.argv) > 1 else "A:/CLAUDE WORK/studio-data/iman-broll/bg"
SH = "A:/CLAUDE WORK/studio-data/iman-broll/shots/"
os.makedirs(OUT, exist_ok=True)
rnd = random.Random(11)


def grain(im, amt=10):
    n = Image.effect_noise((W, H), amt * 3).convert("L")
    n = n.point(lambda v: 128 + (v - 128) * 0.35)
    return Image.composite(im, ImageChops.overlay(im, Image.merge("RGB", (n, n, n))), Image.new("L", (W, H), 150))


def gradient(top, bottom):
    g = Image.new("RGB", (1, H))
    for y in range(H):
        a = y / (H - 1)
        g.putpixel((0, y), tuple(int(top[i] * (1 - a) + bottom[i] * a) for i in range(3)))
    return g.resize((W, H))


def blooms(im, col, spots):
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    for (cx, cy, r, a) in spots:
        for k in range(6):
            rr = r * (1 - k * 0.12)
            d.ellipse([cx - rr + rnd.randint(-30, 30), cy - rr * 0.7 + rnd.randint(-30, 30), cx + rr, cy + rr * 0.7], fill=(*col, int(a * 255 / 6)))
    layer = layer.filter(ImageFilter.GaussianBlur(60))
    return Image.alpha_composite(im.convert("RGBA"), layer).convert("RGB")


def top_dark(im, strength=0.45, h=420):
    m = Image.new("L", (W, H), 0)
    d = ImageDraw.Draw(m)
    for y in range(h):
        d.line([(0, y), (W, y)], fill=int(255 * (1 - y / h) ** 1.4))
    return Image.composite(ImageEnhance.Brightness(im).enhance(strength), im, m)


def violet(top=(150, 120, 245), bottom=(70, 40, 180), ink=(40, 20, 120), name="violet.png"):
    im = gradient(top, bottom)
    im = blooms(im, ink, [(80, 1750, 420, 0.55), (1000, 120, 360, 0.5), (980, 1650, 260, 0.35)])
    im = blooms(im, (255, 255, 255), [(300, 600, 320, 0.10)])
    im = grain(im, 8)
    im = top_dark(im, 0.55, 360)
    im.save(os.path.join(OUT, name))


def parchment(name="parchment.png", news=False):
    base = Image.new("RGB", (W // 3, H // 3), (232, 220, 196))
    px = base.load()
    for y in range(base.height):
        for x in range(base.width):
            n = rnd.randint(-10, 10)
            px[x, y] = (232 + n, 220 + n, 196 + n - 3)
    im = base.resize((W, H), Image.BICUBIC).filter(ImageFilter.GaussianBlur(0.8))
    # fibres
    d = ImageDraw.Draw(im)
    for _ in range(900):
        x, y = rnd.randint(0, W), rnd.randint(0, H)
        l = rnd.randint(8, 40)
        c = rnd.randint(170, 205)
        d.line([(x, y), (x + rnd.randint(-l, l), y + rnd.randint(-6, 6))], fill=(c, c - 10, c - 28), width=1)
    # stains
    st = Image.new("L", (W, H), 0)
    sd = ImageDraw.Draw(st)
    for _ in range(9):
        cx, cy, r = rnd.randint(0, W), rnd.randint(0, H), rnd.randint(80, 260)
        sd.ellipse([cx - r, cy - r, cx + r, cy + r], fill=rnd.randint(18, 40))
    st = st.filter(ImageFilter.GaussianBlur(40))
    im = Image.composite(ImageEnhance.Brightness(im).enhance(0.82), im, st)
    if news:   # faint real headlines printed into the paper
        y = 120
        for f in ("bbc_parastoo.png", "rferl_bibi.png", "a18_report.png", "ewtn_nigeria.png", "voa_girls.png"):
            p = SH + f
            if not os.path.exists(p):
                continue
            s = Image.open(p).convert("L").crop((0, 200, 1080, 900))
            s = ImageOps.autocontrast(s).filter(ImageFilter.GaussianBlur(1.1)).point(lambda v: 255 - int((255 - v) * 0.17))
            s = s.rotate(rnd.uniform(-3, 3), expand=False, fillcolor=255)
            band = Image.new("L", (W, H), 255)
            band.paste(s, (rnd.randint(-60, 20), y))
            im = ImageChops.multiply(im, Image.merge("RGB", (band, band, band)))
            y += 380
    # darker edges (vignette)
    v = Image.new("L", (W, H), 0)
    ImageDraw.Draw(v).ellipse([-W * 0.2, -H * 0.1, W * 1.2, H * 1.1], fill=255)
    v = v.filter(ImageFilter.GaussianBlur(140))
    im = Image.composite(im, ImageEnhance.Brightness(im).enhance(0.6), v)
    # torn-paper strips (a lighter sheet with a ragged edge laid over two corners)
    for corner in ("tl", "br"):
        sheet = Image.new("L", (W, H), 0)
        sd = ImageDraw.Draw(sheet)
        pts = []
        if corner == "tl":
            for i in range(0, 41):
                x = i * 14
                pts.append((x, 260 - i * 6 + rnd.randint(-10, 10)))
            poly = [(0, 0), (560, 0)] + pts[::-1] + [(0, 260)]
        else:
            for i in range(0, 41):
                x = W - i * 14
                pts.append((x, H - 300 + i * 7 + rnd.randint(-10, 10)))
            poly = [(W, H), (W - 560, H)] + pts[::-1] + [(W, H - 300)]
        sd.polygon(poly, fill=255)
        sheet = sheet.filter(ImageFilter.GaussianBlur(1.5))
        light = ImageEnhance.Brightness(im).enhance(1.08)
        shadow = sheet.filter(ImageFilter.GaussianBlur(10)).point(lambda v: int(v * 0.5))
        im = Image.composite(ImageEnhance.Brightness(im).enhance(0.75), im, shadow)
        im = Image.composite(light, im, sheet)
    im = top_dark(im, 0.32, 430)
    im.save(os.path.join(OUT, name))


violet()
violet((255, 120, 220), (170, 30, 170), (90, 10, 90), "magenta.png")
violet((60, 40, 120), (12, 8, 30), (0, 0, 0), "night.png")
parchment()
parchment("newsprint.png", news=True)
print("backdrops ->", OUT)
