"""list-wouldnt-tell-my-mom overlay: ref DBoEAFJKcwt measured at 1080x1920: title 2 lines pitch ~60 px, centred, y~345; list left-aligned,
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
 ('india', "slept at a stranger's house in Ooty"),
 ('cuba', "held on to a stranger's truck"),
 ('philippines', 'got stuck halfway on a zip line'),
 ('oman', 'hitchhiked on a cargo ship with camels'),
 ('mongolia', 'our car died and a stranger fixed it'),
 ('indonesia', 'hitchhiked to Jakarta to keep a promise'),
 ('japan', 'was stuck for 24 hours with no money'),
]
TITLE = ['Things that happened to me traveling', "with no money I wouldn't", 'tell my mom about']
R = F + 'Roboto-Regular.ttf'
tf = fit(R, TITLE, 840, 46); lf = fit(R, [t for _, t in ITEMS], 740, 34)
im = canvas()
def title(d, fill, dx, dy):
    for i, l in enumerate(TITLE):
        d.text(((1080 - tf.getlength(l)) / 2 + dx, 318 + i * 60 + dy), l, font=tf, fill=fill)
def items(d, fill, dx, dy):
    for i, (_, t) in enumerate(ITEMS):
        d.text((200 + dx, 570 + i * 47.5 + dy), t, font=lf, fill=fill)
im = Image.alpha_composite(im, shadowed(title)); im = Image.alpha_composite(im, shadowed(items))
for i, (k, _) in enumerate(ITEMS):
    fl = flaglib.flag(26, k).convert('RGBA').resize((39, 26), Image.LANCZOS)
    im.alpha_composite(fl, (150, int(570 + i * 47.5 + 6)))
save(im, 'overlay.png'); save(im, 'overlay1080.png', 1080); print('font', tf.size, lf.size)
