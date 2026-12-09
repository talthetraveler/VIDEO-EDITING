"""gta-life-montage overlays. Ref DfpIBwNyDFk: iMessage-style dark grey bubbles with timestamps at y 0.1-0.5, large;
ref DfxYcsZIcKi: fixed small centred line 'My life is GTA 6 bro..' white with outline at y~0.5 on every shot after the opener."""
import sys; sys.path.insert(0, 'C:/Users/taldo/Downloads/videos to edit/system/projects/_songreel')
from ovl import *
R = F + 'arial.ttf'; B = F + 'arialbd.ttf'
def bubble(im, text, x, y, right=False, maxw=640, fill=(58, 58, 60, 235)):
    f = ImageFont.truetype(R, 50); words = text.split(); lines = []; cur = ''
    for w in words:
        t = (cur + ' ' + w).strip()
        if f.getlength(t) > maxw - 70 and cur: lines.append(cur); cur = w
        else: cur = t
    lines.append(cur)
    w = int(max(f.getlength(l) for l in lines)) + 70; h = len(lines) * 62 + 40
    x0 = 1080 - x - w if right else x
    d = ImageDraw.Draw(im); d.rounded_rectangle((x0, y, x0 + w, y + h), 44, fill=fill)
    for i, l in enumerate(lines): d.text((x0 + 35, y + 20 + i * 62), l, font=f, fill=(255, 255, 255, 255))
    return y + h
def stamp(im, text, y):
    f = ImageFont.truetype(R, 30); d = ImageDraw.Draw(im); d.text(((1080 - f.getlength(text)) / 2, y), text, font=f, fill=(235, 235, 235, 220))
def msgs(n):
    im = canvas(); stamp(im, 'Today 9:41 PM', 150)
    y = bubble(im, 'bro are you ready to play GTA 6?', 60, 215)
    if n > 1: bubble(im, 'brother... my life is GTA', 60, y + 28, right=True)
    return im
save(msgs(1), 'overlay_a.png'); save(msgs(1), 'overlay_a1080.png', 1080)
save(msgs(2), 'overlay_b.png'); save(msgs(2), 'overlay_b1080.png', 1080)
# small fixed line, y 0.5, white + dark outline
im = canvas(); f = ImageFont.truetype(B, 44); t = 'My life is GTA 6 bro..'
def line(d, fill, dx, dy):
    d.text(((1080 - f.getlength(t)) / 2 + dx, 940 + dy), t, font=f, fill=fill, stroke_width=4 if fill[0] == 0 else 0, stroke_fill=(0, 0, 0, 255))
d = ImageDraw.Draw(im); d.text(((1080 - f.getlength(t)) / 2, 940), t, font=f, fill=(255, 255, 255, 255), stroke_width=5, stroke_fill=(0, 0, 0, 255))
save(im, 'overlay_c.png'); save(im, 'overlay_c1080.png', 1080)
# the brief asks for overlay1080.png: ship the shot-line one under that name too
save(im, 'overlay1080.png', 1080)
