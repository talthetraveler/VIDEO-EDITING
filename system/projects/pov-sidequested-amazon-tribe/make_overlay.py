"""Ref DIZgr0oq2-s measured by pixels: white box x .133-.878, y .684-.811 of the frame, small radius, black regular text, 3 lines centred,
line pitch ~64 px at 1080x1920 (first glyph row .706), widest line ~66% of width."""
import sys; sys.path.insert(0, 'C:/Users/taldo/Downloads/videos to edit/system/projects/_songreel')
from ovl import *
L = ['POV: you side quested a little too', "hard and now you're hunting with a", 'tribe in the Amazon jungle']
f = fit(F + 'segoeui.ttf', L, 715, 44)
im = canvas(); d = ImageDraw.Draw(im)
x0, x1, y0, y1 = int(.133 * 1080), int(.878 * 1080), int(.684 * 1920), int(.811 * 1920)
d.rounded_rectangle([x0, y0, x1, y1], radius=9, fill=(255, 255, 255, 255))
for i, l in enumerate(L):
    d.text(((1080 - f.getlength(l)) / 2, 1346 + i * 64), l, font=f, fill=(12, 12, 12, 255))
save(im, 'overlay.png'); save(im, 'overlay1080.png', 1080); print('font', f.size)
