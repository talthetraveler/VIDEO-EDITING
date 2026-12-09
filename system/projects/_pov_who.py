# WHO IS ON SCREEN under each pushed beat? python projects/_pov_who.py <slug> <out.jpg>
# 2026-11-26, pov-arno V1: the iCloud walk-ups are reframed exports that sometimes look at TAL while the stranger talks,
# and face-eyes.py then aimed the push at Tal's face. Before any build, look at this sheet: a push may stay only where
# the frames show the person whose words are heard. 6 frames per pushed beat, labelled clip + source second.
import cv2, json, os, sys
from PIL import Image, ImageDraw, ImageFont
slug, out = sys.argv[1], sys.argv[2]
HERE = os.path.dirname(os.path.abspath(__file__))
cfg = json.load(open(os.path.join(HERE, slug, "edit.json"), encoding="utf-8"))
SRC = json.load(open(os.path.join(HERE, "_frameio", "cache", "local-sources.json"), encoding="utf-8"))
font = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", 15)
rows = []
for n, b in enumerate(cfg["beats"], 1):
    if not (b[6] or {}).get("z"):
        continue
    s = SRC[b[0]]; path = s["path"] if isinstance(s, dict) else s
    cap = cv2.VideoCapture(path); fps = cap.get(cv2.CAP_PROP_FPS); tiles = []
    for k in range(6):
        t = b[1] + (b[2] - b[1]) * (k + 0.5) / 6
        cap.set(cv2.CAP_PROP_POS_FRAMES, int(t * fps)); ok, f = cap.read()
        im = Image.fromarray(cv2.cvtColor(f, cv2.COLOR_BGR2RGB)).resize((120, 213)) if ok else Image.new("RGB", (120, 213))
        d = ImageDraw.Draw(im); d.rectangle([0, 0, 120, 17], fill=(0, 0, 0))
        d.text((2, 1), f"b{n} {os.path.basename(path)[4:8]} {t:.1f}", fill=(255, 255, 0), font=font)
        tiles.append(im)
    rows.append(tiles)
S = Image.new("RGB", (720, 213 * max(1, len(rows))))
for r, tiles in enumerate(rows):
    for c, im in enumerate(tiles):
        S.paste(im, (c * 120, r * 213))
S.save(out)
print(len(rows), "pushed beats ->", out)
