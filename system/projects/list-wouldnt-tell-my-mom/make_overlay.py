"""v2 (Tal 2026-11-17: "change the video ... maybe me somewhere"): 12 lines in the top half so his face stays clear; title y 230, list y 420 pitch 44.
list-wouldnt-tell-my-mom overlay: ref DBoEAFJKcwt measured at 1080x1920: title 2 lines pitch ~60 px, centred, y~345; list left-aligned,
flag x 150, text x 200, first line y 570, pitch 47.5, white regular sans (Roboto) ~34 px with a soft dark shadow."""
import sys; sys.path.insert(0, 'C:/Users/taldo/Downloads/videos to edit/system/projects/_songreel'); sys.path.insert(0, 'A:/CLAUDE WORK/reels/recreate-skate/ws')
from ovl import *; import flaglib
ITEMS = [  # (flag key in flaglib, text, source)
 ('laos', 'zip-lined in shoes held together by screws'),
 ('ecuador', 'got stuck on a branch in the Amazon'),
 ('zambia', 'sat on the edge of Victoria Falls'),
 ('mauritania', 'rode the iron ore train across the desert'),
 ('tanzania', 'hunted with a tribe that speaks in clicks'),
 ('pakistan', "hitchhiked on a watermelon seller's bike"),
 ('pakistan', 'was invited home by a stranger after 20 minutes'),
 ('ecuador', 'ate lemon ants off a tree in the jungle'),
 ('vietnam', "went into a cave with a stranger I'd just met"),
 ('philippines', 'got stuck halfway on a zip line'),
 ('oman', 'hitchhiked on a cargo ship with camels'),
 ('indonesia', 'hitchhiked to Jakarta to keep a promise'),
]
TITLE = ['Things that happened to me traveling', "with no money I wouldn't", 'tell my mom about']
R = F + 'Roboto-Regular.ttf'
tf = fit(R, TITLE, 840, 46); lf = fit(R, [t for _, t in ITEMS], 740, 34)
im = canvas()
from PIL import ImageFilter as _IF
_sc = Image.new('RGBA', im.size, (0,0,0,0)); _d = ImageDraw.Draw(_sc); _d.rectangle((0, 150, im.size[0], 870), fill=(0,0,0,120))
im = Image.alpha_composite(im, _sc.filter(_IF.GaussianBlur(45)))  # v2 scrim: text sits on sand/sky
def title(d, fill, dx, dy):
    for i, l in enumerate(TITLE):
        d.text(((1080 - tf.getlength(l)) / 2 + dx, 205 + i * 54 + dy), l, font=tf, fill=fill)
def items(d, fill, dx, dy):
    for i, (_, t) in enumerate(ITEMS):
        d.text((200 + dx, 385 + i * 40 + dy), t, font=lf, fill=fill)
im = Image.alpha_composite(im, shadowed(title)); im = Image.alpha_composite(im, shadowed(items))
for i, (k, _) in enumerate(ITEMS):
    fl = flaglib.flag(26, k).convert('RGBA').resize((39, 26), Image.LANCZOS)
    im.alpha_composite(fl, (150, int(385 + i * 40 + 4)))
save(im, 'overlay.png'); save(im, 'overlay1080.png', 1080); print('font', tf.size, lf.size)
