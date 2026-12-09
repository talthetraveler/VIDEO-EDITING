"""Ref De93WpLtWzO measured: one small white two-line label, centred ~x .46-.5, y ~.51H, line pitch ~42 px, ~34 px semibold, soft shadow; first shot only."""
import sys; sys.path.insert(0, 'C:/Users/taldo/Downloads/videos to edit/system/projects/_songreel')
from ovl import *
N = sys.argv[1] if len(sys.argv) > 1 else '5,800'
L = [f'traveled {N}km', 'only to see this']
f = ImageFont.truetype(F + 'seguisb.ttf', 36)
def t(d, fill, dx, dy):
    for i, l in enumerate(L): d.text(((1080 - f.getlength(l)) / 2 + dx, 0.51 * 1920 - 42 + i * 44 + dy), l, font=f, fill=fill)
save(shadowed(t, blur=5, alpha=200), 'overlay.png'); print(L)
