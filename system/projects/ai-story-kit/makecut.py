# Turn an object shot on a plain white background into a sticker cut-out for the engine's "cuts:<name>" pop.
# Tal 2026-11-25 (Abraham's Daughters "Correction 6"): objects that pop onto the screen as cut-outs. LESSONS 265.
# Run inside a version folder:   python ../../ai-story-kit/makecut.py <image on white> <name>
#   -> photos/<name>0.png, <name>1.png, <name>2.png  (alpha, white sticker border, three boil frames: tiny turn + shift)
# The background is removed by a flood fill from the edges (white INSIDE the object is kept), so the shot must have a clean,
# near-white background all round. Check the result on a dark still before using it.
import sys, os
from collections import deque
from PIL import Image, ImageFilter

src, name = sys.argv[1], sys.argv[2]
im = Image.open(src).convert("RGBA")
w, h = im.size
px = im.load()


def bg(c):
    return c[0] > 228 and c[1] > 228 and c[2] > 228 and max(c[:3]) - min(c[:3]) < 22


mask = Image.new("L", (w, h), 255)
m = mask.load()
q = deque([(x, y) for x in range(w) for y in (0, h - 1)] + [(x, y) for y in range(h) for x in (0, w - 1)])
seen = set()
while q:
    x, y = q.popleft()
    if (x, y) in seen or not (0 <= x < w and 0 <= y < h):
        continue
    seen.add((x, y))
    if not bg(px[x, y]):
        continue
    m[x, y] = 0
    q.extend(((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)))
mask = mask.filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(0.8))          # eat the light fringe, soften the edge
box = mask.getbbox()
assert box, "nothing left after removing the background"
obj = im.crop(box)
obj.putalpha(mask.crop(box))
pad = 26
canvas = Image.new("RGBA", (obj.width + 2 * pad, obj.height + 2 * pad), (0, 0, 0, 0))
canvas.paste(obj, (pad, pad), obj)
a = canvas.getchannel("A").point(lambda v: 255 if v > 40 else 0)
border = a.filter(ImageFilter.MaxFilter(17)).filter(ImageFilter.GaussianBlur(1.2))          # the white sticker edge
sticker = Image.new("RGBA", canvas.size, (255, 255, 255, 0))
sticker.putalpha(border)
sticker.alpha_composite(canvas)
scale = 900 / max(sticker.size)
sticker = sticker.resize((int(sticker.width * scale), int(sticker.height * scale)), Image.LANCZOS)
for i, (rot, dx, dy) in enumerate([(0, 0, 0), (-1.1, 3, -2), (1.0, -2, 3)]):
    f = sticker.rotate(rot, resample=Image.BICUBIC, expand=True)
    out = Image.new("RGBA", (f.width + 8, f.height + 8), (0, 0, 0, 0))
    out.alpha_composite(f, (4 + dx if dx > 0 else 4, 4 + dy if dy > 0 else 4))
    out.save(f"photos/{name}{i}.png")
print("cut ok", name, sticker.size)
