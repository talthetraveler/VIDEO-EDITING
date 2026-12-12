# make_cards.py (run in this v1 folder after words.json exists): the two quote cards (n7 Tze'ela, n8 Shady) as clips in src/, and the
# end picture photos/p_end.jpg (the hook's stage photo + "thesocialaccords.org" in SA gold).
# Quote card = Social Accords yellow, the chef's real photo in a white-bordered print (a rectangle, never a circle - LESSONS Iman V3),
# name + place, and the quote word by word ON each spoken onset (words.json), with a white highlighter sweep on the key phrase.
# 1080x1920, 30 fps CFR, H.264 yuv420p limited range, bt709, no audio. Captions are OFF over these shots ("nocap"): the card is the caption.
import json, subprocess, math, sys
ONLY = sys.argv[1:]          # e.g. "n8" or "end"; nothing = all
from PIL import Image, ImageDraw, ImageFont, ImageFilter

RAW = "C:/Users/taldo/claude-work/couscous-chefs/raw/"
W, H, FPS = 1080, 1920, 30
YEL, INK = (250, 204, 39), (17, 15, 12)
WORDS = {s["seg"]: s["words"] for s in json.load(open("words.json", encoding="utf-8"))}


def font(f, size, var=None):
    ft = ImageFont.truetype("fonts/" + f, size)
    if var:
        ft.set_variation_by_name(var)
    return ft


CARDS = [
    {"seg": "n7", "out": "src/q_tzeela.mp4", "dur": 4.6, "photo": RAW + "ynet_HJzZCjeMxXl.jpg", "box": (375, 560, 1525, 1710),
     "name": "TZE\u2019ELA RUBINSTEIN", "sub": "CHEF \u00b7 LUCCA, TUSCANY",
     "text": "Change can only happen when we make the effort to humanise the other.", "hl": (10, 12)},          # "humanise the other."
    {"seg": "n8", "out": "src/q_shady.mp4", "dur": 4.3, "photo": RAW + "cs_Chef-Shady-Gallery-12-2048x1365.jpg", "box": (300, 0, 1470, 1170),          # his face (x 815-1350), clear of the menu card on the right (x >= 1475)
     "name": "SHADY HASBUN", "sub": "CHEF \u00b7 AREZZO, TUSCANY",
     "text": "Peace is possible between people, between one person and another.", "hl": (0, 2)},          # "Peace is possible"
]


def render(c):
    words = c["text"].split()
    ons = [w["start"] for w in WORDS[c["seg"]]]
    assert len(ons) == len(words), (c["seg"], len(ons), len(words))
    ph = Image.open(c["photo"]).convert("RGB").crop(c["box"]).resize((800, 800), Image.LANCZOS)
    fq = font("SourceSerif4.ttf", 74, "Bold")
    fn = font("Anton-Regular.ttf", 96)
    fs = font("Inter.ttf", 36, "SemiBold")
    fm = font("SourceSerif4.ttf", 200, "Black")
    # word layout: left-aligned lines inside x 110..970, first line at y 1300
    lay, x, y, lh = [], 110, 1300, 92
    for w in words:
        ww = fq.getlength(w + " ")
        if x + fq.getlength(w) > 970:
            x, y = 110, y + lh
        lay.append((x, y, w))
        x += ww
    assert y + lh <= 1760, f"{c['seg']}: quote runs to {y + lh}, over the credit line"
    nfr = int(round(c["dur"] * FPS))
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-vf", "scale=out_range=tv:out_color_matrix=bt709,format=yuv420p", "-c:v", "libx264", "-crf", "15", "-preset", "medium",
                          "-color_range", "tv", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-r", str(FPS), c["out"]],
                         stdin=subprocess.PIPE)
    for k in range(nfr):
        t = k / FPS
        im = Image.new("RGB", (W, H), YEL)
        d = ImageDraw.Draw(im)
        # the print: white border, slow push on the photo inside it, -2 deg, soft shadow
        s = 1.0 + 0.035 * (t / c["dur"])
        pw = int(800 * s)
        php = ph.resize((pw, pw), Image.BILINEAR).crop(((pw - 800) // 2, (pw - 800) // 2, (pw - 800) // 2 + 800, (pw - 800) // 2 + 800))
        card = Image.new("RGB", (840, 840), (255, 255, 255))
        card.paste(php, (20, 20))
        rc = card.rotate(2.0, resample=Image.BICUBIC, expand=True, fillcolor=YEL)
        mask = Image.new("L", (840, 840), 255).rotate(2.0, resample=Image.BICUBIC, expand=True, fillcolor=0)
        sh = Image.new("L", rc.size, 0)
        sh.paste(mask, (0, 0))
        sh = sh.filter(ImageFilter.GaussianBlur(18))
        ox, oy = (W - rc.size[0]) // 2, 150
        shade = Image.new("RGB", rc.size, (150, 110, 10))
        im.paste(shade, (ox + 8, oy + 22), sh.point(lambda v: int(v * 0.55)))
        im.paste(rc, (ox, oy), mask)
        # name + place
        d.text((W // 2, 1080), c["name"], font=fn, fill=INK, anchor="mt")
        d.text((W // 2, 1196), c["sub"], font=fs, fill=INK, anchor="mt")
        # quote words on their onsets; the key phrase gets a white bar that sweeps left -> right over 0.23 s from its first word's onset
        h0, h1 = c["hl"]
        tsw = ons[h0] - 0.03
        for q, (wx, wy, w) in enumerate(lay):
            if h0 <= q <= h1 and t >= tsw:
                f_ = min(1.0, (t - tsw) / 0.23)
                x0 = lay[h0][0] if lay[q][1] == lay[h0][1] else 110
                xs = [lay[j][0] + fq.getlength(lay[j][2]) for j in range(h0, h1 + 1) if lay[j][1] == wy]
                if xs:
                    x0 = min(lay[j][0] for j in range(h0, h1 + 1) if lay[j][1] == wy)
                    x1 = max(xs)
                    d.rectangle([x0 - 10, wy + 4, x0 - 10 + (x1 - x0 + 20) * f_, wy + lh - 10], fill=(255, 255, 255))
        for q, (wx, wy, w) in enumerate(lay):
            if t >= ons[q] - 0.03 or (q == 0 and t >= 0):          # the first word is up from the first frame (never an empty card)
                txt = ("\u201c" if q == 0 else "") + w + ("\u201d" if q == len(lay) - 1 else "")
                d.text((wx - (fq.getlength("\u201c") if q == 0 else 0), wy), txt, font=fq, fill=INK)
        p.stdin.write(im.tobytes())
    p.stdin.close()
    p.wait()
    print(c["out"], nfr, "frames")


for c in CARDS:
    if not ONLY or c["seg"] in ONLY:
        render(c)
if ONLY and "end" not in ONLY:
    raise SystemExit(0)

# end picture: the hook's stage photo (a24_cc4, both chefs with the trophies) + the gold URL on a soft dark fade at the bottom
im = Image.open(RAW + "a24_cc4.jpg").convert("RGB")
sc = 1920 / im.size[1]
im = im.resize((int(im.size[0] * sc), 1920), Image.LANCZOS)
x0 = (im.size[0] - 1080) // 2
im = im.crop((x0, 0, x0 + 1080, 1920))
fade = Image.new("L", (1080, 1920), 0)
fd = ImageDraw.Draw(fade)
for yy in range(1250, 1920):
    fd.line([(0, yy), (1080, yy)], fill=int(150 * min(1, (yy - 1250) / 420)))
im = Image.composite(Image.new("RGB", (1080, 1920), (0, 0, 0)), im, fade)
d = ImageDraw.Draw(im)
fu = font("Montserrat.ttf", 96, "Black")
txt = "thesocialaccords.org"
while fu.getlength(txt) > 980:
    fu = font("Montserrat.ttf", fu.size - 4, "Black")
for dx, dy in ((0, 5), (0, 3)):
    d.text((540 + dx, 1560 + dy), txt, font=fu, fill=(0, 0, 0), anchor="mm")
d.text((540, 1560), txt, font=fu, fill=YEL, anchor="mm")
im.save("photos/p_end.jpg", quality=92)
print("photos/p_end.jpg")
