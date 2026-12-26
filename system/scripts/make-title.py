# Render Tal's title pill as a transparent PNG.
#
# ffmpeg's drawtext can only draw a hard-edged rectangle; Tal's own reels use a
# ROUNDED white pill with a soft shadow. PIL gives us that, plus proper
# multi-line centring.
#
# EMOJI: Arial Bold has no emoji glyphs, so a flag renders as empty boxes. Each
# line is split into text runs and emoji runs, and each run is drawn with its
# own font (Segoe UI Emoji, in colour).
#
#   python scripts/make-title.py "LINE ONE\nLINE TWO 🇮🇱" out.png [size]
import sys, json, re
from PIL import Image, ImageDraw, ImageFont, ImageFilter

text = sys.argv[1]
out = sys.argv[2]
SIZE = int(sys.argv[3]) if len(sys.argv) > 3 else 52
FONT = "C:/Windows/Fonts/arialbd.ttf"
# argv[4] "montserrat": the face of his posted "HE IS FROM JAMAICA AND GHANA" card (2026-11-20, 1M views),
# rounder than Arial Bold. Montserrat is a variable font; the weight is set per load below.
FACE = sys.argv[4] if len(sys.argv) > 4 else "arial"
# argv[4] "montserrat-italic" (2026-11-26, his pastor reel Df8FR3ro9e5 "POV: Meeting a Christian ✝️ / in Israel 🇮🇱"):
# the same rounded bold, SENTENCE case, leaning. Montserrat here has no italic axis, so the text is sheared
# (ITALIC_K) - side by side with his frame that reads the same at title size.
# argv[5] "plain" (2026-11-26, his 123K reel DewAic1INGP "POV: Meeting A Black Jew / In Israel 🇮🇱"): NO box -
# white Title Case with a soft dark shadow, mid-frame. A line written as *...* is drawn in his gold (GOLD_T).
# Default "box" = the white rounded card. Spec: skills/tal-video-editor/formats/pov-walk-up.md section 0.
MODE = sys.argv[5] if len(sys.argv) > 5 else "box"
ITALIC_K = 0.21
GOLD_T = (223, 193, 44, 255)        # sampled off DewAic1INGP "In Israel" (median of 1072 px)
if FACE in ("montserrat", "montserrat-italic"):
    FONT = "C:/Users/taldo/Downloads/videos to edit/system/assets-fonts/Montserrat.ttf"

def tfont(size):
    f = ImageFont.truetype(FONT, size)
    if FACE in ("montserrat", "montserrat-italic"):
        f.set_variation_by_name("Bold")
    return f
EMOJI = "C:/Windows/Fonts/seguiemj.ttf"
PAD_X, PAD_Y, RADIUS, GAP = 38, 26, 30, 12
MAXW = 1000                      # must fit inside a 1080 frame

EMOJI_RE = re.compile(
    "([\U0001F000-\U0001FAFF\U00002600-\U000027BF\U0001F1E6-\U0001F1FF\U0000FE0F\U00002190-\U000021FF]+)")


# --- FLAGS ---------------------------------------------------------------
# PIL has no HarfBuzz (raqm=False), so a flag emoji - which is a PAIR of
# regional-indicator codepoints - cannot be shaped and renders as the letters
# "JM" / "IL". Drawing the few flags Tal actually uses is exact and reliable.
FLAG_CODE = {"🇯🇲": "JM", "🇮🇱": "IL",
             "🇵🇸": "PS", "🇺🇸": "US",
             "🇲🇦": "MA", "🇦🇪": "AE",
             # plain stripe flags (street-oct10, 2026-10-10) - see STRIPES below
             "🇺🇦": "UA", "🇮🇩": "ID", "🇧🇪": "BE", "🇫🇷": "FR", "🇷🇴": "RO", "🇳🇬": "NG",
             "🇵🇱": "PL", "🇮🇷": "IR", "🇪🇹": "ET", "🇻🇪": "VE",
             # icloud-pov 2026-11-20: drawn below (LB cedar, IN wheel)
             "🇱🇧": "LB", "🇮🇳": "IN", "🇩🇪": "DE", "🇬🇭": "GH", "🇷🇺": "RU", "🇾🇪": "YE", "🇵🇰": "PK", "🇺🇿": "UZ"}
# (direction, colours). IR / ET / VE are drawn WITHOUT their centre emblem or
# stars: at title size it is a few pixels, and a wrong emblem is worse than none.
STRIPES = {"YE": ("h", [(206, 17, 38), (255, 255, 255), (0, 0, 0)]), "RU": ("h", [(255, 255, 255), (0, 57, 166), (213, 43, 30)]), "DE": ("h", [(0, 0, 0), (221, 0, 0), (255, 206, 0)]), "UA": ("h", [(0, 87, 183), (255, 215, 0)]), "ID": ("h", [(206, 17, 38), (255, 255, 255)]),
           "PL": ("h", [(255, 255, 255), (220, 20, 60)]), "IR": ("h", [(35, 159, 64), (255, 255, 255), (218, 0, 0)]),
           "ET": ("h", [(7, 137, 48), (252, 221, 9), (218, 18, 26)]), "VE": ("h", [(255, 204, 0), (0, 36, 125), (207, 20, 43)]),
           "BE": ("v", [(0, 0, 0), (253, 218, 36), (239, 51, 64)]), "FR": ("v", [(0, 85, 164), (255, 255, 255), (239, 65, 53)]),
           "RO": ("v", [(0, 43, 127), (252, 209, 22), (206, 17, 38)]), "NG": ("v", [(0, 135, 81), (255, 255, 255), (0, 135, 81)])}

def draw_flag(code, h):
    """Return an RGBA flag image of height h."""
    w = int(h * 1.5)
    im = Image.new("RGBA", (w, h), (255, 255, 255, 255))
    d2 = ImageDraw.Draw(im)
    if code in STRIPES:
        way, cols = STRIPES[code]
        for k, c in enumerate(cols):
            a, b2 = k / len(cols), (k + 1) / len(cols)
            d2.rectangle([0, h * a, w, h * b2] if way == "h" else [w * a, 0, w * b2, h], fill=c + (255,))
        d2.rectangle([0, 0, w - 1, h - 1], outline=(0, 0, 0, 60))
    elif code == "JM":
        d2.rectangle([0, 0, w, h], fill=(0, 0, 0, 255))
        d2.polygon([(0, 0), (w, 0), (w / 2, h / 2)], fill=(0, 155, 58, 255))
        d2.polygon([(0, h), (w, h), (w / 2, h / 2)], fill=(0, 155, 58, 255))
        d2.line([(0, 0), (w, h)], fill=(254, 209, 0, 255), width=max(2, h // 7))
        d2.line([(0, h), (w, 0)], fill=(254, 209, 0, 255), width=max(2, h // 7))
    elif code == "IL":
        b = (0, 56, 184, 255)
        d2.rectangle([0, h * 0.12, w, h * 0.24], fill=b)
        d2.rectangle([0, h * 0.76, w, h * 0.88], fill=b)
        cx, cy, r = w / 2, h / 2, h * 0.21
        lw = max(2, int(h * 0.055))
        import math
        def tri(rot):
            pts = [(cx + r * math.sin(math.radians(rot + a)), cy - r * math.cos(math.radians(rot + a))) for a in (0, 120, 240)]
            d2.line(pts + [pts[0]], fill=b, width=lw, joint="curve")
        tri(0); tri(180)
    elif code == "PK":                     # white band at the pole, green field, white crescent and star
        import math
        g = (1, 65, 28, 255); d2.rectangle([0, 0, w, h], fill=g); d2.rectangle([0, 0, w * 0.25, h], fill=(255, 255, 255, 255))
        cx, cy, r = w * 0.60, h * 0.52, h * 0.29; d2.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 255, 255, 255))
        x2, y2, r2 = cx + h * 0.08, cy - h * 0.08, h * 0.27; d2.ellipse([x2 - r2, y2 - r2, x2 + r2, y2 + r2], fill=g)
        sx, sy, R = cx + h * 0.13, cy - h * 0.13, h * 0.11
        d2.polygon([(sx + (R if i % 2 == 0 else R * 0.4) * math.sin(math.radians(i * 36 + 40)), sy - (R if i % 2 == 0 else R * 0.4) * math.cos(math.radians(i * 36 + 40))) for i in range(10)], fill=(255, 255, 255, 255))
        d2.rectangle([0, 0, w - 1, h - 1], outline=(0, 0, 0, 60))
    elif code == "UZ":                     # blue / white / green with thin red lines, small crescent
        for a, b2, c in ((0, .32, (0, 153, 181)), (.32, .35, (206, 17, 38)), (.35, .65, (255, 255, 255)), (.65, .68, (206, 17, 38)), (.68, 1, (30, 181, 58))): d2.rectangle([0, h * a, w, h * b2], fill=c + (255,))
        cx, cy, r = w * 0.15, h * 0.16, h * 0.11; d2.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 255, 255, 255)); d2.ellipse([cx - r * .55, cy - r * .9, cx + r * 1.25, cy + r * .9], fill=(0, 153, 181, 255))
        d2.rectangle([0, 0, w - 1, h - 1], outline=(0, 0, 0, 60))
    elif code == "LB":                     # red / white (double height) / red, green cedar in the middle
        red, green = (237, 28, 36, 255), (0, 166, 81, 255)
        d2.rectangle([0, 0, w, h * 0.25], fill=red)
        d2.rectangle([0, h * 0.75, w, h], fill=red)
        cx = w / 2
        for k, (top, half) in enumerate([(0.30, 0.10), (0.40, 0.16), (0.50, 0.22)]):
            d2.polygon([(cx, h * top), (cx - w * half, h * (top + 0.16)), (cx + w * half, h * (top + 0.16))], fill=green)
        d2.rectangle([cx - w * 0.02, h * 0.62, cx + w * 0.02, h * 0.72], fill=green)
        d2.rectangle([0, 0, w - 1, h - 1], outline=(0, 0, 0, 60))
    elif code == "GH":                     # red / gold / green, black star
        import math
        for k, c in enumerate([(206, 17, 38), (252, 209, 22), (0, 107, 63)]):
            d2.rectangle([0, h * k / 3, w, h * (k + 1) / 3], fill=c + (255,))
        cx, cy, R = w / 2, h / 2, h / 6
        pts = [(cx + (R if i % 2 == 0 else R * 0.4) * math.sin(math.radians(i * 36)),
                cy - (R if i % 2 == 0 else R * 0.4) * math.cos(math.radians(i * 36))) for i in range(10)]
        d2.polygon(pts, fill=(0, 0, 0, 255))
        d2.rectangle([0, 0, w - 1, h - 1], outline=(0, 0, 0, 60))
    elif code == "IN":                     # saffron / white / green, navy wheel
        for k, c in enumerate([(255, 153, 51), (255, 255, 255), (19, 136, 8)]):
            d2.rectangle([0, h * k / 3, w, h * (k + 1) / 3], fill=c + (255,))
        r = h / 7
        d2.ellipse([w / 2 - r, h / 2 - r, w / 2 + r, h / 2 + r], outline=(0, 0, 128, 255), width=max(1, h // 20))
        d2.rectangle([0, 0, w - 1, h - 1], outline=(0, 0, 0, 60))
    else:
        d2.rectangle([0, 0, w, h], fill=(200, 200, 200, 255))
    return im

def runs(line):
    return [(p, bool(EMOJI_RE.fullmatch(p))) for p in EMOJI_RE.split(line) if p]

lines = text.split("\n")
GOLDLINE = [len(l.strip()) > 2 and l.strip().startswith("*") and l.strip().endswith("*") for l in lines]
lines = [l.strip()[1:-1] if g else l for l, g in zip(lines, GOLDLINE)]
probe = ImageDraw.Draw(Image.new("RGBA", (10, 10)))

def emoji_ink(part, fe):
    """A colour emoji cropped to its visible pixels: its font box is wider than the glyph, which left a big gap
    after every emoji ("MUSLIM <crescent>    AND HER", 2026-11-20)."""
    part = part.replace("\ufe0f", "")            # invisible, but it takes room and pushed a second emoji off the canvas
    tmp = Image.new("RGBA", (fe.size * (2 * len(part) + 1), fe.size * 2), (0, 0, 0, 0))
    ImageDraw.Draw(tmp).text((fe.size // 2, fe.size // 4), part, font=fe, embedded_color=True)
    bb = tmp.getbbox()
    return tmp.crop(bb) if bb else tmp

def flag_w(size):
    return int(int(size * 0.78) * 1.5) + 12     # the drawn flag + a little air (was size*1.5+10: a gap after it)

def measure(size):
    f = tfont(size)
    try:
        fe = ImageFont.truetype(EMOJI, size)
    except Exception:
        fe = f
    widths, heights = [], []
    for ln in lines:
        w = 0
        for part, is_e in runs(ln):
            if is_e and part in FLAG_CODE:
                w += flag_w(size)
            elif is_e:
                w += emoji_ink(part, fe).width + 12
            else:
                b = probe.textbbox((0, 0), part, font=(fe if is_e else f), embedded_color=is_e)
                w += b[2] - b[0]
        widths.append(w)
        hb = probe.textbbox((0, 0), EMOJI_RE.sub("", ln).strip() or "X", font=f)
        heights.append(hb[3] - hb[1])
    return f, fe, widths, heights

# shrink until the pill fits the frame
size = SIZE
while size > 30:
    f, fe, widths, heights = measure(size)
    if max(widths) + PAD_X * 2 <= MAXW:
        break
    size -= 2

box_w = max(widths) + PAD_X * 2
box_h = sum(heights) + GAP * (len(lines) - 1) + PAD_Y * 2

# A white pill on a BRIGHT frame disappears. On "what makes you happy" the
# card sits over a sun-lit stone street and Tal could not see it at all.
# It now carries a real drop shadow (blurred, offset) plus a thin dark edge,
# so the card separates from anything behind it — bright stone, white shirts,
# blown-out sky. The card itself stays white with black text; only its
# SEPARATION from the background changed.
MARGIN = 40
if FACE == "montserrat-italic":
    box_w += int(ITALIC_K * max(heights)) + 6      # the lean widens each line by about k x its height
img = Image.new("RGBA", (box_w + MARGIN * 2, box_h + MARGIN * 2), (0, 0, 0, 0))

if MODE != "plain":
    shadow = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ds = ImageDraw.Draw(shadow)
    ds.rounded_rectangle([MARGIN - 2, MARGIN + 4, box_w + MARGIN + 2, box_h + MARGIN + 10],
                         RADIUS, fill=(0, 0, 0, 150))
    shadow = shadow.filter(ImageFilter.GaussianBlur(9))
    img.alpha_composite(shadow)

    d = ImageDraw.Draw(img)
    # thin dark edge so the pill still reads against pure white behind it
    d.rounded_rectangle([MARGIN - 2, MARGIN - 2, box_w + MARGIN + 2, box_h + MARGIN + 2],
                        RADIUS + 2, fill=(0, 0, 0, 110))
    d.rounded_rectangle([MARGIN, MARGIN, box_w + MARGIN, box_h + MARGIN], RADIUS,
                        fill=(255, 255, 255, 252))

# Text goes on its own layer so it can lean (italic) and, unboxed, carry a soft shadow; emoji stay upright on img.
tl = Image.new("RGBA", img.size, (0, 0, 0, 0))
dt = ImageDraw.Draw(tl)
y = MARGIN + PAD_Y
for ln, w, h, gold in zip(lines, widths, heights, GOLDLINE):
    x = MARGIN + (box_w - w) / 2
    if FACE == "montserrat-italic":
        x -= ITALIC_K * h / 2
    base = probe.textbbox((0, 0), EMOJI_RE.sub("", ln).strip() or "X", font=f)
    ink = (17, 17, 17, 255) if MODE != "plain" else (GOLD_T if gold else (255, 255, 255, 255))
    for part, is_e in runs(ln):
        fnt = fe if is_e else f
        if is_e and part in FLAG_CODE:
            fh = int(size * 0.78)
            fl = draw_flag(FLAG_CODE[part], fh)
            img.alpha_composite(fl, (int(x) + 6, int(y + (h - fh) / 2)))
            x += flag_w(size)
            continue
        if is_e:
            em = emoji_ink(part, fnt)
            img.alpha_composite(em, (int(x) + 6, int(y + (h - em.height) / 2)))
            x += em.width + 12
            continue
        else:
            if FACE == "montserrat-italic":       # lean this run about the line's middle
                run = Image.new("RGBA", img.size, (0, 0, 0, 0))
                ImageDraw.Draw(run).text((x, y - base[1]), part, font=fnt, fill=ink)
                cy = y + h / 2
                run = run.transform(run.size, Image.AFFINE, (1, ITALIC_K, -ITALIC_K * cy, 0, 1, 0), Image.BICUBIC)
                tl.alpha_composite(run)
            else:
                dt.text((x, y - base[1]), part, font=fnt, fill=ink)
        pb = probe.textbbox((0, 0), part, font=fnt, embedded_color=is_e)
        x += pb[2] - pb[0]
    y += h + GAP

if MODE == "plain":
    # his unboxed title: no outline, a soft dark shadow just under the letters
    a = tl.getchannel("A")
    sh = Image.new("RGBA", img.size, (0, 0, 0, 0))
    sh.putalpha(a.point(lambda v: int(v * 0.75)))
    soft = Image.new("RGBA", img.size, (0, 0, 0, 0))
    soft.alpha_composite(sh, (0, max(2, size // 18)))
    soft = soft.filter(ImageFilter.GaussianBlur(max(3, size * 0.08)))
    img = Image.alpha_composite(soft, img)
img.alpha_composite(tl)
if MODE == "plain":
    img = img.crop(img.getbbox() or (0, 0, img.width, img.height))

img.save(out)
print(json.dumps({"w": img.width, "h": img.height, "size": size}))
