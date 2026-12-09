"""list-bio-card overlay (ref DM5HTvXzZC0): centred bio card, label + flags, soft dark band behind. Facts: see NOTES.md."""
import sys; sys.path.insert(0, 'C:/Users/taldo/Downloads/videos to edit/system/projects/_songreel'); sys.path.insert(0, 'A:/CLAUDE WORK/reels/recreate-skate/ws')
from ovl import *; import flaglib
from PIL import ImageFilter as _IF
R = F + 'arial.ttf'; RB = F + 'arialbd.ttf'
TRAV = ['ecuador','mauritania','pakistan','india','laos','japan','jordan','egypt','oman','mongolia','taiwan','vietnam','indonesia','philippines','srilanka','georgia','cuba','jamaica','tanzania','china','greece','morocco','albania','thailand']
ROWS = [  # (kind, label, payload)
 ('t', 'Hi my name is Tal', None),
 ('t', 'Left home at: 17', None),
 ('t', 'Travels with: a backpack, a skateboard, a camera', None),
 ('t', 'Pays for beds with: videos', None),
 ('f', 'Travelled to:', [TRAV[:12], TRAV[12:]]),
 ('f', 'Hitchhiked in:', [['oman','pakistan','mauritania','indonesia','srilanka','jordan','mongolia']]),
 ('f', 'Slept for free in:', [['egypt','india','oman','mongolia','philippines']]),
 ('f', 'Stuck 24 hours with no money in:', [['japan']]),
]
FS = 36; FH = 30; FW = 45
f = ImageFont.truetype(R, FS); fb = ImageFont.truetype(RB, FS)
im = canvas()
sc = Image.new('RGBA', im.size, (0,0,0,0)); ImageDraw.Draw(sc).rectangle((0, 330, 1080, 1130), fill=(0,0,0,115))
im = Image.alpha_composite(im, sc.filter(_IF.GaussianBlur(45)))
# layout
y = 400; plan = []
for kind, label, pay in ROWS:
    if kind == 't':
        plan.append((y, kind, label, pay)); y += 62
    else:
        plan.append((y, kind, label, pay)); y += 50 + 44 * len(pay) + 14
def text_layer(d, fill, dx, dy):
    for y, kind, label, pay in plan:
        fo = fb if label.startswith('Hi my') else f
        d.text(((1080 - fo.getlength(label)) / 2 + dx, y + dy), label, font=fo, fill=fill)
im = Image.alpha_composite(im, shadowed(text_layer))
for y, kind, label, pay in plan:
    if kind != 'f': continue
    for r, row in enumerate(pay):
        w = len(row) * FW - 6; x0 = (1080 - w) // 2
        for i, k in enumerate(row):
            fl = flaglib.flag(FH, k).convert('RGBA').resize((39, 26), Image.LANCZOS)
            im.alpha_composite(fl, (x0 + i * FW, y + 50 + r * 44))
print('bottom y', y)
save(im, 'overlay.png'); save(im, 'overlay1080.png', 1080)
