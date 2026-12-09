"""mk_tracker.py: the Dak91grsAJf-style tracker row for vo-every-country-under-100, drawn in PIL as 1080x1920 RGBA overlays.
Three tiles (BED / FOOD / RIDE; the active one lit yellow) and a money tile. Every number is his own: $100 (00001.MTS, 00083.MTS),
'almost $600' (00527.MTS: "I've now almost had $600")."""
import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
D = os.path.dirname(os.path.abspath(__file__))
FD = 'A:/CLAUDE WORK/reels/shorts/fonts/'
YEL, WHT, INK = (255, 214, 10, 255), (255, 255, 255, 255), (20, 20, 24, 255)
T, G, Y0 = 150, 22, 150          # tile size, gap, top
LBL = ImageFont.truetype(FD + 'Poppins-ExtraBold.ttf', 30)


def bed(d, x, y, c):
    d.rectangle([x + 22, y + 40, x + 34, y + 112], fill=c)                 # headboard
    d.rounded_rectangle([x + 34, y + 74, x + 128, y + 100], 6, fill=c)    # mattress
    d.rounded_rectangle([x + 40, y + 58, x + 72, y + 74], 6, fill=c)      # pillow
    d.rectangle([x + 120, y + 100, x + 128, y + 112], fill=c)             # foot leg


def food(d, x, y, c):
    for i in range(3):                                                    # fork tines
        d.rectangle([x + 42 + i * 11, y + 30, x + 47 + i * 11, y + 62], fill=c)
    d.rounded_rectangle([x + 42, y + 58, x + 74, y + 72], 6, fill=c)
    d.rectangle([x + 53, y + 70, x + 63, y + 120], fill=c)
    d.pieslice([x + 88, y + 26, x + 120, y + 110], 90, 270, fill=c)       # knife blade
    d.rectangle([x + 102, y + 26, x + 112, y + 120], fill=c)


def ride(d, x, y, c):
    d.rounded_rectangle([x + 18, y + 62, x + 132, y + 80], 9, fill=c)     # deck
    d.ellipse([x + 32, y + 84, x + 56, y + 108], fill=c)                  # wheels
    d.ellipse([x + 94, y + 84, x + 118, y + 108], fill=c)


ICONS = [('BED', bed), ('FOOD', food), ('RIDE', ride)]


def make(name, lit, money, money_col=WHT, kicker='LEFT'):
    im = Image.new('RGBA', (1080, 1920), (0, 0, 0, 0))
    MW = 300
    total = 3 * T + 3 * G + MW
    x0 = (1080 - total) // 2
    sh = Image.new('RGBA', im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([x0 - 24, Y0 - 24, x0 + total + 24, Y0 + T + 70], 40, fill=(0, 0, 0, 120))
    im = Image.alpha_composite(im, sh.filter(ImageFilter.GaussianBlur(10)))
    d = ImageDraw.Draw(im)
    for i, (lab, fn) in enumerate(ICONS):
        x = x0 + i * (T + G)
        on = i in lit
        d.rounded_rectangle([x, Y0, x + T, Y0 + T], 28, fill=YEL if on else (255, 255, 255, 46), outline=None)
        fn(d, x, Y0 + 4, INK if on else (255, 255, 255, 150))
        w = LBL.getlength(lab)
        d.text((x + (T - w) / 2, Y0 + T + 8), lab, font=LBL, fill=YEL if on else (255, 255, 255, 170), stroke_width=3, stroke_fill=(0, 0, 0, 200))
    xm = x0 + 3 * (T + G)
    d.rounded_rectangle([xm, Y0, xm + MW, Y0 + T], 28, fill=(15, 15, 18, 215), outline=money_col, width=4)
    size = 92
    while True:
        f = ImageFont.truetype(FD + 'Poppins-ExtraBold.ttf', size)
        if f.getlength(money) <= MW - 30:
            break
        size -= 4
    w = f.getlength(money)
    d.text((xm + (MW - w) / 2, Y0 + (T - size * 1.18) / 2), money, font=f, fill=money_col)
    w = LBL.getlength(kicker)
    d.text((xm + (MW - w) / 2, Y0 + T + 8), kicker, font=LBL, fill=money_col, stroke_width=3, stroke_fill=(0, 0, 0, 200))
    im.save(os.path.join(D, name + '.png'))


make('tr_dim', [], '$100')
make('tr_bed', [0], '$100')
make('tr_food', [1], '$100')
make('tr_ride', [2], '$100')
make('tr_all', [0, 1, 2], '$100')
make('tr_600', [0, 1, 2], '$600', YEL, 'ALMOST')
print('ok')
