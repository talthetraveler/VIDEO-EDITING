# STORY-CARD - the white "story card" title of @lielleblinkoff's reel DePeEKJqUY_ (measured 2026-12-20):
# black condensed high-contrast serif, two balanced centred lines, each line in its own white rounded box, the two
# boxes fused into one shape. Measured on the 540-wide file: cap text ~40 px tall lines at 43 px pitch, card 74-92 %
# of the width, top line at y 0.20-0.21, corner radius ~10. No condensed serif is installed, so Source Serif 4
# (display optical size) is squeezed to 0.80 width, which lands on the reference's line lengths.
#
#   from story_card import card   (import via importlib: the file name has a dash)  ->  (box RGBA, text RGBA)
# The box and the text are separate layers because the reference fades ONLY THE TEXT in: the box is on screen at once.
import os
from PIL import Image, ImageDraw, ImageFont
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SQ, TRACK = 0.80, 0.035

def _font(size):
    f = ImageFont.truetype(ROOT + "/assets-fonts/SourceSerif4.ttf", size)
    f.set_variation_by_axes([600, 60])
    return f

HEART = "❤"
def heart(h):
    e = Image.new("RGBA", (140, 140), (0, 0, 0, 0))
    ImageDraw.Draw(e).text((0, 0), HEART, font=ImageFont.truetype("C:/Windows/Fonts/seguiemj.ttf", 109), embedded_color=True)
    e = e.crop(e.getbbox()); return e.resize((int(e.width * h / e.height), int(h)), Image.LANCZOS)

def _line(text, size, ss=2):
    text = text.replace(HEART, "     ")                       # room for the drawn emoji, added in card()
    f = _font(size * ss)
    tr = -TRACK * size * ss                                  # the reference is set tight
    w = sum(f.getlength(c) + tr for c in text)
    im = Image.new("L", (int(w) + 12, int(size * ss * 1.5)), 0)
    d = ImageDraw.Draw(im); x = 4
    for n, c in enumerate(text):
        d.text((x, 0), c, font=f, fill=255)
        x += f.getlength(text[n:n + 2]) - (f.getlength(text[n + 1]) if n + 1 < len(text) else 0) + tr   # kerned
    return im.resize((int(im.width * SQ / ss), im.height // ss), Image.LANCZOS)

def card(lines, size=106, padx=26, maxw=960):
    L = [_line(t, size) for t in lines]
    k = min(1.0, (maxw - 2 * padx) / max(i.width for i in L))
    if k < 1:
        size = int(size * k); L = [_line(t, size) for t in lines]
    pitch, _, boxh = int(size * 0.82), 0, int(size * 1.50)
    W = max(i.width for i in L) + 2 * padx; H = pitch * (len(L) - 1) + boxh
    ss = 3; m = Image.new("L", (W * ss, H * ss), 0); d = ImageDraw.Draw(m); r = 20 * ss
    spans = []
    for n, i in enumerate(L):
        w = i.width + 2 * padx; x = (W - w) // 2; y = n * pitch; spans.append((x, y, w))
        d.rounded_rectangle([x * ss, y * ss, (x + w) * ss, (y + boxh) * ss], r, fill=255)
    box = Image.new("RGBA", (W, H), (255, 255, 255, 0)); box.putalpha(m.resize((W, H), Image.LANCZOS))
    txt = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    for n, i in enumerate(L):
        black = Image.new("RGBA", i.size, (8, 8, 8, 255)); black.putalpha(i)
        txt.alpha_composite(black, ((W - i.width) // 2, n * pitch + int(size * 0.07)))
        if HEART in lines[n]:
            e = heart(size * 0.58); txt.alpha_composite(e, ((W + i.width) // 2 - e.width - 4, n * pitch + int(size * 0.50)))
    return box, txt
