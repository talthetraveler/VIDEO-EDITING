# RENDER A CAPTION AS A PNG — bold WHITE uppercase, heavy black stroke.
#
# 2026-09-24: WHITE IS THE DEFAULT. Tal's own written standard says "bold,
# uppercase, white sans-serif text with a dark outline or shadow", and his own
# cut of the coffee-shop footage is plain white throughout. The gold key word
# (from the 2026-09-23 reference screenshots) is now a HOOK-LINE device only:
# it is applied when the caller passes an explicit "key_index", or
# "emphasis": true to let this file pick the word. Never automatically.
#
# Tal, 2026-09-23, pointing at three reference reels: *"use the format of
# captions from the middle picture ... you see how it's big and nice."*
# Those are the Hormozi/Steve-O style: heavy uppercase, WHITE body, ONE word
# per line lifted in yellow, and a black stroke thick enough to hold on any
# background.
#
# WHY A PNG AND NOT drawtext. ffmpeg's drawtext takes a single fontcolor for
# the whole string, so a gold word inside a white line is impossible without
# computing each word's x by hand and stacking filters. PIL can measure and
# draw the line in one pass, and an overlay of a pre-rendered RGBA PNG is
# cheaper in the filter graph than N drawtext calls.
#
# stdin:  [{"text": "I THINK IT'S A LOT", "key": "LOT"}, ...]
# argv:   <outdir> <maxw> <basesize>
# stdout: [{"file": "...png", "w": 812, "h": 240}, ...]
import sys, json, os, re
from PIL import Image, ImageDraw, ImageFont

OUT   = sys.argv[1]
MAXW  = int(sys.argv[2]) if len(sys.argv) > 2 else 980
BASE  = int(sys.argv[3]) if len(sys.argv) > 3 else 96

FONT_PATH = "C:/Windows/Fonts/ariblk.ttf"      # Arial Black — the heaviest stock face
# STYLE "gothic" - Tal, 2026-10-05, shown six looks on one still: "caption 5".
# Century Gothic Bold (rounded geometric), still WHITE uppercase with a dark
# outline, and broken about TWO WORDS A LINE ("I ACTUALLY / BEAT CANCER").
# Opt-in per project: edit.json "captionStyle": "gothic".
GOTHIC_PATH = "C:/Windows/Fonts/GOTHICB.TTF"
WHITE  = (255, 255, 255, 255)
GOLD   = (245, 197, 66, 255)
STROKE = (0, 0, 0, 255)
SHADOW = (0, 0, 0, 150)

# Words never worth lifting — an emphasised "THE" looks like a mistake.
STOP = set(("A AN THE AND OR BUT TO OF IN ON AT FOR FROM WITH IS ARE WAS WERE BE "
            "I YOU HE SHE IT WE THEY ME HIM HER THEM US MY YOUR HIS ITS OUR THEIR "
            "THIS THAT SO DO DOES DID HAVE HAS HAD WILL WOULD CAN COULD NOT JUST "
            "IF AS BY UP OUT NO YES OK OKAY").split())

_cache = {}
_FACE = [FONT_PATH]          # the face in force for the caption being drawn
TAL_PATH = "C:/Windows/Fonts/arialbd.ttf"
STREET_PATH = "C:/Users/taldo/Downloads/videos to edit/system/assets-fonts/Montserrat.ttf"   # variable font
YELLOW = (255, 232, 40, 255)      # his finished street clips: bright yellow, not the Jamaica gold
_KEYCOL = [GOLD]
def font(sz):
    k = (_FACE[0], sz)
    if k not in _cache:
        f = ImageFont.truetype(_FACE[0], sz)
        if _FACE[0] == STREET_PATH:
            f.set_variation_by_name("ExtraBold")
        _cache[k] = f
    return _cache[k]

def two_per_line(words, f, maxw):
    """Style "gothic": break a short caption two words a line.
    2 words -> one line; 3 -> 2+1, or 1+2 when the second word points forward
    ("TO", "THE", "MY" must not end a line); 4 -> 2+2. Longer captions, or a
    line that does not fit, return None and the greedy wrap decides."""
    n = len(words)
    if n <= 2:
        cand = [words]
    elif n == 3:
        # three short words read better whole ("WE ARE BROTHERS") than as 1+2
        sp = wordw(" ", f)
        if sum(wordw(w, f) for w in words) + sp * 2 <= maxw * 0.78:
            return [words]
        bare = re.sub(r"[^A-Z0-9']", "", words[1].upper())
        cand = [words[:1], words[1:]] if bare in STOP else [words[:2], words[2:]]
    elif n == 4:
        cand = [words[:2], words[2:]]
    else:
        return None
    space = wordw(" ", f)
    for ln in cand:
        if sum(wordw(w, f) for w in ln) + space * (len(ln) - 1) > maxw:
            return None
    return cand

def wordw(w, f):
    return f.getbbox(w)[2] - f.getbbox(w)[0]

def pick_key(words):
    """The word the line is about: longest non-stopword, ties go to the later one
    (a payoff usually lands at the end of the line)."""
    best, bi = None, -1
    for i, w in enumerate(words):
        bare = re.sub(r"[^A-Z0-9']", "", w.upper())
        if not bare or bare in STOP or len(bare) < 4:
            continue
        if best is None or len(bare) >= len(best):
            best, bi = bare, i
    return bi

def layout(words, f, maxw):
    """Greedy wrap to at most 2 lines. Returns list[list[word]] or None."""
    space = wordw(" ", f)
    lines, cur, curw = [], [], 0
    for w in words:
        ww = wordw(w, f)
        add = ww + (space if cur else 0)
        if cur and curw + add > maxw:
            lines.append(cur); cur, curw = [w], ww
        else:
            cur.append(w); curw += add
    if cur: lines.append(cur)
    return lines if len(lines) <= 2 else None

def forced(parts, f, maxw):
    """An explicit break ("A\\nB", from a merge of two spoken lines): keep it
    if both parts fit on their own line, else None (the greedy wrap decides)."""
    if len(parts) != 2:
        return None
    space = wordw(" ", f)
    for p in parts:
        if sum(wordw(w, f) for w in p) + space * (len(p) - 1) > maxw:
            return None
    return parts

# SECOND LINE (street-oct10, 2026-10-10). Tal: "add captions under in Arabic that
# are small." An item may carry "sub": a translation drawn BELOW the English at
# 58% of its size, white, same stroke. PIL here has no raqm, so Arabic is shaped
# with arabic_reshaper and ordered with python-bidi before drawing.
SUB_FONT = "C:/Windows/Fonts/arialbd.ttf"
def shape_sub(t):
    try:
        import arabic_reshaper
        from bidi.algorithm import get_display
        return get_display(arabic_reshaper.reshape(t))
    except Exception:
        return t

def render(text, key_idx, idx, style=None, sub=None):
    # "tal" = the captions of his own Homeless Day edit, read off its frames 2026-11-13:
    # bold sans (Arial Bold stands in for his Helvetica-like face), white, sentence case
    # WITH punctuation, a thin dark outline + soft shadow, always ONE line.
    _FACE[0] = TAL_PATH if style == "tal" else GOTHIC_PATH if style == "gothic" else STREET_PATH if style == "street" else FONT_PATH
    if style == "tal":
        text = " ".join(text.split())      # a merged pair of lines stays on one line
    _KEYCOL[0] = YELLOW if style == "street" else GOLD
    words = [w for w in re.split(r"\s+", text.strip()) if w]
    if not words:
        return None
    parts = [[w for w in re.split(r"\s+", p.strip()) if w] for p in text.strip().split("\n")]
    parts = [p for p in parts if p]
    size = BASE
    lines = None
    # a break between two spoken lines wins ("YUSUF ARE YOU MUSLIM? / YES", not
    # "YUSUF ARE YOU / MUSLIM? YES") as long as it fits at >= 68% of the base
    # size; below that, legibility beats grammar and the greedy wrap decides.
    while len(parts) == 2 and size >= max(46, round(BASE * 0.68)):
        lines = forced(parts, font(size), MAXW)
        if lines:
            break
        size -= 4
    if not lines:
        size = BASE
    if not lines and style == "gothic" and len(parts) < 2:
        lines = two_per_line(words, font(size), MAXW)
    while not lines and size >= 46:
        f = font(size)
        lines = layout(words, f, MAXW)
        if lines:
            break
        size -= 4
    if not lines:
        f = font(46); lines = [words]

    f = font(size)
    space = wordw(" ", f)
    stroke = max(4, round(size * 0.085)) if style == "tal" else max(6, round(size * 0.10))
    asc, desc = f.getmetrics()
    lh = asc + desc
    gap = round(size * 0.14)
    W = MAXW + stroke * 4
    H = len(lines) * lh + (len(lines) - 1) * gap + stroke * 4
    sub_f = None
    if sub:
        ss_ = max(36, round(size * 0.72))
        sub_t = shape_sub(sub.strip())
        while ss_ > 24:
            sub_f = ImageFont.truetype(SUB_FONT, ss_)
            if sub_f.getlength(sub_t) <= MAXW:
                break
            ss_ -= 2
        sa, sd = sub_f.getmetrics()
        H += sa + sd + gap
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)

    n = 0
    y = stroke * 2
    for ln in lines:
        lw = sum(wordw(w, f) for w in ln) + space * (len(ln) - 1)
        x = (W - lw) // 2
        for w in ln:
            col = _KEYCOL[0] if n == key_idx else WHITE
            # soft drop shadow first, then the stroked glyph
            d.text((x + 3, y + 4), w, font=f, fill=SHADOW,
                   stroke_width=stroke, stroke_fill=(0, 0, 0, 110))
            d.text((x, y), w, font=f, fill=col,
                   stroke_width=stroke, stroke_fill=STROKE)
            x += wordw(w, f) + space
            n += 1
        y += lh + gap

    if sub_f is not None:
        sst = max(4, round(sub_f.size * 0.10))
        sx = (W - sub_f.getlength(sub_t)) // 2
        d.text((sx + 2, y + 3), sub_t, font=sub_f, fill=SHADOW, stroke_width=sst, stroke_fill=(0, 0, 0, 110))
        d.text((sx, y), sub_t, font=sub_f, fill=WHITE, stroke_width=sst, stroke_fill=STROKE)

    img = img.crop(img.getbbox() or (0, 0, W, H))
    path = os.path.join(OUT, f"cap_{idx:04d}.png")
    img.save(path)
    return {"file": path.replace("\\", "/"), "w": img.width, "h": img.height, "size": size}


# ============================================================ STYLE "nas"
# The Social Accords NAS-style look — MEASURED 2026-09-27 off frames of his own
# MATTHEW NO LIMITS and OUR BIG KITCHEN (formats/nas-explainer.md), not guessed:
#
#   - sentence case, exactly as spoken. Never uppercased.
#   - a narrow sans at regular weight — tall letters, not heavy. Bahnschrift
#     ships with Windows. Its width was MEASURED against theirs, not eyeballed:
#     matching their letter height, SemiCondensed lands within 5% of their
#     width (paycheck 96%, Coffee shop 94.5%). Condensed was 17-20% too narrow
#     - the first attempt used it and visibly squeezed every word.
#   - NO outline. A soft blurred drop shadow only.
#   - white body; the key phrase in GOLD #FACC27 (sampled: #F7CB30..#FACC27
#     across four frames) and ~1.4x LARGER, on its own line below:
#         a real            No Limits
#         paycheck          Coffee shop
#     1.4x comes from paycheck / Coffee shop. The Holocaust frame measured
#     bigger, but its "gold" included the yellow BIG logo on the host's cap.
#   - a number is its own big BOLD white line, the words small beneath:
#         300,000
#         meals
#
# Gold is never automatic — about half their captions have no gold at all.
# The caller names the phrase ("key": "Coffee shop"); otherwise it is white.
NAS_FONT = "C:/Windows/Fonts/bahnschrift.ttf"
NAS_GOLD = (0xFA, 0xCC, 0x27, 255)
NAS_KEY_SCALE = 1.4
NAS_NUM_SCALE = 1.6
_nas_cache = {}

def nas_font(sz, style="SemiCondensed"):
    k = (sz, style)
    if k not in _nas_cache:
        f = ImageFont.truetype(NAS_FONT, sz)
        names = f.get_variation_names()
        want = [n for n in names if (n.decode() if isinstance(n, bytes) else n) == style]
        if want:
            f.set_variation_by_name(want[0])
        _nas_cache[k] = f
    return _nas_cache[k]

NUMBER = re.compile(r"^[$€£]?\d[\d,.]*[%+]?$")

def nas_span(words, key):
    """Word index range [i, j) of the key phrase, matched case-insensitively
    and ignoring punctuation. None if absent."""
    if not key:
        return None
    norm = lambda w: re.sub(r"[^\w']", "", w).lower()
    kw = [norm(w) for w in key.split() if norm(w)]
    ws = [norm(w) for w in words]
    for i in range(len(ws) - len(kw) + 1):
        if ws[i:i + len(kw)] == kw:
            return (i, i + len(kw))
    return None

def render_nas(text, key, idx):
    words = [w for w in re.split(r"\s+", text.strip()) if w]
    if not words:
        return None
    base = BASE
    for _ in range(12):                       # shrink until every line fits
        white = nas_font(base, "SemiCondensed")
        gold = nas_font(round(base * NAS_KEY_SCALE), "SemiCondensed")
        num = nas_font(round(base * NAS_NUM_SCALE), "Bold SemiCondensed")
        span = nas_span(words, key)
        lines = []                            # list of [(word, font, colour)]
        if span and span[1] == len(words) and span[0] > 0:
            # key at the end -> white line, then the gold line beneath it
            lines.append([(w, white, WHITE) for w in words[:span[0]]])
            lines.append([(w, gold, NAS_GOLD) for w in words[span[0]:]])
        elif span:
            # key first or mid-line -> one line, mixed sizes on a shared baseline
            lines.append([(w, gold if span[0] <= i < span[1] else white,
                           NAS_GOLD if span[0] <= i < span[1] else WHITE)
                          for i, w in enumerate(words)])
        elif NUMBER.match(words[0]) and len(words) > 1:
            lines.append([(words[0], num, WHITE)])
            lines.append([(w, white, WHITE) for w in words[1:]])
        elif len(words) == 1 and NUMBER.match(words[0]):
            lines.append([(words[0], num, WHITE)])
        else:
            lines.append([(w, white, WHITE) for w in words])
        widths = [sum(wordw(w, f) for w, f, _ in ln) +
                  wordw(" ", ln[0][1]) * (len(ln) - 1) for ln in lines]
        if max(widths) <= MAXW:
            break
        base = int(base * 0.9)

    pad = round(base * 0.35)
    metrics = [max(f.getmetrics()[0] for _, f, _ in ln) for ln in lines]      # ascent
    descs = [max(f.getmetrics()[1] for _, f, _ in ln) for ln in lines]
    gap = round(base * 0.02)
    W = max(widths) + pad * 2
    H = sum(a + d for a, d in zip(metrics, descs)) + gap * (len(lines) - 1) + pad * 2
    txt = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    shd = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dt, ds = ImageDraw.Draw(txt), ImageDraw.Draw(shd)
    y = pad
    for ln, lw, asc, desc in zip(lines, widths, metrics, descs):
        x = (W - lw) // 2
        sp = wordw(" ", ln[0][1])
        for w, f, col in ln:
            yy = y + asc - f.getmetrics()[0]   # shared baseline across sizes
            ds.text((x, yy + max(2, base // 24)), w, font=f, fill=(0, 0, 0, 200))
            dt.text((x, yy), w, font=f, fill=col)
            x += wordw(w, f) + sp
        y += asc + desc + gap
    from PIL import ImageFilter
    # TWO shadows, still no outline. The soft wide one is their look; alone it
    # failed on a bright busy background (white words over a white Stitch
    # blanket went grey-on-white in the first real render). A tight second
    # shadow hugging the glyphs restores the edge without drawing a stroke.
    wide = shd.filter(ImageFilter.GaussianBlur(max(3, base // 14)))
    tight = shd.filter(ImageFilter.GaussianBlur(max(1, base // 45)))
    img = Image.alpha_composite(Image.alpha_composite(wide, tight), txt)
    img = img.crop(img.getbbox() or (0, 0, W, H))
    path = os.path.join(OUT, f"cap_{idx:04d}.png")
    img.save(path)
    return {"file": path.replace("\\", "/"), "w": img.width, "h": img.height, "size": base}

# ============================================================ STYLE "dose"
# Tal 2026-12-19, the Dose of Society street Q&A (formats/street-qa-dose.md). MEASURED on DgdA46EI_BS frames:
# a Futura-like geometric sans (Century Gothic regular is the installed match), WHITE, sentence case with punctuation,
# a soft dark drop shadow, NO outline, NO box, one line. Two sizes: the opening QUESTION big (132 px, 1-2 words,
# centred y 0.62) and every answer small (84 px, letter-spaced 0.06 em, thickened, 1-3 words, centred y 0.84). Placement is phrase-captions.py's job.
DOSE_FONT = "C:/Windows/Fonts/GOTHIC.TTF"
_dose_cache = {}
def render_dose(text, idx, size, track=None):
    from PIL import ImageFilter
    if size not in _dose_cache:
        _dose_cache[size] = ImageFont.truetype(DOSE_FONT, size)
    f = _dose_cache[size]
    t = " ".join(text.split())
    # the small answer line is letter-spaced (measured: "in love with" 555 px wide at 66 px tall on 1080x1920);
    # the big question line is not. track = extra space per letter, in em.
    if track is None:
        track = 0.06 if size < 110 else 0.0
    # their face (Futura Medium) is heavier than Century Gothic regular: thicken by a white stroke
    bold = max(1, round(size * 0.025))
    # 2026-12-19 (Tal's Dose shoot: every speaker holds the white-and-gold SA mic flag and wears light clothes): a dark
    # outline under the white, so the words read on a white shirt or the flag. Tal's standard: white with a dark outline.
    edge = max(2, round(size * 0.06))
    def width(s_, fnt, sz):
        return sum(fnt.getlength(ch) for ch in s_) + track * sz * (len(s_) - 1) + 2 * (bold + edge)
    # Tal 2026-12-19: Dose answers are ONE line ("like 'My community here'"); phrase-captions keeps pieces short enough.
    lines = [t]
    while max(width(L, f, size) for L in lines) > 1000 and size > 40:
        size -= 4
        f = ImageFont.truetype(DOSE_FONT, size)
        bold = max(1, round(size * 0.025)); edge = max(2, round(size * 0.06))
    pad = round(size * 0.4)
    asc, desc = f.getmetrics()
    lh = int((asc + desc) * 1.05)
    W = int(max(width(L, f, size) for L in lines)) + pad * 2
    H = lh * (len(lines) - 1) + asc + desc + pad * 2
    dark = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    txt = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dd, d = ImageDraw.Draw(dark), ImageDraw.Draw(txt)
    for i, L in enumerate(lines):
        x = pad + (W - 2 * pad - width(L, f, size)) / 2 + bold + edge
        y = pad + i * lh
        for ch in L:
            dd.text((x, y), ch, font=f, fill=(0, 0, 0, 255), stroke_width=bold + edge, stroke_fill=(0, 0, 0, 255))
            d.text((x, y), ch, font=f, fill=WHITE, stroke_width=bold, stroke_fill=WHITE)
            x += f.getlength(ch) + track * size
    alpha = txt.getchannel("A")
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sh.putalpha(alpha.point(lambda v: int(v * 0.6)))
    soft = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    soft.alpha_composite(sh, (0, max(2, round(size * 0.04))))
    soft = soft.filter(ImageFilter.GaussianBlur(max(2, size * 0.06)))
    dark.putalpha(dark.getchannel("A").point(lambda v: int(v * 0.72)))
    img = Image.alpha_composite(Image.alpha_composite(soft, dark), txt)
    path = os.path.join(OUT, f"cap_{idx:04d}.png")
    img.save(path)
    # cy = the text's visual centre inside the image, so the caller can centre the WORDS on capY
    return {"file": path.replace("\\", "/"), "w": img.width, "h": img.height, "size": size, "cy": pad + (lh * (len(lines) - 1) + asc + desc) / 2}

# ============================================================ STYLE "classic"
# Tal, 2026-11-15, a screenshot of a reel caption: "look at these captions, do this".
# MEASURED off that frame (assets/references/caption-classic-what-makes-you-happy/):
#   "What makes / you happy?" - sentence case WITH punctuation, a bold rounded system
#   sans (the phone's own face; Segoe UI Black is the Windows match), WHITE, NO outline,
#   only a soft drop shadow, big: "What makes" spans 62% of frame width, which is Segoe
#   UI Black at ~108 px on a 1080-wide frame. Two short lines, broken where the widths
#   are most even, line height ~1.05.
CLASSIC_FONT = "C:/Windows/Fonts/seguibl.ttf"   # Black: compared side by side with his frame, Bold read lighter than it
_cl_cache = {}
def cl_font(sz):
    if sz not in _cl_cache:
        _cl_cache[sz] = ImageFont.truetype(CLASSIC_FONT, sz)
    return _cl_cache[sz]

def render_classic(text, idx, color=None, caps=False):
    # color/caps (Tal 2026-11-20, his "POV: MEETING A CHRISTIAN FROM JAPAN" reel: "captions should be yellow"):
    # the same layout in his yellow, ALL CAPS, with a dark outline so yellow holds on a bright sky.
    from PIL import ImageFilter
    if caps:
        text = text.upper()
    words = [w for w in re.split(r"\s+", " ".join(text.split("\n")).strip()) if w]
    if not words:
        return None
    maxw = min(MAXW, 930)
    size = BASE
    while True:
        f = cl_font(size)
        sp = f.getlength(" ")
        full = sum(f.getlength(w) for w in words) + sp * (len(words) - 1)
        if full <= maxw * 0.72 or len(words) == 1:
            lines = [words]
        else:   # the 2-line break with the most even widths
            best = None
            for k in range(1, len(words)):
                a = sum(f.getlength(w) for w in words[:k]) + sp * (k - 1)
                b = sum(f.getlength(w) for w in words[k:]) + sp * (len(words) - k - 1)
                if best is None or max(a, b) < best[0]:
                    best = (max(a, b), k)
            lines = [words[:best[1]], words[best[1]:]]
        widest = max(sum(f.getlength(w) for w in ln) + sp * (len(ln) - 1) for ln in lines)
        if widest <= maxw or size <= 52:
            break
        size -= 4
    lh = round(size * 1.05)
    pad = round(size * 0.35)
    W = int(widest) + pad * 2
    H = lh * len(lines) + pad * 2
    txt = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(txt)
    y = pad
    for ln in lines:
        t = " ".join(ln)
        x = (W - f.getlength(t)) / 2
        if color:
            d.text((x, y), t, font=f, fill=tuple(color) + (255,), stroke_width=max(4, round(size * 0.07)), stroke_fill=(0, 0, 0, 255))
        else:
            d.text((x, y), t, font=f, fill=WHITE)
        y += lh
    alpha = txt.getchannel("A")
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sh.putalpha(alpha.point(lambda v: int(v * 0.55)))
    soft = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    soft.alpha_composite(sh, (0, max(2, round(size * 0.03))))
    soft = soft.filter(ImageFilter.GaussianBlur(max(3, size * 0.07)))
    tight = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    tight.putalpha(alpha.point(lambda v: int(v * 0.35)))
    tight = tight.filter(ImageFilter.GaussianBlur(max(1, size * 0.015)))
    img = Image.alpha_composite(Image.alpha_composite(soft, tight), txt)
    img = img.crop(img.getbbox() or (0, 0, W, H))
    path = os.path.join(OUT, f"cap_{idx:04d}.png")
    img.save(path)
    return {"file": path.replace("\\", "/"), "w": img.width, "h": img.height, "size": size}

# ============================================================ STYLE "karaoke"
# Tal 2026-11-20, his own Social Accords reel Df8FR3ro9e5 ("POV: Meeting a Christian in Israel"): "Make captions like
# this!!!". MEASURED (assets/references/caption-yellow-Df8FR3ro9e5/): ONE line of 2-4 words, ALL CAPS, a heavy round
# sans (Montserrat ExtraBold is the match here), WHITE with a soft dark shadow and no hard outline; the word being
# spoken is YELLOW. Line centre at 0.67 of the frame, "YOU'RE BRINGING 500" spans ~78% of the width (~74 px face).
#
# 2026-11-26, his reel DeXlBu5R0Tu (the two teachers; Tal: "these are the captions you should be copying ...
# sometimes Arabic under"). Same karaoke, measured on its 720x1280 frames (formats/pov-walk-up.md section 0):
#   case="spoken"  words exactly as said - lowercase, a capital only on a name or "I" ("is from Yemen"), NO punctuation
#   italic=True    a bold italic lean (Montserrat has no italic axis: the line is sheared, ITALIC_K)
#   outline=True   a hard black outline ~6% of the face, not the faint 2.5% one
#   sub="..."      a small second line UNDER it (Arabic on his reel), ~0.48 of the face, white, black outline,
#                  shaped with arabic_reshaper + bidi (his own reel shows the letters UNjoined - a defect, not a look)
# The returned "cy" is the English line's centre inside the PNG, so a sub line never moves the English line.
KARAOKE_ITALIC_K = 0.2
# 2026-11-27, Tal's studio (system/studio): "I can just like literally change the caption font". "capFont" in edit.json.
_AF = "C:/Users/taldo/Downloads/videos to edit/system/assets-fonts/"
KFONTS = {"montserrat": STREET_PATH, "arial": TAL_PATH, "arial-black": FONT_PATH, "segoe": "C:/Windows/Fonts/seguibl.ttf",
          "gothic": GOTHIC_PATH, "impact": "C:/Windows/Fonts/impact.ttf", "anton": _AF + "Anton-Regular.ttf",
          "archivo": _AF + "ArchivoBlack-Regular.ttf",
          "segoe-bold": "C:/Windows/Fonts/segoeuib.ttf"}      # + italic: the face of his reel Dgy4x3aIomh (2026-12-20)
_KFONT = ["montserrat"]
def kfont(size):
    f = ImageFont.truetype(KFONTS.get(_KFONT[0], STREET_PATH), size)
    if KFONTS.get(_KFONT[0], STREET_PATH) == STREET_PATH:
        try:
            f.set_variation_by_axes([800])
        except Exception:
            pass
    return f
def render_karaoke(text, key, idx, color=None, case="upper", italic=False, outline=False, sub=None, font=None):
    from PIL import ImageFilter
    _KFONT[0] = font or "montserrat"
    f = kfont(BASE)
    if case == "spoken":
        words = [re.sub(r"[^\w'’/-]", "", w) for w in text.split()]     # "/" stays: "9/11", not "911"
        words = [w for w in words if w]
    else:
        # his reel keeps ? and ! but no commas or full stops ("SO YOU ARE A", "PASTORS TO ISRAEL?")
        words = [w.rstrip(",.;:") for w in text.upper().split() if w.rstrip(",.;:")]
    if not words:
        return None
    size = BASE
    sp = f.getlength(" ")
    full = sum(f.getlength(w) for w in words) + sp * (len(words) - 1)
    while full > min(MAXW, 960) and size > 48:
        size -= 4
        f = kfont(size)
        sp = f.getlength(" ")
        full = sum(f.getlength(w) for w in words) + sp * (len(words) - 1)
    pad = round(size * 0.4)
    sub_t, sub_f, sub_w = None, None, 0
    if sub and sub.strip():
        sub_t = shape_sub(sub.strip())
        ss_ = round(size * 0.48)          # his Arabic line measures ~0.45-0.5 of the English face
        while True:
            sub_f = ImageFont.truetype(SUB_FONT, ss_)
            sub_w = sub_f.getlength(sub_t)
            if sub_w <= 1000 or ss_ <= 26:
                break
            ss_ -= 2
    W = int(max(full + (KARAOKE_ITALIC_K * size if italic else 0), sub_w)) + pad * 2
    line_h = round(size * 1.3)
    gap = round(size * 0.5)           # his: English ink bottom -> Arabic ink top ~0.55 of the face
    H = line_h + pad * 2 + ((sum(sub_f.getmetrics()) + gap) if sub_f else 0)
    txt = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(txt)
    x = (W - full) / 2
    hi = tuple(color or (255, 222, 0)) + (255,)
    # outline: True = 6 % of the face; a number sets it (his reel Dgy4x3aIomh measures ~0.115)
    sw, sf = (max(3, round(size * (0.06 if outline is True else outline))), (0, 0, 0, 255)) if outline else (max(1, round(size * 0.025)), (0, 0, 0, 150))
    for over in ((False, True) if outline and outline is not True else (True,)):     # a thick outline must not bite the next word
        x = (W - full) / 2
        for i, w in enumerate(words):
            d.text((x, pad), w, font=f, fill=hi if i == key else WHITE, stroke_width=0 if over and outline and outline is not True else sw, stroke_fill=sf)
            x += f.getlength(w) + sp
    eb = txt.getbbox() or (0, 0, W, H)
    cy_line = (eb[1] + eb[3]) / 2          # the English line's ink centre, before any sub line is drawn
    if italic:
        txt = txt.transform(txt.size, Image.AFFINE, (1, KARAOKE_ITALIC_K, -KARAOKE_ITALIC_K * cy_line, 0, 1, 0),
                            Image.BICUBIC)
        d = ImageDraw.Draw(txt)
    if sub_f is not None:
        sst = max(2, round(sub_f.size * 0.09))
        d.text(((W - sub_w) / 2, eb[3] + gap), sub_t, font=sub_f, fill=WHITE, stroke_width=sst, stroke_fill=(0, 0, 0, 255))
    alpha = txt.getchannel("A")
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sh.putalpha(alpha.point(lambda v: int(v * 0.7)))
    soft = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    soft.alpha_composite(sh, (0, max(2, round(size * 0.05))))
    soft = soft.filter(ImageFilter.GaussianBlur(max(3, size * 0.09)))
    img = Image.alpha_composite(soft, txt)
    bb = img.getbbox() or (0, 0, W, H)
    img = img.crop(bb)
    path = os.path.join(OUT, f"cap_{idx:04d}.png")
    img.save(path)
    return {"file": path.replace("\\", "/"), "w": img.width, "h": img.height, "size": size, "cy": round(cy_line - bb[1], 1)}

# ============================================================ STYLES "povsub" + "pop"
# 2026-11-26, his 123K reel DewAic1INGP ("POV: Meeting A Black Jew In Israel", Nissim Black). MEASURED on its
# 540x960 frames, scaled to 1080x1920 (assets/references/pov-DewAic1INGP/, formats/pov-walk-up.md section 0):
#   povsub - the running subtitle: SENTENCE case with punctuation, a rounded bold sans (Montserrat Bold matches),
#            WHITE, soft dark shadow, at most 2 short lines (~40% of the width each), centre ~0.69. The key words are
#            GOLD (223,193,44): write them as *word* in phrases.json; with no marks one word is picked.
#   pop    - the keyword card ABOVE it: a small gold serif ITALIC lead-in ("raised", "then", "now", "moved to") over
#            a big white heavy CAPS word ("MUSLIM", "CHRISTIANITY", "ISRAEL"); a number is big and gold ("2013").
#            Lead centre ~0.473, big word centre ~0.527 (104 px apart); big caps ~54 px cap height, lead 48 px.
POV_GOLD = (223, 193, 44, 255)
POV_SERIF_I = "C:/Windows/Fonts/georgiaz.ttf"   # Georgia Bold Italic: "raised" at 48 px = 160 px wide, his 162

def _mont(sz, weight="Bold"):
    f = ImageFont.truetype(STREET_PATH, sz)
    try:
        f.set_variation_by_name(weight)
    except Exception:
        pass
    return f

def _soft(txt, size, dark=0.75, blur=0.08, outline=0):
    from PIL import ImageFilter
    W, H = txt.size
    alpha = txt.getchannel("A")
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sh.putalpha(alpha.point(lambda v: int(v * dark)))
    soft = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    soft.alpha_composite(sh, (0, max(2, round(size * 0.05))))
    soft = soft.filter(ImageFilter.GaussianBlur(max(2, size * blur)))
    return Image.alpha_composite(soft, txt)

def render_povsub(text, idx, size=46, linew=470):
    marked = "*" in text
    toks = [t for t in text.split() if t]
    keys = set()
    clean = []
    for i, t in enumerate(toks):
        if t.startswith("*") or t.endswith("*") or (t.strip("*") != t and "*" in t):
            keys.add(i)
        clean.append(t.replace("*", ""))
    if not marked:                                # no hand marks: the longest real word, never a contraction ("you're")
        k = pick_key([w if not re.search(r"['’]", w) else "a" for w in clean])
        if k >= 0:
            keys.add(k)
    f = _mont(size)
    sp = f.getlength(" ")
    lens = [f.getlength(w) for w in clean]
    full = sum(lens) + sp * (len(clean) - 1)
    lines = [list(range(len(clean)))]
    if full > linew and len(clean) > 1:          # two lines, the most even break
        best = min(range(1, len(clean)), key=lambda k: abs((sum(lens[:k]) + sp * (k - 1)) - (sum(lens[k:]) + sp * (len(clean) - k - 1))))
        lines = [list(range(best)), list(range(best, len(clean)))]
    lh = round(size * 1.22)
    pad = round(size * 0.5)
    W = int(max(sum(lens[i] for i in ln) + sp * (len(ln) - 1) for ln in lines)) + pad * 2
    H = lh * len(lines) + pad * 2
    txt = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(txt)
    y = pad
    for ln in lines:
        lw = sum(lens[i] for i in ln) + sp * (len(ln) - 1)
        x = (W - lw) / 2
        for i in ln:
            d.text((x, y), clean[i], font=f, fill=POV_GOLD if i in keys else WHITE,
                   stroke_width=max(1, round(size * 0.03)), stroke_fill=(0, 0, 0, 140))
            x += lens[i] + sp
        y += lh
    img = _soft(txt, size)
    img = img.crop(img.getbbox() or (0, 0, W, H))
    path = os.path.join(OUT, f"cap_{idx:04d}.png")
    img.save(path)
    return {"file": path.replace("\\", "/"), "w": img.width, "h": img.height, "size": size}

def render_pop(big, lead, idx, size=78, number=None, color=None):
    big = (big or "").strip()
    if number is None:
        number = bool(re.fullmatch(r"[\d,.%$]+", big))
    bsz = round(size * 2.0) if number else size
    fb = _mont(bsz, "ExtraBold")
    bt = big if number else big.upper()
    bw = fb.getlength(bt)
    while bw > 980 and bsz > 40:
        bsz -= 4; fb = _mont(bsz, "ExtraBold"); bw = fb.getlength(bt)
    fl = ImageFont.truetype(POV_SERIF_I, round(size * 0.62)) if lead else None
    lw = fl.getlength(lead) if lead else 0
    pad = round(size * 0.5)
    lead_h = round(size * 1.15) if lead else 0     # his lead centre -> big-word centre = 104 px at size 78
    W = int(max(bw, lw)) + pad * 2
    H = pad * 2 + lead_h + round(bsz * 1.15)
    txt = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(txt)
    if lead:
        d.text(((W - lw) / 2, pad), lead, font=fl, fill=POV_GOLD)
    bcol = tuple(color) + (255,) if color else (POV_GOLD if number else WHITE)
    by = pad + lead_h
    d.text(((W - bw) / 2, by), bt, font=fb, fill=bcol, stroke_width=max(1, round(bsz * 0.02)), stroke_fill=(0, 0, 0, 120))
    bb = d.textbbox(((W - bw) / 2, by), bt, font=fb)
    img = _soft(txt, bsz, dark=0.8, blur=0.07)
    crop = img.getbbox() or (0, 0, W, H)
    img = img.crop(crop)
    path = os.path.join(OUT, f"pop_{idx:04d}.png")
    img.save(path)
    # "cy" = the big word's centre inside the PNG, so the big word lands exactly where asked
    return {"file": path.replace("\\", "/"), "w": img.width, "h": img.height, "size": bsz,
            "cy": round((bb[1] + bb[3]) / 2 - crop[1], 1)}

# "pill" (2026-11-26, his 505K reel DagXcvrR7ib): ONE card per video on the line where a myth is spoken - black bold
# sentence case (Montserrat SemiBold ~64 px) on a yellow rounded card ("It's not what you see"), centre ~y 0.72, ~2 s.
# Matched against his frame at 40 s. formats/pov-walk-up.md section 0b.
POV_PILL = (255, 214, 10, 255)
def render_pill(text, idx, size=64):
    text = text.replace("'", "’")      # his card: a curly apostrophe
    f = _mont(size, "SemiBold")
    tw = f.getlength(text)
    while tw > 900 and size > 30:
        size -= 2; f = _mont(size, "SemiBold"); tw = f.getlength(text)
    px, py, m = round(size * 0.5), round(size * 0.32), 24     # measured on his 40 s frame: tight, radius ~0.3 of the height
    a, dsc = f.getmetrics()
    W, H = int(tw) + px * 2 + m * 2, a + dsc + py * 2 + m * 2
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    from PIL import ImageFilter
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([m, m + 5, W - m, H - m + 5], radius=round((H - 2 * m) * 0.3), fill=(0, 0, 0, 90))
    img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(8)))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([m, m, W - m, H - m], radius=round((H - 2 * m) * 0.3), fill=POV_PILL)
    d.text((m + px, m + py), text, font=f, fill=(12, 12, 12, 255))
    path = os.path.join(OUT, f"pill_{idx:04d}.png")
    img.save(path)
    return {"file": path.replace("\\", "/"), "w": img.width, "h": img.height, "size": size, "cy": H / 2}

# "photo" (2026-11-26, the archive cards of his pastor reel Df8FR3ro9e5, measured on its 26 s frame): a photo card
# 0.8 of the frame wide, thin white border + rounded corners, a black rounded LABEL tab on its top edge (white bold,
# "1967"), a two-line white caption over a dark fade at its bottom, a tiny credit line under the card. B&W by default
# (his are archive photos). Placed with its top at ~0.50 H; the running captions move to ~0.205 H while it shows.
def render_photo(path, label, note, credit, idx, bw=True, width=864):
    from PIL import ImageFilter, ImageOps
    ph = Image.open(path).convert("RGB")
    if bw:
        ph = ImageOps.grayscale(ph).convert("RGB")
    pw, phh = width - 16, round((width - 16) * 0.715)          # his card: 576 x 412 on 720 = 0.715
    ph = ImageOps.fit(ph, (pw, phh), Image.LANCZOS, centering=(0.5, 0.45))
    fade = Image.new("L", (1, phh)); fade.putdata([int(max(0, (y / phh - 0.55) / 0.45) * 210) for y in range(phh)])
    dark = Image.new("RGB", (pw, phh), (0, 0, 0))
    ph = Image.composite(dark, ph, fade.resize((pw, phh)))
    m, lab_h = 24, 70
    W, H = width + 2 * m, phh + 16 + 2 * m + lab_h // 2 + 60
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    top = m + lab_h // 2
    ImageDraw.Draw(sh).rounded_rectangle([m, top + 6, m + width, top + phh + 16 + 6], radius=16, fill=(0, 0, 0, 120))
    img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10)))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([m, top, m + width, top + phh + 16], radius=16, fill=(255, 255, 255, 255))
    mask = Image.new("L", (pw, phh), 0); ImageDraw.Draw(mask).rounded_rectangle([0, 0, pw, phh], radius=10, fill=255)
    img.paste(ph, (m + 8, top + 8), mask)
    if label:
        fl = _mont(38, "ExtraBold"); lw = fl.getlength(label)
        lx = (W - lw) / 2 - 22
        d.rounded_rectangle([lx, m, lx + lw + 44, m + lab_h - 6], radius=18, fill=(14, 14, 14, 255))
        d.text((lx + 22, m + 10), label, font=fl, fill=WHITE)
    if note:
        fn = _mont(34, "SemiBold")
        words, lines, cur = note.split(), [], ""
        for w in words:
            t = (cur + " " + w).strip()
            if fn.getlength(t) > pw - 80 and cur:
                lines.append(cur); cur = w
            else:
                cur = t
        lines.append(cur)
        y = top + 8 + phh - 22 - len(lines) * 44
        for ln in lines[:2]:
            d.text(((W - fn.getlength(ln)) / 2, y), ln, font=fn, fill=WHITE)
            y += 44
    if credit:
        fc = _mont(22, "Medium"); cw = fc.getlength(credit)
        d.text(((W - cw) / 2, top + phh + 16 + 14), credit, font=fc, fill=(255, 255, 255, 235),
               stroke_width=1, stroke_fill=(0, 0, 0, 160))
    out = os.path.join(OUT, f"photo_{idx:04d}.png")
    img.save(out)
    return {"file": out.replace("\\", "/"), "w": img.width, "h": img.height, "size": 0, "top": m}

# "icon" (2026-11-26, Tal: "friends that are Jewish - pop in a Jewish star ... gay - pop in a gay pride flag ... India
# and Pakistan flag pop up"): ONE symbol popping in over the speaker, above the caption. icon = an image path (a flag),
# "pride" (drawn: PIL has no raqm, so the rainbow-flag emoji sequence would split into two glyphs), or one emoji
# character drawn in colour from Segoe UI Emoji (U+2721 star of David, U+262A star and crescent, U+271D cross ...).
def render_icon(icon, idx, size=400):
    from PIL import ImageFilter
    pad = 30
    if icon == "pride":
        w, h = size, round(size * 0.66)
        im = Image.new("RGBA", (w, h))
        d = ImageDraw.Draw(im)
        for k, c in enumerate([(228, 3, 3), (255, 140, 0), (255, 237, 0), (0, 128, 38), (0, 77, 255), (117, 7, 135)]):
            d.rectangle([0, k * h / 6, w, (k + 1) * h / 6], fill=c + (255,))
        framed = True
    elif os.path.exists(icon):
        im = Image.open(icon).convert("RGBA")
        im.thumbnail((size, size))
        framed = True
    else:
        f = ImageFont.truetype("C:/Windows/Fonts/seguiemj.ttf", 109)       # colour bitmap strikes exist at 109
        tmp = Image.new("RGBA", (340, 300), (0, 0, 0, 0))
        ImageDraw.Draw(tmp).text((60, 60), icon, font=f, embedded_color=True)
        im = tmp.crop(tmp.getbbox() or (0, 0, 340, 300))
        k = size / max(im.size); im = im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS)
        framed = False
    if framed:                                      # rounded corners + thin white edge, like his cards
        m = Image.new("L", im.size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, im.width - 1, im.height - 1], radius=18, fill=255)
        im.putalpha(m)
        edge = Image.new("RGBA", (im.width + 12, im.height + 12), (0, 0, 0, 0))
        ImageDraw.Draw(edge).rounded_rectangle([0, 0, edge.width - 1, edge.height - 1], radius=22, fill=(255, 255, 255, 255))
        edge.alpha_composite(im, (6, 6)); im = edge
    W, H = im.width + 2 * pad, im.height + 2 * pad
    out = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sh.putalpha(Image.new("L", (W, H), 0)); sa = im.getchannel("A").point(lambda v: int(v * 0.55))
    shadow = Image.new("RGBA", im.size, (0, 0, 0, 255)); shadow.putalpha(sa)
    sh.alpha_composite(shadow, (pad, pad + 8)); sh = sh.filter(ImageFilter.GaussianBlur(10))
    out.alpha_composite(sh); out.alpha_composite(im, (pad, pad))
    path = os.path.join(OUT, f"icon_{idx:04d}.png")
    out.save(path)
    return {"file": path.replace("\\", "/"), "w": W, "h": H, "size": size, "cy": H / 2}

# ============================================================ STYLES "nissim" + "fabian" + "nvidia" + "titleword"
# 2026-12-05, Tal's NAS-style edits (his script + his footage). MEASURED off frames of three of his own videos
# (formats/nas-explainer.md, "Built 2026-12-05"; frames in assets/references/*-2026-12-05/). Every number below was read
# off a 720x1280 frame and scaled x1.5 to 1080x1920, then checked by rendering side by side with a crop of the frame.
#   nissim  (SA reel DfXceQEiWTw): Montserrat Bold, sentence case WITH punctuation, white #FEFDFC, soft shadow, no
#           outline. "into my basement." = 0.575 W wide, ink 41 px of 720 -> Montserrat Bold 64 at 1080 (627 px, ink 64).
#           Line centre y 0.634. Optional translation line ("sub") in yellow #EDE251, ink ~0.75 of the English, centre
#           y 0.683 (English centre -> sub centre = 94 px at 1920).
#   fabian  (SA reel DeDBrNIosDd): a heavy old-style serif, white, thin black outline + soft shadow, can wrap to 2
#           lines, centre y 0.65. Closest installed face: Source Serif 4 Black, tracked -0.03 em ("Fabian grew up with"
#           = 568 of 720 -> 852 px at size 93). Georgia Bold was too light. KEY WORD: write it *marked* ("He is from
#           *Lebanon*") -> drawn UNDER the serif line in gold Anton caps (LEBANON: cap 75 of 720 -> Anton 129 = 1.39x the
#           serif size, 37 px below the serif baseline), gold #FACC27 (sampled #F7C92A). Translation line gold #C3A960.
#   nvidia  (Tal x NVIDIA): small white sans, regular weight, sentence case. "And that is not even" = 0.388 W ->
#           Arial Regular 48 at 1080 (ink 35, theirs 34.5). Faint soft shadow, no outline. Centre y 0.633.
# Every one returns "cy" = the first (English) line's centre inside the PNG, so the caller pins THAT line at capY and a
# key word or translation hangs below it without moving it.
NIS_WHITE = (0xFE, 0xFD, 0xFC, 255)
NIS_YELLOW = (0xED, 0xE2, 0x51, 255)
FAB_GOLD = (0xFA, 0xCC, 0x27, 255)
FAB_SUBGOLD = (0xC3, 0xA9, 0x60, 255)
SERIF4 = "C:/Users/taldo/Downloads/videos to edit/system/assets-fonts/SourceSerif4.ttf"
ANTON = "C:/Users/taldo/Downloads/videos to edit/system/assets-fonts/Anton-Regular.ttf"
GEORGIA = "C:/Windows/Fonts/georgia.ttf"

NIS_SUB_FONT = "C:/Windows/Fonts/segoeuib.ttf"     # Segoe UI Bold: heavier Arabic than Arial Bold, closer to his

def _sub_font(sub_t, size, maxw, face=None):
    ss_ = max(20, round(size))
    while True:
        f = ImageFont.truetype(face or SUB_FONT, ss_)
        if f.getlength(sub_t) <= maxw or ss_ <= 22:
            return f
        ss_ -= 2

def _wrap2(words, measure, maxw):
    """One line if it fits, else the most even 2-line break; None if even that does not fit."""
    if measure(" ".join(words)) <= maxw or len(words) == 1:
        return [words]
    best = min(range(1, len(words)), key=lambda k: max(measure(" ".join(words[:k])), measure(" ".join(words[k:]))))
    ls = [words[:best], words[best:]]
    return ls if max(measure(" ".join(l)) for l in ls) <= maxw else None

def render_nissim(text, idx, size=64, sub=None, maxw=900):
    words = [w for w in " ".join(text.replace("*", "").split("\n")).split() if w]
    if not words:
        return None
    while True:
        f = _mont(size, "Bold")
        lines = _wrap2(words, f.getlength, maxw)
        if lines or size <= 36:
            lines = lines or [words]
            break
        size -= 2
    lh = round(size * 1.2)
    pad = round(size * 0.5)
    sub_t = shape_sub(sub.strip()) if sub and sub.strip() else None
    sub_f = _sub_font(sub_t, size * 0.70, min(maxw, size * 10.9), NIS_SUB_FONT) if sub_t else None
    widths = [f.getlength(" ".join(l)) for l in lines]
    W = int(max(widths + ([sub_f.getlength(sub_t)] if sub_f else []))) + pad * 2
    H = pad * 2 + lh * len(lines) + (round(size * 1.6) if sub_f else 0)
    txt = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(txt)
    y = pad
    for l, lw in zip(lines, widths):
        d.text(((W - lw) / 2, y), " ".join(l), font=f, fill=NIS_WHITE)
        y += lh
    eb = txt.getbbox()
    first = d.textbbox(((W - widths[0]) / 2, pad), " ".join(lines[0]), font=f)
    cy = (first[1] + first[3]) / 2
    if sub_f:
        # his: English centre -> Arabic centre = 0.049 H = 1.47x the face; measured from the LAST English line
        sb = sub_f.getbbox(sub_t)
        last_cy = cy + lh * (len(lines) - 1)
        sy = last_cy + size * 1.47 - (sb[1] + sb[3]) / 2
        d.text(((W - sub_f.getlength(sub_t)) / 2, sy), sub_t, font=sub_f, fill=NIS_YELLOW)
    img = _soft(txt, size, dark=0.6, blur=0.07)
    bb = img.getbbox() or (0, 0, W, H)
    img = img.crop(bb)
    path = os.path.join(OUT, f"cap_{idx:04d}.png")
    img.save(path)
    return {"file": path.replace("\\", "/"), "w": img.width, "h": img.height, "size": size, "cy": round(cy - bb[1], 1)}

def render_nvidia(text, idx, size=48, sub=None, maxw=760):
    words = [w for w in " ".join(text.replace("*", "").split("\n")).split() if w]
    if not words:
        return None
    f = ImageFont.truetype("C:/Windows/Fonts/arial.ttf", size)
    lines = _wrap2(words, f.getlength, maxw) or [words]
    lh = round(size * 1.22)
    pad = round(size * 0.5)
    sub_t = shape_sub(sub.strip()) if sub and sub.strip() else None
    sub_f = _sub_font(sub_t, size * 0.8, maxw) if sub_t else None
    widths = [f.getlength(" ".join(l)) for l in lines]
    W = int(max(widths + ([sub_f.getlength(sub_t)] if sub_f else []))) + pad * 2
    H = pad * 2 + lh * len(lines) + (round(size * 1.5) if sub_f else 0)
    txt = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(txt)
    y = pad
    for l, lw in zip(lines, widths):
        d.text(((W - lw) / 2, y), " ".join(l), font=f, fill=WHITE)
        y += lh
    first = d.textbbox(((W - widths[0]) / 2, pad), " ".join(lines[0]), font=f)
    cy = (first[1] + first[3]) / 2
    if sub_f:
        d.text(((W - sub_f.getlength(sub_t)) / 2, y + size * 0.1), sub_t, font=sub_f, fill=WHITE)
    img = _soft(txt, size, dark=0.45, blur=0.06)
    bb = img.getbbox() or (0, 0, W, H)
    img = img.crop(bb)
    path = os.path.join(OUT, f"cap_{idx:04d}.png")
    img.save(path)
    return {"file": path.replace("\\", "/"), "w": img.width, "h": img.height, "size": size, "cy": round(cy - bb[1], 1)}

FAB_TRACK = -0.03
def _fab_font(size):
    f = ImageFont.truetype(SERIF4, size)
    f.set_variation_by_name("Black")
    return f

def _fab_len(f, t):
    """Tracked width: letters pulled together by FAB_TRACK em, word spaces left at their own width."""
    n = sum(1 for a, b in zip(t, t[1:]) if a != " " and b != " ")
    return sum(f.getlength(ch) for ch in t) + FAB_TRACK * f.size * n

def _fab_draw(d, x, y, t, f, **kw):
    for k, ch in enumerate(t):
        d.text((x, y), ch, font=f, **kw)
        x += f.getlength(ch) + (FAB_TRACK * f.size if ch != " " and k + 1 < len(t) and t[k + 1] != " " else 0)

def render_fabian(text, idx, size=93, sub=None, maxw=880, key=None):
    toks = [t for t in " ".join(text.split("\n")).split() if t]
    if not toks:
        return None
    marked = [i for i, t in enumerate(toks) if "*" in t]
    clean = [t.replace("*", "") for t in toks]
    keyw = [clean[i] for i in marked] if marked else ([w for w in key.split()] if key else [])
    # a marked key at the END of the line comes off the serif line ("He is from / LEBANON"); anywhere else the serif
    # line keeps every word and the key is repeated below it
    if marked and marked[-1] == len(toks) - 1 and marked == list(range(marked[0], len(toks))) and marked[0] > 0:
        serif = clean[:marked[0]]
    else:
        serif = clean
    while True:
        f = _fab_font(size)
        lines = _wrap2(serif, lambda s: _fab_len(f, s), maxw)
        if lines or size <= 44:
            lines = lines or [serif]
            break
        size -= 3
    sw = max(2, round(size * 0.035))
    lh = round(size * 1.12)
    pad = round(size * 0.5)
    kt = " ".join(keyw).upper() if keyw else None
    ksz = round(size * 1.5)
    kf = None
    if kt:
        while True:
            kf = ImageFont.truetype(ANTON, ksz)
            if kf.getlength(kt) <= 1000 or ksz <= 60:
                break
            ksz -= 4
    sub_t = shape_sub(sub.strip()) if sub and sub.strip() else None
    sub_f = _sub_font(sub_t, size * 0.62, maxw, NIS_SUB_FONT) if sub_t else None
    widths = [_fab_len(f, " ".join(l)) for l in lines]
    W = int(max(widths + ([kf.getlength(kt)] if kf else []) + ([sub_f.getlength(sub_t)] if sub_f else []))) + pad * 2
    H = pad * 2 + lh * len(lines) + (round(ksz * 1.15) if kf else 0) + (round(size * 1.3) if sub_f else 0)
    txt = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(txt)
    y = pad
    for l, lw in zip(lines, widths):
        _fab_draw(d, (W - lw) / 2, y, " ".join(l), f, fill=WHITE, stroke_width=sw, stroke_fill=(0, 0, 0, 255))
        y += lh
    asc = f.getbbox("Hx")
    cy = pad + (asc[1] + f.getbbox("gp")[3]) / 2
    base_last = pad + lh * (len(lines) - 1) + f.getmetrics()[0]       # baseline of the last serif line
    yb = base_last
    if kf:
        kb = kf.getbbox(kt)
        ky = base_last + size * 0.40 - kb[1]               # his: 25 px of 720 from the serif baseline to the cap top
        d.text(((W - kf.getlength(kt)) / 2, ky), kt, font=kf, fill=FAB_GOLD)
        yb = ky + kb[3]
    if sub_f:
        sb = sub_f.getbbox(sub_t)
        # his: serif centre -> Arabic centre 117 px at 1920 (1.26x the face) with no key word; under a key word, ~0.3x
        sy = (cy + lh * (len(lines) - 1) + size * 1.26 - (sb[1] + sb[3]) / 2) if not kf else (yb + size * 0.3 - sb[1])
        d.text(((W - sub_f.getlength(sub_t)) / 2, sy), sub_t, font=sub_f, fill=FAB_SUBGOLD,
               stroke_width=max(1, round(sub_f.size * 0.05)), stroke_fill=(0, 0, 0, 160))
    img = _soft(txt, size, dark=0.55, blur=0.07)
    bb = img.getbbox() or (0, 0, W, H)
    img = img.crop(bb)
    path = os.path.join(OUT, f"cap_{idx:04d}.png")
    img.save(path)
    return {"file": path.replace("\\", "/"), "w": img.width, "h": img.height, "size": size, "cy": round(cy - bb[1], 1)}

# "titleword" - the opener title of his NVIDIA cut and the Nissim hook: a small lead-in line over a BIG Anton word.
#   NVIDIA: lead = Georgia Regular as typed ("What is this", "AND COME TO"), ~90 px; big = Anton caps, white #FBFBFB,
#           COUNTRY? cap 89 of 720 (Anton 154 at 1080), ISRAEL cap 129 (Anton 221); a HARD 3-D extrude down-right in
#           a warm tan (#8E7F58 sampled 4-6 px of 720 off the glyph edge, ~0.045 of the size) + a soft shadow.
#           Lead bottom -> big top 26-31 px of 720 (~42 at 1080). Centred.
#   Nissim: lead = Montserrat ExtraBold caps ("AS A"), big = Anton ("MUSLIM", ~0.63 W wide), a dark soft drop shadow
#           instead of the extrude, lead left-aligned to the big word.
# leadfont "serif" | "montserrat"; shadow "extrude" | "drop"; align "center" | "left". Returns "cy" = the big word's
# centre inside the PNG.
TW_WHITE = (0xFB, 0xFB, 0xFB, 255)
TW_TAN = (0x8E, 0x7F, 0x58, 255)
def render_titleword(big, lead, idx, size=154, leadsize=None, leadfont="serif", shadow="extrude", align="center",
                     color=None, maxw=980, squeeze=1.0):
    from PIL import ImageFilter
    bt = (big or "").strip().upper()
    if not bt:
        return None
    while True:
        fb = ImageFont.truetype(ANTON, size)
        if fb.getlength(bt) <= maxw or size <= 60:
            break
        size -= 4
    lt = (lead or "").strip()
    lsz = leadsize or (90 if leadfont == "serif" else round(size * 0.30))
    fl = None
    if lt:
        while True:
            fl = _mont(lsz, "ExtraBold") if leadfont == "montserrat" else ImageFont.truetype(GEORGIA, lsz)
            if fl.getlength(lt) <= maxw or lsz <= 24:
                break
            lsz -= 2
    depth = max(3, round(size * 0.045)) if shadow == "extrude" else 0
    pad = round(size * 0.3) + depth
    bb_b = fb.getbbox(bt)
    bw = bb_b[2] - bb_b[0]
    lb = fl.getbbox(lt) if fl else (0, 0, 0, 0)
    lw = lb[2] - lb[0]
    gap = round(size * 0.27) if leadfont == "serif" else round(size * 0.12)
    lh = (lb[3] - lb[1]) + gap if fl else 0
    W = max(bw, lw) + pad * 2
    H = pad * 2 + lh + (bb_b[3] - bb_b[1])
    txt = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ext = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d, de = ImageDraw.Draw(txt), ImageDraw.Draw(ext)
    bx = (W - bw) / 2 - bb_b[0] if align == "center" else pad - bb_b[0]
    by = pad + lh - bb_b[1]
    lx = (W - lw) / 2 - lb[0] if align == "center" else pad - lb[0]
    ly = pad - lb[1]
    fill = tuple(color) + (255,) if color else TW_WHITE
    if shadow == "extrude":
        ldep = max(2, round(lsz * 0.04))
        for k in range(depth, 0, -1):                     # hard extrude, back to front
            de.text((bx + k, by + k), bt, font=fb, fill=TW_TAN if k < depth else (0x3A, 0x32, 0x22, 255))
        if fl:
            for k in range(ldep, 0, -1):
                de.text((lx + k, ly + k), lt, font=fl, fill=TW_TAN)
    if fl:
        d.text((lx, ly), lt, font=fl, fill=fill)
    d.text((bx, by), bt, font=fb, fill=fill)
    both = Image.alpha_composite(ext, txt)
    if squeeze != 1.0:          # Nissim's MUSLIM: Anton's height at 0.82 of its width (0.63 W wide, cap 0.124 H)
        both = both.resize((max(1, round(W * squeeze)), H), Image.LANCZOS)
        W = both.width
        bx, lx = bx * squeeze, lx * squeeze
        d = ImageDraw.Draw(Image.new("RGBA", (1, 1)))
    img = _soft(both, size, dark=0.55 if shadow == "extrude" else 0.8, blur=0.06 if shadow == "extrude" else 0.05)
    bbig = ImageDraw.Draw(Image.new("RGBA", (1, 1))).textbbox((bx, by), bt, font=fb)
    crop = img.getbbox() or (0, 0, W, H)
    img = img.crop(crop)
    path = os.path.join(OUT, f"tw_{idx:04d}.png")
    img.save(path)
    return {"file": path.replace("\\", "/"), "w": img.width, "h": img.height, "size": size,
            "cy": round((bbig[1] + bbig[3]) / 2 - crop[1], 1)}

# ============================================================ STYLE "md"
# Tal 2026-12-20, the MD Motivator kindness reels (DIbgjrNObxf "copy the captions"; formats/pov-kindness-md.md):
# sentence case with punctuation, a condensed bold grotesk (Arial Narrow Bold matched his "Would you rather have /
# a $1000 dollars cash?" side by side), WHITE with a thin dark outline and a soft shadow, one line up to ~24
# characters, else two balanced lines. YELLOW (250,200,10, sampled) for the hook question, the message voice-over and
# *stage notes*. Measured: "Would you rather have" spans 56% of the frame = Arial Narrow Bold ~69 px at 1080.
MD_FONT = "C:/Windows/Fonts/ARIALNB.TTF"
MD_YELLOW = (250, 200, 10)

def render_md(text, idx, size=70, yellow=False):
    from PIL import ImageFilter
    words = [w for w in re.split(r"\s+", " ".join(text.split("\n")).strip()) if w]
    if not words:
        return None
    f = ImageFont.truetype(MD_FONT, size)
    sp = f.getlength(" ")
    L = lambda ws: sum(f.getlength(w) for w in ws) + sp * (len(ws) - 1)
    if len(" ".join(words)) <= 24 or len(words) == 1:
        lines = [words]
    else:
        k = min(range(1, len(words)), key=lambda k: max(L(words[:k]), L(words[k:])) - (6 if re.search(r"[,.!?]$", words[k - 1]) else 0))
        lines = [words[:k], words[k:]]
    while max(L(l) for l in lines) > 940 and size > 44:
        size -= 4; f = ImageFont.truetype(MD_FONT, size); sp = f.getlength(" ")
    lh = round(size * 1.12); pad = round(size * 0.4); stroke = max(3, round(size * 0.05))
    W = int(max(L(l) for l in lines)) + pad * 2; H = lh * len(lines) + pad * 2
    txt = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(txt)
    col = MD_YELLOW + (255,) if yellow else (255, 255, 255, 255)
    y = pad
    for ln in lines:
        s = " ".join(ln); x = (W - f.getlength(s)) / 2
        d.text((x, y), s, font=f, fill=col, stroke_width=stroke, stroke_fill=(20, 20, 20, 255))
        y += lh
    a = txt.getchannel("A")
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); sh.putalpha(a.point(lambda v: int(v * 0.6)))
    soft = Image.new("RGBA", (W, H), (0, 0, 0, 0)); soft.alpha_composite(sh, (0, max(2, round(size * 0.05))))
    soft = soft.filter(ImageFilter.GaussianBlur(max(2, size * 0.05)))
    img = Image.alpha_composite(soft, txt)
    img = img.crop(img.getbbox() or (0, 0, W, H))
    path = os.path.join(OUT, f"cap_{idx:04d}.png"); img.save(path)
    return {"file": path.replace("\\", "/"), "w": img.width, "h": img.height, "size": size}

def main():
    os.makedirs(OUT, exist_ok=True)
    items = json.loads(sys.stdin.buffer.read().decode("utf-8"))   # never the console codepage: Arabic arrived as mojibake
    res = []
    for i, it in enumerate(items):
        if isinstance(it, dict) and it.get("style") == "karaoke":
            res.append(render_karaoke(it["text"], it.get("key", -1), i, it.get("color"), it.get("case", "upper"),
                                      it.get("italic", False), it.get("outline", False), it.get("sub"), it.get("font")))
            continue
        if isinstance(it, dict) and it.get("style") == "povsub":
            res.append(render_povsub(it["text"], i, it.get("size", 46)))
            continue
        if isinstance(it, dict) and it.get("style") == "icon":
            res.append(render_icon(it["icon"], i, it.get("size", 400)))
            continue
        if isinstance(it, dict) and it.get("style") == "photo":
            res.append(render_photo(it["photo"], it.get("label"), it.get("note"), it.get("credit"), i, it.get("bw", True)))
            continue
        if isinstance(it, dict) and it.get("style") == "pill":
            res.append(render_pill(it["text"], i, it.get("size", 64)))
            continue
        if isinstance(it, dict) and it.get("style") == "pop":
            res.append(render_pop(it.get("big", ""), it.get("lead"), i, it.get("size", 78), it.get("number"), it.get("color")))
            continue
        if isinstance(it, dict) and it.get("style") in ("nissim", "fabian", "nvidia"):      # 2026-12-05, see above
            fn = {"nissim": render_nissim, "fabian": render_fabian, "nvidia": render_nvidia}[it["style"]]
            kw = {"key": it.get("key")} if it["style"] == "fabian" else {}
            res.append(fn(it["text"], i, it.get("size") or {"nissim": 64, "fabian": 93, "nvidia": 48}[it["style"]],
                          it.get("sub"), it.get("maxw") or {"nissim": 900, "fabian": 880, "nvidia": 760}[it["style"]], **kw))
            continue
        if isinstance(it, dict) and it.get("style") == "titleword":
            res.append(render_titleword(it.get("big", ""), it.get("lead"), i, it.get("size", 154), it.get("leadSize"),
                                        it.get("leadFont", "serif"), it.get("shadow", "extrude"), it.get("align", "center"),
                                        it.get("color"), 980, it.get("squeeze", 1.0)))
            continue
        if isinstance(it, dict) and it.get("style") == "dose":
            res.append(render_dose(it["text"], i, it.get("size", 84), it.get("track")))
            continue
        if isinstance(it, dict) and it.get("style") == "md":
            res.append(render_md(it["text"], i, it.get("size", 70), it.get("yellow", False)))
            continue
        if isinstance(it, dict) and it.get("style") == "classic":
            res.append(render_classic(it["text"], i, it.get("color"), it.get("caps", False)))
            continue
        if isinstance(it, dict) and it.get("style") == "nas":
            # sentence case preserved - see the "nas" block above
            res.append(render_nas(it["text"], it.get("key"), i))
            continue
        text = (it["text"] if isinstance(it, dict) else str(it))
        if not (isinstance(it, dict) and it.get("keepcase")):      # homeless-hangout 2026-10-11: sentence-case look
            text = text.upper()
        words = [w for w in re.split(r"\s+", text.strip()) if w]
        # White by default. Gold only on explicit request — see the header.
        key = it.get("key_index") if isinstance(it, dict) else None
        if key is None:
            key = pick_key(words) if (isinstance(it, dict)
                                      and it.get("emphasis")) else -1
        res.append(render(text, key, i, it.get("style") if isinstance(it, dict) else None,
                          it.get("sub") if isinstance(it, dict) else None))
    print(json.dumps(res))

if __name__ == "__main__":
    main()
