"""list-travel-cv overlay. Ref C-AV-soICuf (Francois Pearce 'My Travel CV'): title ~3.5% height at the top, 20 lines left-aligned
(1.5% height) with a flag bullet each, white with dark outline/shadow, one shot. Drawn at 1080x1920. Soft dark band behind the text (LESSONS 233);
list ends ~0.52 H so Tal (skating small at y~0.7) stays clear."""
import sys; sys.path.insert(0, 'C:/Users/taldo/Downloads/videos to edit/system/projects/_songreel'); sys.path.insert(0, 'A:/CLAUDE WORK/reels/recreate-skate/ws')
from ovl import *; import flaglib
ITEMS = [  # (flag key, text) -- source for every line in NOTES.md
 ('mauritania', 'rode the iron ore train'),
 ('zambia', 'sat on the edge of Victoria Falls'),
 ('japan', 'took my mom hitchhiking in Japan'),
 ('japan', 'slept in a glass dome facing Mt Fuji'),
 ('thailand', 'traded a video for a slow boat to Laos'),
 ('ecuador', 'lived with the Waorani in the Amazon'),
 ('albania', 'messaged a company, got a free Porsche'),
 ('georgia', 'crossed the mountains on horseback'),
 ('georgia', 'got a free car for seven days'),
 ('vietnam', 'rode the Ha Giang Loop for free'),
 ('jordan', 'slept on the Dead Sea beach'),
 ('cuba', "held on to a stranger's truck on a skateboard"),
 ('tanzania', 'was invited home by a man who killed three lions'),
 ('india', 'got a free ATV and camel ride'),
 ('mongolia', 'got a festival bed for one video'),
 ('oman', 'hitched a ride holding on to a car'),
 ('mauritania', "hitchhiked through no man's land"),
 ('india', 'had wild elephants walk up to our jeep'),
]
R = F + 'arial.ttf'; B = F + 'arialbd.ttf'
TITLE = 'My Travel CV'
tf = ImageFont.truetype(R, 66)
lf = fit(R, [t for _, t in ITEMS], 860 - 125, 33)
Y0, P = 290, 40
im = canvas()
from PIL import ImageFilter as _IF
_sc = Image.new('RGBA', im.size, (0, 0, 0, 0)); _d = ImageDraw.Draw(_sc); _d.rectangle((0, 120, im.size[0], Y0 + len(ITEMS) * P + 50), fill=(0, 0, 0, 125))
im = Image.alpha_composite(im, _sc.filter(_IF.GaussianBlur(45)))
def title(d, fill, dx, dy): d.text(((1080 - tf.getlength(TITLE)) / 2 + dx, 160 + dy), TITLE, font=tf, fill=fill)
def items(d, fill, dx, dy):
    for i, (_, t) in enumerate(ITEMS): d.text((125 + dx, Y0 + i * P + dy), t, font=lf, fill=fill)
im = Image.alpha_composite(im, shadowed(title)); im = Image.alpha_composite(im, shadowed(items))
for i, (k, _) in enumerate(ITEMS):
    fl = flaglib.flag(26, k).convert('RGBA').resize((39, 26), Image.LANCZOS)
    im.alpha_composite(fl, (68, int(Y0 + i * P + 5)))
save(im, 'overlay.png'); save(im, 'overlay1080.png', 1080); print('font', lf.size)
