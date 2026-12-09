"""one-take-box-caption overlay. Ref DEBHmGVPmFq (Donta' Broussard): ONE static caption of 3 lines at y 0.72-0.82, each line on its own white rounded box,
black bold serif text, ~3% height, centred; a small flag after the last line. Drawn at 1080x1920."""
import sys; sys.path.insert(0, 'C:/Users/taldo/Downloads/videos to edit/system/projects/_songreel'); sys.path.insert(0, 'A:/CLAUDE WORK/reels/recreate-skate/ws')
from ovl import *; import flaglib
LINES = ['I offered the best restaurant', 'in Lahore a video. This is what', 'they brought out']
f = ImageFont.truetype(F + 'georgiab.ttf', 54)
im = canvas(); d = ImageDraw.Draw(im); Y0, P = 1390, 82
for i, l in enumerate(LINES):
    w = f.getlength(l); extra = 62 if i == len(LINES) - 1 else 0
    tw = w + extra; x0 = (1080 - tw) / 2 - 22
    d.rounded_rectangle((x0, Y0 + i * P, x0 + tw + 44, Y0 + i * P + 72), 18, fill=(255, 255, 255, 245))
    d.text(((1080 - tw) / 2, Y0 + i * P + 4), l, font=f, fill=(15, 15, 15, 255))
    if extra:
        fl = flaglib.flag(40, 'pakistan').convert('RGBA'); im.alpha_composite(fl, (int((1080 - tw) / 2 + w + 14), Y0 + i * P + 16))
save(im, 'overlay.png'); save(im, 'overlay1080.png', 1080)
