# v5prep.py <mediadir> - still assets for V5 drawn from the real captures: the cross, the browser frame around the SA
# website with its address highlighted, the Instagram profile card, the CTA address pill, the SA grid tiles.
import json, os, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter

M = sys.argv[1]
O = os.path.join(M, "prep"); os.makedirs(O, exist_ok=True)
FD = "C:/Users/taldo/Downloads/videos to edit/system/assets-fonts/"


def font(name, size, var=None):
    f = ImageFont.truetype(FD + name, size)
    if var:
        f.set_variation_by_name(var)
    return f


# 1. the cross (Tal on V3: "Just put a cross ... we can do yellow")
cw, chh, bar = 200, 290, 46
im = Image.new("RGBA", (cw + 20, chh + 20), (0, 0, 0, 0))
d = ImageDraw.Draw(im)
for off, col in ((0, (40, 28, 0, 255)),):
    d.rounded_rectangle([10 + cw / 2 - bar / 2 - 5, 5, 10 + cw / 2 + bar / 2 + 5, chh + 15], 10, fill=col)
    d.rounded_rectangle([5, 10 + chh * 0.28 - bar / 2 - 5, cw + 15, 10 + chh * 0.28 + bar / 2 + 5], 10, fill=col)
d.rounded_rectangle([10 + cw / 2 - bar / 2, 10, 10 + cw / 2 + bar / 2, chh + 10], 8, fill=(250, 204, 39, 255))
d.rounded_rectangle([10, 10 + chh * 0.28 - bar / 2, cw + 10, 10 + chh * 0.28 + bar / 2], 8, fill=(250, 204, 39, 255))
im.save(os.path.join(O, "cross.png"))

# 2. browser frame around the real SA website capture, address bar text measured for the highlighter
site = Image.open(os.path.join(M, "web", "sa.png")).convert("RGB").crop((0, 0, 1080, 1180))
bw = 1080
bar_h = 120
br = Image.new("RGB", (bw, bar_h + site.height), (242, 242, 242))
d = ImageDraw.Draw(br)
d.rounded_rectangle([40, 24, bw - 40, bar_h - 24], 36, fill=(255, 255, 255), outline=(215, 215, 215), width=2)
fu = font("Montserrat.ttf", 46, "SemiBold")
url = "thesocialaccords.org"
tx = (bw - fu.getlength(url)) / 2 + 20
d.text((tx, bar_h / 2), url, font=fu, fill=(20, 20, 20), anchor="lm")
# padlock
lx = tx - 52
d.rounded_rectangle([lx, bar_h / 2 - 6, lx + 30, bar_h / 2 + 20], 4, fill=(90, 90, 90))
d.arc([lx + 5, bar_h / 2 - 24, lx + 25, bar_h / 2 + 4], 180, 360, fill=(90, 90, 90), width=5)
br.paste(site, (0, bar_h))
br.save(os.path.join(O, "browser.png"))
json.dump({"rects": {url: [{"x": tx - 4, "y": bar_h / 2 - 34, "w": fu.getlength(url) + 8, "h": 68}]}}, open(os.path.join(O, "browser.png.json"), "w"))

# 3. the Instagram profile card (real logged-out capture of instagram.com/thesocialaccords, 2026-12-13)
ig = Image.open(os.path.join(M, "web", "ig.png")).convert("RGB")
ig.crop((0, 120, 1080, 460)).save(os.path.join(O, "ig_card.png"))
# grid tiles (3 x 3 of the real profile grid; the 8th post is swapped for Tal's own Jordan shot below)
cols = [(0, 354), (357, 711), (714, 1068)]
rows = [(556, 1028), (1031, 1502), (1505, 1975)]
k = 0
for r in rows:
    for c in cols:
        ig.crop((c[0], r[0], c[1], r[1])).save(os.path.join(O, f"tile{k}.png")); k += 1

# 4. the CTA pill: the address, highlighted (Tal to Juan: "this on our website and highlight it")
fp = font("Montserrat.ttf", 54, "Bold")
tw = int(fp.getlength(url))
pill = Image.new("RGBA", (tw + 90, 104), (0, 0, 0, 0))
d = ImageDraw.Draw(pill)
d.rounded_rectangle([0, 0, pill.width - 1, pill.height - 1], 52, fill=(255, 255, 255, 255))
d.rectangle([40, 22, 50 + tw, 84], fill=(255, 222, 58, 255))
d.text((45, 52), url, font=fp, fill=(15, 15, 15, 255), anchor="lm")
pill.save(os.path.join(O, "url_pill.png"))
print("prep ok ->", O)
