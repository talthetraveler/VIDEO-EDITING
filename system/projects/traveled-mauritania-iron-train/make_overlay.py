"""traveled-mauritania-iron-train: same look as japan-traveled-km-fuji/make_overlay.py (one small white two-line label, ~40 px semibold, centred, y~.51, soft dark band behind it)."""
import sys; sys.path.insert(0, 'C:/Users/taldo/Downloads/videos to edit/system/projects/_songreel')
from ovl import *
from PIL import ImageFilter as _IF
L = ['traveled 22 hours through the Sahara', 'only to see this']
f = ImageFont.truetype(F + 'seguisb.ttf', 40)
im = canvas()
sc = Image.new('RGBA', im.size, (0, 0, 0, 0)); ImageDraw.Draw(sc).rectangle((0, 850, 1080, 1110), fill=(0, 0, 0, 140))
im = Image.alpha_composite(im, sc.filter(_IF.GaussianBlur(40)))
def t(d, fill, dx, dy):
    for i, l in enumerate(L): d.text(((1080 - f.getlength(l)) / 2 + dx, 0.51 * 1920 - 42 + i * 48 + dy), l, font=f, fill=fill)
im = Image.alpha_composite(im, shadowed(t, blur=5, alpha=200))
save(im, 'overlay.png'); save(im, 'overlay1080.png', 1080); print(L)
