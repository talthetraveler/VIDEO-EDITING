"""mk_label.py: the Df0hhgTH1my name label (white caps name + small red arrow onto the subject), 1080x1920 RGBA."""
import os, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
D = os.path.dirname(os.path.abspath(__file__))
FD = 'A:/CLAUDE WORK/reels/shorts/fonts/'
def label(name, tx, ty, ax0, ay0, ax1, ay1, out):
    f = ImageFont.truetype(FD + 'Poppins-ExtraBold.ttf', 110)
    im = Image.new('RGBA', (1080, 1920), (0, 0, 0, 0))
    sh = Image.new('RGBA', im.size, (0, 0, 0, 0))
    ds = ImageDraw.Draw(sh)
    ds.text((tx, ty + 5), name, font=f, fill=(0, 0, 0, 200), stroke_width=12, stroke_fill=(0, 0, 0, 200))
    ds.line([(ax0, ay0 + 4), (ax1, ay1 + 4)], fill=(0, 0, 0, 200), width=20)
    im = Image.alpha_composite(im, sh.filter(ImageFilter.GaussianBlur(5)))
    d = ImageDraw.Draw(im)
    d.text((tx, ty), name, font=f, fill=(255, 255, 255, 255), stroke_width=7, stroke_fill=(0, 0, 0, 255))
    red = (235, 50, 45, 255)
    d.line([(ax0, ay0), (ax1, ay1)], fill=red, width=13)
    import math
    a = math.atan2(ay1 - ay0, ax1 - ax0)
    L = 46
    p1 = (ax1 + 6 * math.cos(a), ay1 + 6 * math.sin(a))
    p2 = (ax1 - L * math.cos(a - 0.5), ay1 - L * math.sin(a - 0.5))
    p3 = (ax1 - L * math.cos(a + 0.5), ay1 - L * math.sin(a + 0.5))
    d.polygon([p1, p2, p3], fill=red)
    im.save(out)
# Greece van frame (0003 @49.4, x 0.6): his face sits around (540, 760) in the 1080x1920 crop
label('TAL', 70, 120, 230, 270, 300, 370, os.path.join(D, 'label_tal.png'))
print('ok')
