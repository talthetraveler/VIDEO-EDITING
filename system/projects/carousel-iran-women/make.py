# make.py - Iran women contrast carousel (Tal / Montana Tucker / The Social Accords, 2026-12-08)
# One slide = 1080x1440 (IG 3:4, same as the Afghanistan post). Top half: Montana, full colour, her light line in quotes.
# Bottom half: a real Iranian woman, black-and-white, her NAME, AGE and one sentence of what happened to her.
# usage: python make.py slides.json out_dir
import json, sys, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps, ImageEnhance

W, H, HALF = 1080, 1440, 720
F = "C:/Users/taldo/Downloads/videos to edit/system/assets-fonts/"
QUOTE = ImageFont.truetype("C:/Windows/Fonts/georgiai.ttf", 50)
NAME = ImageFont.truetype(F + "Montserrat.ttf", 34)
try:
    NAME.set_variation_by_name("Bold")
except Exception:
    pass
SENT = ImageFont.truetype("C:/Windows/Fonts/georgia.ttf", 40)
GOLD = (250, 204, 39)


def cover(path, fx=0.5, fy=0.4, zoom=1.0):
    """Crop path to 1080x720 around focus (fx, fy) in 0..1 of the source."""
    im = trim(ImageOps.exif_transpose(Image.open(path)).convert("RGB"))
    s = max(W / im.width, HALF / im.height) * zoom
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    x = min(max(round(im.width * fx - W / 2), 0), im.width - W)
    y = min(max(round(im.height * fy - HALF / 2), 0), im.height - HALF)
    return im.crop((x, y, x + W, y + HALF))


def pop(im):
    """Montana's half: warm, saturated, bright - the life the other half is denied."""
    im = ImageEnhance.Color(im).enhance(1.38)
    im = ImageEnhance.Brightness(im).enhance(1.08)
    im = ImageEnhance.Contrast(im).enhance(1.06)
    r, g, b = im.split()
    r = r.point(lambda v: min(255, int(v * 1.05)))
    b = b.point(lambda v: int(v * 0.94))
    return Image.merge("RGB", (r, g, b))


def noir(im):
    """the Iran half: hard black-and-white, darker, a vignette and fine grain - as far from the top half as possible."""
    import random
    g = ImageOps.grayscale(im)
    g = ImageEnhance.Contrast(g).enhance(1.45)
    g = ImageEnhance.Brightness(g).enhance(0.8)
    w, h = g.size
    vig = Image.radial_gradient("L").resize((w, h))
    vig = vig.point(lambda v: int(255 - min(255, max(0, (v - 90) * 1.6)) * 0.55))
    g = Image.composite(g, Image.new("L", (w, h), 0), vig)
    rnd = random.Random(7)
    noise = Image.effect_noise((w, h), 22)
    g = Image.blend(g, noise, 0.06)
    return g.convert("RGB")


def trim(im):
    """cut flat white margins (some news images are pasted on white)."""
    g = ImageOps.grayscale(im).point(lambda v: 255 if v < 245 else 0)
    bb = g.getbbox()
    return im.crop(bb) if bb and (bb[2] - bb[0]) * (bb[3] - bb[1]) < im.width * im.height * 0.97 else im


def fit(path, fy=0.5, maxs=1.6):
    """small or odd-shaped photo: the whole picture, sharp, centred over a blurred, darkened copy of itself (no upscale blur)."""
    im = trim(ImageOps.exif_transpose(Image.open(path)).convert("RGB"))
    bg = cover(path, .5, fy).filter(ImageFilter.GaussianBlur(28))
    bg = ImageEnhance.Brightness(bg).enhance(0.55)
    s = min(W / im.width, HALF / im.height, maxs)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    bg.paste(im, ((W - im.width) // 2, (HALF - im.height) // 2))
    return bg


def card(c, out):
    """closing card: dark protest photo, gold header box, the list, gold closing box, logo."""
    bg = cover(c["img"], c.get("fx", .5), c.get("fy", .5)).resize((W, H), Image.LANCZOS) if False else None
    im = ImageOps.exif_transpose(Image.open(c["img"])).convert("RGB")
    s = max(W / im.width, H / im.height)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    x = (im.width - W) // 2
    y = (im.height - H) // 2
    im = ImageOps.grayscale(im.crop((x, y, x + W, y + H))).convert("RGB")
    canvas = ImageEnhance.Brightness(im.filter(ImageFilter.GaussianBlur(6))).enhance(0.24)
    d = ImageDraw.Draw(canvas)
    big = ImageFont.truetype(F + "Montserrat.ttf", 64)
    mid = ImageFont.truetype(F + "Montserrat.ttf", 52)
    li = ImageFont.truetype(F + "Montserrat.ttf", 40)
    for f_ in (big, mid, li):
        try:
            f_.set_variation_by_name("Bold")
        except Exception:
            pass
    y = 120
    text_c(d, [c["title"]], big, y, (255, 255, 255), 80)
    y += 96
    hw = d.textlength(c["box"], font=mid) + 60
    d.rectangle(((W - hw) / 2, y, (W + hw) / 2, y + 84), fill=GOLD)
    d.text(((W - hw) / 2 + 30, y + 14), c["box"], font=mid, fill=(0, 0, 0))
    y += 140
    for it in c["items"]:
        for k, ln in enumerate(wrap(d, it, li, 860)):
            if k == 0:
                d.ellipse((96, y + 16, 112, y + 32), fill=GOLD)
            d.text((140, y), ln, font=li, fill=(255, 255, 255))
            y += 52
        y += 14
    y += 30
    cl = wrap(d, c["close"], mid, 880)
    bh = len(cl) * 66 + 40
    d.rectangle((60, y, W - 60, y + bh), fill=GOLD)
    text_c(d, cl, mid, y + 20, (0, 0, 0), 66, shadow=False)
    if c.get("logo"):
        lg = Image.open(c["logo"]).convert("RGBA")
        lw = 220
        lg = lg.resize((lw, round(lg.height * lw / lg.width)), Image.LANCZOS)
        canvas.paste(lg, ((W - lw) // 2, H - lg.height - 40), lg)
    canvas.save(out, quality=95)


def wrap(d, text, font, maxw):
    """greedy line count, then narrow the width until the line count would grow - balanced lines, no orphan word."""
    text = text.replace("'", "’")
    n = len(_greedy(d, text, font, maxw))
    w = maxw
    while w > 300 and len(_greedy(d, text, font, w - 10)) == n:
        w -= 10
    return _greedy(d, text, font, w)


def _greedy(d, text, font, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= maxw:
            cur = t
        else:
            lines.append(cur)
            cur = w
    lines.append(cur)
    return lines


def shade(img, y0, y1, a=170):
    """darken a band so text reads (soft vertical gradient)."""
    band = Image.new("L", (1, y1 - y0))
    n = y1 - y0
    for i in range(n):
        t = 1 - abs(i - n / 2) / (n / 2)
        band.putpixel((0, i), int(a * min(1, t * 1.6)))
    band = band.resize((W, n))
    black = Image.new("RGB", (W, n), (0, 0, 0))
    img.paste(black, (0, y0), band)


def grad(img, y0, y1, a):
    """transparent at y0 -> a at y1 (darkens towards the seam, no hard edge)."""
    n = y1 - y0
    band = Image.new("L", (1, n))
    for i in range(n):
        band.putpixel((0, i), int(a * (i / n) ** 1.4))
    img.paste(Image.new("RGB", (W, n), (0, 0, 0)), (0, y0), band.resize((W, n)))


def text_c(d, lines, font, y, fill, lh, shadow=True):
    for ln in lines:
        w = d.textlength(ln, font=font)
        x = (W - w) / 2
        if shadow:
            d.text((x + 2, y + 3), ln, font=font, fill=(0, 0, 0))
        d.text((x, y), ln, font=font, fill=fill)
        y += lh
    return y


def slide(s, out):
    canvas = Image.new("RGB", (W, H), "black")
    t = s["top"]
    top = fit(t["img"], t.get("fy", .5)) if t.get("fit") else cover(t["img"], t.get("fx", .5), t.get("fy", .4), t.get("zoom", 1))
    top = pop(top)
    canvas.paste(top, (0, 0))
    b = s["bottom"]
    bot = fit(b["img"], b.get("fy", .5), b.get("maxs", 1.6)) if b.get("fit") else cover(b["img"], b.get("fx", .5), b.get("fy", .4), b.get("zoom", 1))
    if b.get("bw", True):
        bot = noir(bot)
    canvas.paste(bot, (0, HALF))
    d = ImageDraw.Draw(canvas)
    d.rectangle((0, HALF - 3, W, HALF + 3), fill=GOLD)
    # top: her line, centred in the lower part of the top half
    q = wrap(d, ("“" + t["text"] + "”") if t.get("quote", True) else t["text"], QUOTE, 900)
    if t.get("tpos") == "top":
        qy = 70
        g = Image.new("L", (1, 260))
        for i in range(260):
            g.putpixel((0, i), int(185 * (1 - i / 260) ** 1.4))
        canvas.paste(Image.new("RGB", (W, 260), (0, 0, 0)), (0, 0), g.resize((W, 260)))
    else:
        qy = t.get("ty", HALF - 70 - len(q) * 62)
        grad(canvas, qy - 150, HALF, 175)
    d = ImageDraw.Draw(canvas)
    text_c(d, q, QUOTE, qy, (255, 255, 255), 62)
    # bottom: name + one sentence, low in the bottom half
    sl = wrap(d, b["text"], SENT, 940)
    blockh = 50 + len(sl) * 52
    by = H - 70 - blockh
    grad(canvas, by - 200, H, 225)
    d = ImageDraw.Draw(canvas)
    text_c(d, [b["name"].upper()], NAME, by, GOLD, 50)
    text_c(d, sl, SENT, by + 54, (255, 255, 255), 52)
    if b.get("credit"):
        cf = ImageFont.truetype(F + "Montserrat.ttf", 16)
        d.text((W - 16 - d.textlength(b["credit"], font=cf), H - 26), b["credit"], font=cf, fill=(170, 170, 170))
    if t.get("credit"):
        cf = ImageFont.truetype(F + "Montserrat.ttf", 16)
        d.text((W - 16 - d.textlength(t["credit"], font=cf), HALF - 26), t["credit"], font=cf, fill=(220, 220, 220))
    if s.get("kicker"):
        g = Image.new("L", (1, 200))
        for k in range(200):
            g.putpixel((0, k), int(200 * (1 - k / 200) ** 1.3))
        canvas.paste(Image.new("RGB", (W, 200), (0, 0, 0)), (0, 0), g.resize((W, 200)))
        d = ImageDraw.Draw(canvas)
        kf = bold(F + "Montserrat.ttf", s.get("ksize", 38))
        text_c(d, wrap(d, s["kicker"], kf, 960), kf, 40, GOLD, 48)
    canvas.save(out, quality=95)


def bold(path, size):
    f = ImageFont.truetype(path, size)
    try:
        f.set_variation_by_name("Bold")
    except Exception:
        pass
    return f


def cover_slide(c, out):
    """Tal's opening image (already has its words): whole, sharp, on a blurred darkened copy of itself."""
    im = ImageOps.exif_transpose(Image.open(c["img"])).convert("RGB")
    bg = im.resize((W, round(im.height * W / im.width)), Image.LANCZOS)
    y = (bg.height - H) // 2
    bg = bg.crop((0, max(0, y), W, max(0, y) + H)) if bg.height >= H else bg.resize((W, H))
    bg = ImageEnhance.Brightness(bg.filter(ImageFilter.GaussianBlur(30))).enhance(0.45)
    s = H / im.height
    im = im.resize((round(im.width * s), H), Image.LANCZOS)
    bg.paste(im, ((W - im.width) // 2, 0))
    bg.save(out, quality=95)


def solo(o, out):
    """one full slide: Montana (colour) or an Iranian woman (noir), with one line - the swipe-contrast format."""
    im = ImageOps.exif_transpose(Image.open(o["img"])).convert("RGB")
    im = trim(im)
    s = max(W / im.width, H / im.height)
    if o.get("fit") or s > 1.7:
        bg = im.resize((W, H), Image.LANCZOS).filter(ImageFilter.GaussianBlur(30))
        bg = ImageEnhance.Brightness(bg).enhance(0.5)
        s2 = min(W / im.width, H / im.height, 1.7)
        fg = im.resize((round(im.width * s2), round(im.height * s2)), Image.LANCZOS)
        bg.paste(fg, ((W - fg.width) // 2, (H - fg.height) // 2))
        im = bg
    else:
        im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
        x = min(max(round(im.width * o.get("fx", .5) - W / 2), 0), im.width - W)
        y = min(max(round(im.height * o.get("fy", .4) - H / 2), 0), im.height - H)
        im = im.crop((x, y, x + W, y + H))
    if o.get("noir"):
        im = noir(im)
    else:
        im = pop(im)
    d = ImageDraw.Draw(im)
    if o.get("name"):
        sl = wrap(d, o["text"], SENT, 940)
        by = H - 90 - (50 + len(sl) * 52)
        grad(im, by - 260, H, 235)
        d = ImageDraw.Draw(im)
        text_c(d, [o["name"].upper()], NAME, by, GOLD, 50)
        text_c(d, sl, SENT, by + 54, (255, 255, 255), 52)
    else:
        q = wrap(d, "“" + o["text"] + "”", QUOTE, 900)
        qy = H - 110 - len(q) * 62
        grad(im, qy - 220, H, 190)
        d = ImageDraw.Draw(im)
        text_c(d, q, QUOTE, qy, (255, 255, 255), 62)
    im.save(out, quality=95)


def words(o, out):
    im = trim(ImageOps.exif_transpose(Image.open(o["img"])).convert("RGB"))
    s = max(W / im.width, H / im.height)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    x = min(max(round(im.width * o.get("fx", .5) - W / 2), 0), im.width - W)
    y = min(max(round(im.height * o.get("fy", .5) - H / 2), 0), im.height - H)
    im = noir(im.crop((x, y, x + W, y + H)))
    im = ImageEnhance.Brightness(im).enhance(o.get("dark", 0.62))
    d = ImageDraw.Draw(im)
    fnt = ImageFont.truetype("C:/Windows/Fonts/georgiab.ttf", o.get("size", 72))
    for txt, yy in o["lines"]:
        ls = wrap(d, txt, fnt, 900)
        text_c(d, ls, fnt, yy, (255, 255, 255), round(o.get("size", 72) * 1.2))
    if o.get("logo"):
        lg = Image.open(o["logo"]).convert("RGBA")
        lw = o.get("logow", 720)
        lg = lg.resize((lw, round(lg.height * lw / lg.width)), Image.LANCZOS)
        im.paste(lg, ((W - lw) // 2, o.get("logoy", 520)), lg)
    if o.get("call"):
        call = bold(F + "Montserrat.ttf", 44)
        cl = wrap(d, o["call"], call, 880)
        y0 = o.get("cally", 1200)
        bh = len(cl) * 58 + 40
        d.rectangle((70, y0, W - 70, y0 + bh), fill=GOLD)
        text_c(d, cl, call, y0 + 20, (0, 0, 0), 58, shadow=False)
    im.save(out, quality=95)


def grid(g, out):
    """'Remember their names': B&W faces in a grid, each with her name and what was done to her."""
    canvas = Image.new("RGB", (W, H), (12, 12, 12))
    d = ImageDraw.Draw(canvas)
    head = bold(F + "Montserrat.ttf", 60)
    text_c(d, [g["title"]], head, 52, (255, 255, 255), 70, shadow=False)
    cols = g.get("cols", 3)
    rows = (len(g["tiles"]) + cols - 1) // cols
    top, gap = 150, 14
    tw = (W - 2 * 40 - (cols - 1) * gap) // cols
    th = (H - top - 40 - (rows - 1) * gap) // rows
    nm = bold(F + "Montserrat.ttf", 23)
    fate = ImageFont.truetype("C:/Windows/Fonts/georgiai.ttf", 24)
    for i, t in enumerate(g["tiles"]):
        x = 40 + (i % cols) * (tw + gap)
        y = top + (i // cols) * (th + gap)
        im = trim(ImageOps.exif_transpose(Image.open(t["img"])).convert("RGB"))
        ph = th - 76
        s = max(tw / im.width, ph / im.height)
        im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
        cx = min(max(round(im.width * t.get("fx", .5) - tw / 2), 0), im.width - tw)
        cy = min(max(round(im.height * t.get("fy", .3) - ph / 2), 0), im.height - ph)
        im = ImageOps.grayscale(im.crop((cx, cy, cx + tw, cy + ph))).convert("RGB")
        canvas.paste(im, (x, y))
        d.text((x + 2, y + ph + 8), t["name"].upper(), font=nm, fill=GOLD)
        d.text((x + 2, y + ph + 40), t["fate"], font=fate, fill=(235, 235, 235))
    canvas.save(out, quality=95)


def message(m, out):
    """closing: Montana's message over the group photo (top), her words + the call, logo."""
    canvas = Image.new("RGB", (W, H), (10, 10, 10))
    im = trim(ImageOps.exif_transpose(Image.open(m["img"])).convert("RGB"))
    ph = 760
    s = max(W / im.width, ph / im.height)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    cx = min(max(round(im.width * m.get("fx", .5) - W / 2), 0), im.width - W)
    cy = min(max(round(im.height * m.get("fy", .4) - ph / 2), 0), im.height - ph)
    canvas.paste(im.crop((cx, cy, cx + W, cy + ph)), (0, 0))
    grad(canvas, ph - 260, ph, 255)
    d = ImageDraw.Draw(canvas)
    big = ImageFont.truetype("C:/Windows/Fonts/georgiai.ttf", 54)
    y = ph - 40
    for para in m["lines"]:
        ls = wrap(d, para, big, 940)
        y = text_c(d, ls, big, y, (255, 255, 255), 66) + 8
    y += 44
    call = bold(F + "Montserrat.ttf", 40)
    cl = [l for part in m["call"].split("\n") for l in wrap(d, part, call, 900)]  # "\n" in the spec = forced line break
    bh = len(cl) * 54 + 36
    d.rectangle((60, y, W - 60, y + bh), fill=GOLD)
    text_c(d, cl, call, y + 18, (0, 0, 0), 54, shadow=False)
    if m.get("logo"):
        lg = Image.open(m["logo"]).convert("RGBA")
        lg = lg.crop(lg.getbbox())
        if m.get("logofit"):  # fill the space under the gold box
            top, bot = y + bh + 24, H - 24
            s = min((bot - top) / lg.height, m.get("logomaxw", 560) / lg.width)
            lg = lg.resize((round(lg.width * s), round(lg.height * s)), Image.LANCZOS)
            canvas.paste(lg, ((W - lg.width) // 2, top + (bot - top - lg.height) // 2), lg)
        else:
            lw = 200
            lg = lg.resize((lw, round(lg.height * lw / lg.width)), Image.LANCZOS)
            canvas.paste(lg, ((W - lw) // 2, H - lg.height - 36), lg)
    canvas.save(out, quality=95)


def namelist(n, out):
    """A long memorial list of names in two columns, ending on a gold line."""
    canvas = Image.new("RGB", (W, H), (12, 12, 12))
    if n.get("img"):
        bg = cover(n["img"], n.get("fx", .5), n.get("fy", .5))
        bg = noir(bg.resize((W, H)) if bg.size != (W, H) else bg)
        canvas = ImageEnhance.Brightness(bg).enhance(n.get("dark", 0.18))
    d = ImageDraw.Draw(canvas)
    head = bold(F + "Montserrat.ttf", 60)
    text_c(d, [n["title"]], head, 60, (255, 255, 255), 70, shadow=False)
    nf = bold(F + "Montserrat.ttf", n.get("size", 30))
    af = ImageFont.truetype("C:/Windows/Fonts/georgiai.ttf", n.get("size", 30) - 4)
    names = n["names"]
    half = (len(names) + 1) // 2
    lh = n.get("lh", 64)
    y0 = n.get("y0", 190)
    for c, col in enumerate((names[:half], names[half:])):
        x = 70 + c * (W - 140) // 2
        for k, (nm, age) in enumerate(col):
            y = y0 + k * lh
            d.text((x, y), nm.upper(), font=nf, fill=GOLD if n.get("gold") else (255, 255, 255))
            if age:
                d.text((x + d.textlength(nm.upper(), font=nf) + 12, y + 3), age, font=af, fill=(170, 170, 170))
    end = ImageFont.truetype("C:/Windows/Fonts/georgiai.ttf", 56)
    text_c(d, [n["end"]], end, H - 150, GOLD, 64)
    canvas.save(out, quality=95)


def faces(g, out):
    """Remember their names: every face in one slide, name on the photo, one closing line."""
    canvas = Image.new("RGB", (W, H), (12, 12, 12))
    d = ImageDraw.Draw(canvas)
    head = bold(F + "Montserrat.ttf", 58)
    text_c(d, [g["title"]], head, 40, (255, 255, 255), 66, shadow=False)
    cols = g.get("cols", 6)
    rows = (len(g["tiles"]) + cols - 1) // cols
    top, bottom, gap, side = 130, 120, 8, 30
    tw = (W - 2 * side - (cols - 1) * gap) // cols
    th = (H - top - bottom - (rows - 1) * gap) // rows
    nf = bold(F + "Montserrat.ttf", g.get("nsize", 17))
    for i, t in enumerate(g["tiles"]):
        x = side + (i % cols) * (tw + gap)
        last = len(g["tiles"]) % cols
        if g.get("center_last") and last and i >= len(g["tiles"]) - last:
            x += (cols - last) * (tw + gap) // 2   # short last row sits centred, no hole
        y = top + (i // cols) * (th + gap)
        im = trim(ImageOps.exif_transpose(Image.open(t["img"])).convert("RGB"))
        s = max(tw / im.width, th / im.height) * t.get("zoom", 1)
        im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
        cx = min(max(round(im.width * t.get("fx", .5) - tw / 2), 0), im.width - tw)
        cy = min(max(round(im.height * t.get("fy", .3) - th / 2), 0), im.height - th)
        tile = ImageOps.grayscale(im.crop((cx, cy, cx + tw, cy + th))).convert("RGB")
        g2 = Image.new("L", (1, 90))
        for k in range(90):
            g2.putpixel((0, k), int(235 * (k / 90) ** 1.2))
        tile.paste(Image.new("RGB", (tw, 90), (0, 0, 0)), (0, th - 90), g2.resize((tw, 90)))
        canvas.paste(tile, (x, y))
        lines = wrap(d, t["name"].upper(), nf, tw - 10)
        for k, ln in enumerate(lines):
            yy = y + th - 12 - (len(lines) - k) * 21
            d.text((x + (tw - d.textlength(ln, font=nf)) / 2, yy), ln, font=nf, fill=GOLD)
    end = ImageFont.truetype("C:/Windows/Fonts/georgiai.ttf", 54)
    text_c(d, [g["end"]], end, H - 95, GOLD, 60)
    canvas.save(out, quality=95)


def timeline(o, out):
    """what happened: a protest photo on top, the title, then dated lines down a gold rule."""
    canvas = Image.new("RGB", (W, H), (10, 10, 10))
    ph = o.get("ph", 640)
    im = ImageOps.exif_transpose(Image.open(o["img"])).convert("RGB")
    s = max(W / im.width, ph / im.height) * o.get("zoom", 1)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    x = min(max(round(im.width * o.get("fx", .5) - W / 2), 0), im.width - W)
    y = min(max(round(im.height * o.get("fy", .5) - ph / 2), 0), im.height - ph)
    g = ImageOps.autocontrast(ImageOps.grayscale(im.crop((x, y, x + W, y + ph))), cutoff=(1, 1))
    canvas.paste(ImageEnhance.Brightness(g).enhance(o.get("bright", 0.95)).convert("RGB"), (0, 0))
    grad(canvas, ph - 330, ph, 255)
    d = ImageDraw.Draw(canvas)
    text_c(d, [o["title"]], bold(F + "Montserrat.ttf", 72), ph - 110, (255, 255, 255), 80)
    if o.get("credit"):
        d.text((26, 23), o["credit"], font=bold(F + "Montserrat.ttf", 20), fill=(0, 0, 0))
        d.text((24, 21), o["credit"], font=bold(F + "Montserrat.ttf", 20), fill=(235, 235, 235))
    df, y, dots = bold(F + "Montserrat.ttf", 34), ph + 24, []
    for date, txt in o["items"]:
        dots.append(y + 21)
        d.text((130, y), date.upper(), font=df, fill=GOLD)
        y += 46
        for ln in wrap(d, txt, SENT, 880):
            d.text((130, y), ln, font=SENT, fill=(255, 255, 255))
            y += 50
        y += o.get("gap", 24)
    d.rectangle((79, dots[0], 82, dots[-1]), fill=GOLD)
    for yy in dots:
        d.ellipse((69, yy - 11, 92, yy + 12), fill=GOLD)
    print("  timeline text ends at", y, "of", H)
    canvas.save(out, quality=95)


def numbers(o, out):
    """what it cost: big gold figures on black, each with one plain line, the source at the bottom."""
    canvas = Image.new("RGB", (W, H), (12, 12, 12))
    d = ImageDraw.Draw(canvas)
    text_c(d, [o["title"]], bold(F + "Montserrat.ttf", 60), 90, (255, 255, 255), 70, shadow=False)
    lab, y = ImageFont.truetype("C:/Windows/Fonts/georgia.ttf", 48), o.get("y0", 250)
    for n, txt in o["items"]:
        text_c(d, [n], bold(F + "Montserrat.ttf", o.get("size", 170)), y, GOLD, 190, shadow=False)
        text_c(d, [txt], lab, y + 200, (255, 255, 255), 56, shadow=False)
        y += o.get("step", 310)
    it = ImageFont.truetype("C:/Windows/Fonts/georgiai.ttf", 40)
    y = text_c(d, wrap(d, o["note"], it, 900), it, H - 190, (225, 225, 225), 50, shadow=False)
    text_c(d, [o["source"]], bold(F + "Montserrat.ttf", 22), H - 66, (175, 175, 175), 26, shadow=False)
    canvas.save(out, quality=95)


def still(o, out):
    """what is still happening: a title, one big gold line, then gold-headed facts, sources at the bottom."""
    canvas = Image.new("RGB", (W, H), (12, 12, 12))
    d = ImageDraw.Draw(canvas)
    text_c(d, [o["title"]], bold(F + "Montserrat.ttf", 50), 84, (255, 255, 255), 60, shadow=False)
    size = 150
    while d.textlength(o["big"], font=bold(F + "Montserrat.ttf", size)) > W - 120:
        size -= 2
    text_c(d, [o["big"]], bold(F + "Montserrat.ttf", size), 196, GOLD, size, shadow=False)
    lab = ImageFont.truetype("C:/Windows/Fonts/georgia.ttf", 46)
    text_c(d, wrap(d, o["under"], lab, 940), lab, 196 + round(size * 1.35), (255, 255, 255), 56, shadow=False)
    y, body = o.get("y0", 480), ImageFont.truetype("C:/Windows/Fonts/georgia.ttf", 42)
    for head, txt in o["items"]:
        d.rectangle((76, y + 6, 82, y + 44 + 52 * len(wrap(d, txt, body, 860))), fill=GOLD)
        d.text((112, y), head.upper(), font=bold(F + "Montserrat.ttf", 32), fill=GOLD)
        y += 46
        for ln in wrap(d, txt, body, 860):
            d.text((112, y), ln, font=body, fill=(255, 255, 255))
            y += 52
        y += o.get("gap", 40)
    print("  still text ends at", y - o.get("gap", 40), "of", H - 66)
    text_c(d, [o["source"]], bold(F + "Montserrat.ttf", 22), H - 66, (175, 175, 175), 26, shadow=False)
    canvas.save(out, quality=95)


if __name__ == "__main__":
    spec = json.load(open(sys.argv[1], encoding="utf-8"))
    os.makedirs(sys.argv[2], exist_ok=True)
    for i, s in enumerate(spec["slides"], 1):
        o = os.path.join(sys.argv[2], f"slide{i:02d}.jpg")
        if s.get("words"):
            words(s["words"], o)
        elif s.get("cover"):
            cover_slide(s["cover"], o)
        elif s.get("solo"):
            solo(s["solo"], o)
        elif s.get("card"):
            card(s["card"], o)
        elif s.get("faces"):
            faces(s["faces"], o)
        elif s.get("namelist"):
            namelist(s["namelist"], o)
        elif s.get("grid"):
            grid(s["grid"], o)
        elif s.get("timeline"):
            timeline(s["timeline"], o)
        elif s.get("numbers"):
            numbers(s["numbers"], o)
        elif s.get("still"):
            still(s["still"], o)
        elif s.get("message"):
            message(s["message"], o)
        else:
            slide(s, o)
        print("slide", i)
