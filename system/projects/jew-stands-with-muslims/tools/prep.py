# prep.py <mediadir> - still assets for V1: the US flag (drawn to the official proportions: 13 stripes, 50 stars in 9 rows)
import os, sys, math
from PIL import Image, ImageDraw
O = os.path.join(sys.argv[1], "prep"); os.makedirs(O, exist_ok=True)
W, H = 1235, 650                      # 1.9 : 1
im = Image.new("RGB", (W, H), (255, 255, 255)); d = ImageDraw.Draw(im)
sh = H / 13
for i in range(13):
    if i % 2 == 0:
        d.rectangle([0, i * sh, W, (i + 1) * sh], fill=(178, 34, 52))
cw, ch = W * 0.4, sh * 7
d.rectangle([0, 0, cw, ch], fill=(60, 59, 110))
def star(cx, cy, r):
    pts = []
    for k in range(10):
        a = -math.pi / 2 + k * math.pi / 5
        rr = r if k % 2 == 0 else r * 0.382
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    d.polygon(pts, fill=(255, 255, 255))
gx, gy = cw / 12, ch / 10
for row in range(9):
    for col in range(6 if row % 2 == 0 else 5):
        x = gx * (1 + 2 * col + (0 if row % 2 == 0 else 1)); y = gy * (1 + row)
        star(x, y, sh * 0.616 / 2 * 0.8 * 2)
im.save(os.path.join(O, "flag_usa.png"))
print("prep ok", O)
