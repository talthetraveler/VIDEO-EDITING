"""viral-template-ok-mom overlays. Grammar of ref DfpIBwNyDFk (G5): a text-message exchange laid over the first 4.3 s shot,
then the montage answers it with no text. Here the chat is iMessage-like: a "Mom" header, her grey bubble on the left,
his blue reply on the right (no logo, no app UI beyond bubbles). Drawn at 1080x1920, saved at 540 (preview) and 1080 (final)."""
import sys; sys.path.insert(0, 'C:/Users/taldo/Downloads/videos to edit/system/projects/_songreel')
from ovl import *
R = F + 'arial.ttf'; B = F + 'arialbd.ttf'
GREY, BLUE = (58, 58, 60, 238), (10, 132, 255, 245)


def bubble(im, text, y, right=False, maxw=700, fill=GREY):
    f = ImageFont.truetype(R, 54); words = text.split(); lines = []; cur = ''
    for w in words:
        t = (cur + ' ' + w).strip()
        if f.getlength(t) > maxw - 76 and cur: lines.append(cur); cur = w
        else: cur = t
    lines.append(cur)
    w = int(max(f.getlength(l) for l in lines)) + 76; h = len(lines) * 66 + 42
    x0 = 1080 - 60 - w if right else 60
    sh = canvas(); ImageDraw.Draw(sh).rounded_rectangle((x0 + 2, y + 5, x0 + w + 2, y + h + 5), 46, fill=(0, 0, 0, 110))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(6)))
    d = ImageDraw.Draw(im); d.rounded_rectangle((x0, y, x0 + w, y + h), 46, fill=fill)
    for i, l in enumerate(lines): d.text((x0 + 38, y + 20 + i * 66), l, font=f, fill=(255, 255, 255, 255))
    return y + h


def header(im):
    # contact name + time, white with a soft shadow so it reads on a bright sky
    fb = ImageFont.truetype(B, 44); fr = ImageFont.truetype(R, 30)
    lay = shadowed(lambda d, fill, dx, dy: (d.text(((1080 - fb.getlength('Mom')) / 2 + dx, 150 + dy), 'Mom', font=fb, fill=fill),
                                            d.text(((1080 - fr.getlength('Today 9:41 PM')) / 2 + dx, 208 + dy), 'Today 9:41 PM', font=fr, fill=fill)))
    im.alpha_composite(lay)


def msgs(n):
    im = canvas(); header(im)
    y = bubble(im, "please don't talk to strangers on your trip", 270)
    if n > 1: bubble(im, 'ok mom', y + 30, right=True, fill=BLUE)
    return im


save(msgs(1), 'overlay_a.png'); save(msgs(1), 'overlay_a1080.png', 1080)
save(msgs(2), 'overlay_b.png'); save(msgs(2), 'overlay_b1080.png', 1080)
save(msgs(2), 'overlay1080.png', 1080)   # the brief's name for the final-size overlay
