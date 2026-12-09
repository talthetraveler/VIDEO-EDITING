"""retroscreen.py - a period computer screen as proof: a 90s text-editor window that pops up and TYPES a line on the spoken
word times, then a drag-selection; or a period BROWSER page with a phrase selected and a hard punch-in. UI animates on
twos (old-computer feel), optional CRT finish (6 px stripes, 2 px colour split, bottom gradient). Captions go OFF over it.
1080x1920 30 fps H.264 yuv420p (tv, bt709).

Measured from @usvchq DgS9LxSiwSI (Palmer Luckey): the window grows from a small box over ~5 frames, each word types on its
spoken onset with an underscore cursor, the misconception word gets a blue drag-selection with a hand cursor; IE + an
encyclopedia page on a desktop, hard punch-in so the page fills the frame, "approximately $2 billion" selected blue.
Generic look-alike chrome drawn in code (no OS artwork, no site logos); title and URL are whatever you pass.

  PYTHONUTF8=1 python fx/retroscreen.py spec.json OUT.mp4 [--key value ...]

EDITOR   {"mode": "editor", "dur": 2.4, "bg": "photo.jpg" | "clip.mp4" | "desktop" | "#hex", "bg_start": 0,
          "title": "Untitled - Notes", "text": "I chose it because I'm a fashionista or something",
          "times": [0.30, 0.42, 0.55, 0.80, 0.95, 1.05, 1.40, 1.55],          # one onset per word (words.json), else "cps"
          "select": {"text": "fashionista", "t": 1.75, "frames": 8}, "win_w": 0.50, "x": 0.5, "y": 0.52,
          "font_size": 70, "pop_t": 0.1, "punch": {"t": 1.6, "z": 1.35}, "twos": true, "crt": true}
BROWSER  {"mode": "browser", "dur": 2.6, "bg": "desktop", "url": "http://www.encyclopedia.example/wiki/Oculus_deal",
          "win_title": "Oculus deal - Encyclopedia", "page_title": "Facebook acquisition of Oculus VR",
          "subtitle": "From the free encyclopedia",
          "body": "The [Facebook] acquisition of Oculus VR was announced in March 2014. [Facebook] agreed to acquire it for approximately $2 billion in cash and stock.",
          "toc": ["Background", "The acquisition", "Deal details"],
          "select": {"text": "approximately $2 billion", "t": 1.1, "frames": 8}, "punch": {"t": 0.6, "z": 1.8}}
In "body", [word] is drawn as a blue underlined link. Times are seconds from the clip start.
"""
import math, re, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from fxlib import (W, H, FPS, font, rgb, ramp, ease_out, ease_io, clamp, load_spec, Background, Encoder, text_w, wrap_words, find_phrase,
                   place)

DEF = dict(mode="editor", dur=2.4, bg="desktop", bg_start=0.0, bg_vf="", bg_dim=0.0, title="Untitled - Notes", text="", times=None,
           cps=18, select=None, win_w=0.50, x=0.5, y=0.52, font_size=70, pop_t=0.1, punch=None, twos=True, crt=True,
           url="http://www.encyclopedia.example/wiki/Article", win_title="Encyclopedia - Browser", page_title="", subtitle="",
           body="", toc=[], sel_color="#2B4FE0", crf=16)
FACE, LIGHT, DARK, DARKER = (192, 192, 192), (255, 255, 255), (128, 128, 128), (10, 10, 10)


def bevel(d, b, raised=True, u=2):
    x0, y0, x1, y1 = b
    tl, br = (LIGHT, DARKER) if raised else (DARK, LIGHT)
    tl2, br2 = ((223, 223, 223), DARK) if raised else (DARKER, (223, 223, 223))
    for k in range(u):
        d.line([(x0 + k, y1 - k), (x0 + k, y0 + k), (x1 - k, y0 + k)], fill=tl)
        d.line([(x0 + k, y1 - k), (x1 - k, y1 - k), (x1 - k, y0 + k)], fill=br)
    for k in range(u, 2 * u):
        d.line([(x0 + k, y1 - k), (x0 + k, y0 + k), (x1 - k, y0 + k)], fill=tl2)
        d.line([(x0 + k, y1 - k), (x1 - k, y1 - k), (x1 - k, y0 + k)], fill=br2)


def button(im, d, b, glyph, u):
    d.rectangle(b, fill=FACE); bevel(d, b, True, max(1, u // 2))
    x0, y0, x1, y1 = b; cx, cy = (x0 + x1) / 2, (y0 + y1) / 2; s = (x1 - x0) * 0.22; w = max(2, u)
    if glyph == "x":
        d.line([(cx - s, cy - s), (cx + s, cy + s)], fill=DARKER, width=w); d.line([(cx - s, cy + s), (cx + s, cy - s)], fill=DARKER, width=w)
    elif glyph == "_":
        d.line([(cx - s, cy + s), (cx + s * 0.6, cy + s)], fill=DARKER, width=w + 1)
    elif glyph == "o":
        d.rectangle([cx - s, cy - s, cx + s, cy + s], outline=DARKER, width=max(1, w - 1)); d.line([(cx - s, cy - s + w), (cx + s, cy - s + w)], fill=DARKER, width=w)
    elif glyph in ("^", "v", "<", ">"):
        r = s * 0.9
        pts = {"^": [(cx - r, cy + r / 2), (cx + r, cy + r / 2), (cx, cy - r / 2)], "v": [(cx - r, cy - r / 2), (cx + r, cy - r / 2), (cx, cy + r / 2)],
               "<": [(cx + r / 2, cy - r), (cx + r / 2, cy + r), (cx - r / 2, cy)], ">": [(cx - r / 2, cy - r), (cx - r / 2, cy + r), (cx + r / 2, cy)]}[glyph]
        d.polygon(pts, fill=DARKER)


def window(w, h, title, u, menu=("File", "Edit", "Search", "Help")):
    """a generic 90s window: grey frame, blue gradient title bar, 3 buttons, a menu bar. -> (RGBA, client box)"""
    im = Image.new("RGBA", (w, h), FACE + (255,)); d = ImageDraw.Draw(im)
    bevel(d, (0, 0, w - 1, h - 1), True, u)
    tb = int(18 * u); x0, y0 = 3 * u, 3 * u
    g = np.linspace(0, 1, w - 6 * u)[None, :, None]
    grad = (np.array([0, 0, 128])[None, None] * (1 - g) + np.array([16, 132, 208])[None, None] * g).astype(np.uint8)
    im.paste(Image.fromarray(np.repeat(grad, tb, axis=0)), (x0, y0))
    ft = font("tahoma-b", int(11 * u)); d.text((x0 + 6 * u, y0 + 2.5 * u), title, font=ft, fill=(255, 255, 255))
    bs = int(14 * u); by = y0 + 2 * u
    for k, gl in enumerate(("x", "o", "_")):
        bx = w - 3 * u - 2 * u - bs * (k + 1) - (2 * u if k else 0) * k
        button(im, d, (bx, by, bx + bs, by + bs - u), gl, u)
    my = y0 + tb + 2 * u
    if menu:
        fm = font("tahoma", int(11 * u)); mx = x0 + 6 * u
        for m in menu:
            d.text((mx, my), m, font=fm, fill=DARKER)
            fw = d.textlength(m[0], font=fm); d.line([(mx, my + 13.5 * u), (mx + fw, my + 13.5 * u)], fill=DARKER, width=max(1, u // 2))
            mx += d.textlength(m, font=fm) + 12 * u
        my += int(18 * u)
    return im, (x0, my, w - 3 * u, h - 3 * u)


def scrollbars(im, d, b, u):
    """vertical + horizontal period scroll bars inside client box b; returns the inner text box."""
    x0, y0, x1, y1 = b; s = int(16 * u)
    d.rectangle([x1 - s, y0, x1, y1 - s], fill=(223, 223, 223))
    button(im, d, (x1 - s, y0, x1, y0 + s), "^", u); button(im, d, (x1 - s, y1 - 2 * s, x1, y1 - s), "v", u)
    d.rectangle([x0, y1 - s, x1 - s, y1], fill=(223, 223, 223))
    button(im, d, (x0, y1 - s, x0 + s, y1), "<", u); button(im, d, (x1 - 2 * s, y1 - s, x1 - s, y1), ">", u)
    d.rectangle([x1 - s, y1 - s, x1, y1], fill=FACE)
    return (x0, y0, x1 - s, y1 - s)


def hand_cursor(size):
    """a pointing-hand cursor (white with a black outline), drawn on a 16x22 grid."""
    rows = ["      XX        ", "     X..X       ", "     X..X       ", "     X..X       ", "     X..XXX     ", "     X..X..XXX  ",
            "  XX X..X..X..XX", " X..XX........X.X", " X...X.........X", "  X............X", "  X............X", "   X...........X",
            "   X..........X ", "    X.........X ", "    X........X  ", "     X.......X  ", "     XXXXXXXXX  "]
    S = max(1, size // 17)
    im = Image.new("RGBA", (17 * S, 17 * S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for r, row in enumerate(rows):
        for c, ch in enumerate(row[:17]):
            if ch in "X.":
                d.rectangle([c * S, r * S, c * S + S - 1, r * S + S - 1], fill=(0, 0, 0, 255) if ch == "X" else (255, 255, 255, 255))
    return im


def arrow_cursor(size):
    rows = ["X", "XX", "X.X", "X..X", "X...X", "X....X", "X.....X", "X......X", "X.......X", "X........X", "X.....XXXXX", "X..X..X",
            "X.X X..X", "XX  X..X", "X    X..X", "     X..X", "      XX"]
    S = max(1, size // 17)
    im = Image.new("RGBA", (12 * S, 17 * S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for r, row in enumerate(rows):
        for c, ch in enumerate(row):
            if ch in "X.":
                d.rectangle([c * S, r * S, c * S + S - 1, r * S + S - 1], fill=(0, 0, 0, 255) if ch == "X" else (255, 255, 255, 255))
    return im


def desktop():
    """a period desktop: soft sky over a green hill (generic, not anyone's wallpaper)."""
    yy = np.linspace(0, 1, H)[:, None, None]
    sky = (np.array([40, 110, 220]) * (1 - yy) + np.array([150, 200, 250]) * yy)
    img = np.repeat(sky, W, axis=1)
    xx = np.linspace(0, 1, W)[None, :]
    hill = (H * (0.62 + 0.08 * np.cos(xx * 3.1 + 0.6)))
    ys = np.arange(H)[:, None]
    m = (ys > hill)[..., None]
    shade = np.clip((ys - hill) / (H * 0.4), 0, 1)[..., None]
    grass = np.array([70, 150, 40]) * (1 - shade) + np.array([30, 90, 20]) * shade
    img = np.where(m, grass, img)
    return Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(3))


def crt(im, t):
    """the USVC finish: fine vertical stripes (6 px period, +-3), a 2 px red/blue split, a dark bottom gradient."""
    a = np.asarray(im, np.int16).copy()
    a += (np.where((np.arange(W) % 6) < 3, 3, -3)[None, :, None]).astype(np.int16)
    r = np.roll(a[..., 0], 2, axis=1); b = np.roll(a[..., 2], -2, axis=1)
    a[..., 0] = (a[..., 0] * 0.5 + r * 0.5).astype(np.int16); a[..., 2] = (a[..., 2] * 0.5 + b * 0.5).astype(np.int16)
    g = np.clip((np.arange(H) - H * 0.72) / (H * 0.28), 0, 1)[:, None, None] * 0.55
    a = (a * (1 - g)).astype(np.int16)
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))


def sel_cover(wpos, idx, prog, space):
    """a drag selection grown to prog (0..1) across the words idx -> ({word k: covered right x}, (x, y) of the drag end)."""
    if prog <= 0 or not idx:
        return {}, None
    xs = [wpos[k] for k in idx]
    tot = sum(w[3] - w[1] for w in xs) + space * (len(xs) - 1)
    left = tot * clamp(prog); cover = {}; end = None
    for j, k in enumerate(idx):
        if left <= 0:
            break
        w = wpos[k]; seg = min(w[3] - w[1] + (space if j + 1 < len(idx) else 0), left)
        cover[k] = w[1] + seg; end = (w[1] + seg, w[2]); left -= seg
    return cover, end


def white_text(img, xy, s, f, box):
    """redraw text in white, clipped to box (the selected part)."""
    lay = Image.new("L", img.size, 0); ImageDraw.Draw(lay).text(xy, s, font=f, fill=255)
    m = Image.new("L", img.size, 0); ImageDraw.Draw(m).rectangle([int(box[0]), int(box[1]), int(box[2]), int(box[3])], fill=255)
    from PIL import ImageChops
    img.paste((255, 255, 255, 255), (0, 0), ImageChops.multiply(lay, m))


def make_bg(spec):
    if spec["bg"] == "desktop":
        b = Background("#000000", 0, spec["dur"]); b.still = desktop(); return b
    return Background(spec["bg"], spec["bg_start"], spec["dur"], spec["bg_vf"], spec["bg_dim"])


# ------------------------------------------------------------------ EDITOR (Notepad-like)
def render_editor(spec, out):
    u = 3                                                  # UI unit: a 1998 pixel = 3 of ours (title bar ~54 px on 1080)
    ww = int(W * spec["win_w"]); fs = spec["font_size"]
    f = font("arial", fs); dd = ImageDraw.Draw(Image.new("L", (1, 1)))
    words = spec["text"].split()
    times = spec["times"] or []
    if len(times) < len(words):                            # fill missing onsets from a typing speed
        t0 = times[-1] + 0.25 if times else spec["pop_t"] + 0.25
        for wd in words[len(times):]:
            times.append(t0); t0 += (len(wd) + 1) / spec["cps"]
    # layout the text in the client width (left 8u pad), one line per wrapped run
    inner_w = ww - 6 * u - int(16 * u) - 16 * u
    lines = wrap_words(dd, spec["text"], f, inner_w)
    lh = int(fs * 0.98)
    win_h = int(18 * u + 18 * u + 10 * u + len(lines) * lh + 16 * u + 16 * u + 12 * u)
    base, cb = window(ww, win_h, spec["title"], u)
    bd = ImageDraw.Draw(base)
    bd.rectangle(cb, fill=(255, 255, 255)); bevel(bd, cb, False, u // 2 + 1)
    tb = scrollbars(base, bd, (cb[0] + 2 * u, cb[1] + 2 * u, cb[2] - 2 * u, cb[3] - 2 * u), u)
    tx, ty = tb[0] + 4 * u, tb[1] + 2 * u
    wpos = []                                              # (word, x0, y, x1)
    for li, ln in enumerate(lines):
        for (wd, a, b) in ln:
            wpos.append((wd, tx + a, ty + li * lh, tx + b))
    sel = spec["select"]; sel_idx = find_phrase([(w[0],) for w in wpos], sel["text"]) if sel else []
    hand = hand_cursor(int(fs * 0.9))
    bg = make_bg(spec)
    enc = Encoder(out, spec["crf"]); N = round(spec["dur"] * FPS)
    selc = rgb(spec["sel_color"]); cache = None
    for i in range(N):
        t = i / FPS
        tq = (i - i % 2) / FPS if spec["twos"] else t     # the UI moves on twos
        if cache is None or not spec["twos"] or i % 2 == 0:
            win = base.copy(); d = ImageDraw.Draw(win)
            sp = ramp(tq, sel["t"], sel.get("frames", 8) / FPS) if sel else 0
            cover, last = sel_cover(wpos, sel_idx, sp, 0)
            for k, x1c in cover.items():
                d.rectangle([wpos[k][1], wpos[k][2] + fs * 0.05, x1c, wpos[k][2] + fs * 1.0], fill=selc)
            for k, (wd, x0, y0, x1) in enumerate(wpos):
                ts = times[k]
                if tq < ts:
                    break
                nxt = times[k + 1] if k + 1 < len(times) else ts + 0.3
                per = max(1 / FPS, min(nxt - ts, len(wd) / spec["cps"]))
                n = len(wd) if tq >= ts + per else max(1, int(len(wd) * (tq - ts) / per))
                part = wd[:n]
                d.text((x0, y0), part, font=f, fill=(0, 0, 0))
                if k in cover:
                    white_text(win, (x0, y0), part, f, (x0, y0, cover[k], y0 + fs * 1.1))
                typing_now = (k + 1 == len(wpos) or tq < times[k + 1]) and sp == 0
                if typing_now and (int(tq * FPS) // 8) % 2 == 0:   # underscore cursor while typing
                    cx = x0 + text_w(d, part, f) + 2
                    d.rectangle([cx, y0 + fs * 0.93, cx + fs * 0.42, y0 + fs * 0.99], fill=(0, 0, 0))
            if last:
                last = (last[0], last[1] + fs * 0.6)
            if last:
                win.alpha_composite(hand, (int(last[0] - hand.width * 0.25), int(last[1] - hand.height * 0.15)))
            cache = win
        win = cache
        # pop: grows from a small box over 5 frames (stepped with the twos)
        k = (tq - spec["pop_t"]) * FPS
        fr = bg.frame(i).convert("RGBA")
        if k >= 0:
            s = 0.25 + 0.75 * clamp(k / 5)
            z = 1.0
            if spec["punch"] and t >= spec["punch"]["t"]:
                z = spec["punch"].get("z", 1.35)
            wv = win if s >= 1 else win.resize((max(8, int(win.width * s)), max(8, int(win.height * s))), Image.BILINEAR)
            cx, cy = W * spec["x"], H * spec["y"]
            if z != 1.0:                                  # hard punch-in: whole picture scales around the window
                full = fr.copy(); full.alpha_composite(wv, (int(cx - wv.width / 2), int(cy - wv.height / 2)))
                fr = full.resize((W, H), Image.BICUBIC, box=(cx - W / 2 / z, cy - H / 2 / z, cx + W / 2 / z, cy + H / 2 / z))
            else:
                fr.alpha_composite(wv, (int(cx - wv.width / 2), int(cy - wv.height / 2)))
        fr = fr.convert("RGB")
        enc.write(crt(fr, t) if spec["crt"] else fr)
    bg.close(); enc.close()


# ------------------------------------------------------------------ BROWSER
def render_browser(spec, out):
    u = 2                                                  # chrome drawn at 2x a 1998 pixel, page at 2x too (punch-in stays sharp)
    S = 2
    ww, wh = int(W * 0.94 * S), int(H * 0.62 * S)
    win, cb = window(ww, wh, spec["win_title"], u * S, menu=("File", "Edit", "View", "Favorites", "Tools", "Help"))
    d = ImageDraw.Draw(win); U = u * S
    # toolbar + address bar
    tb_y = cb[1]; d.line([(cb[0], tb_y), (cb[2], tb_y)], fill=DARK)
    fx = font("tahoma", int(11 * U))
    for k, lab in enumerate(("Back", "Forward", "Stop", "Refresh", "Home", "Search")):
        bx = cb[0] + 8 * U + k * 62 * U
        d.ellipse([bx, tb_y + 6 * U, bx + 14 * U, tb_y + 20 * U], fill=(70, 140, 70) if k < 2 else (200, 200, 200), outline=DARK)
        d.text((bx + 17 * U, tb_y + 7 * U), lab, font=fx, fill=DARKER)
    ay = tb_y + 28 * U
    d.text((cb[0] + 6 * U, ay + 3 * U), "Address", font=fx, fill=DARKER)
    ab = (cb[0] + 56 * U, ay, cb[2] - 6 * U, ay + 20 * U)
    d.rectangle(ab, fill=(255, 255, 255)); bevel(d, ab, False, max(1, U // 2))
    d.text((ab[0] + 6 * U, ay + 3 * U), spec["url"], font=fx, fill=DARKER)
    page = (cb[0] + 2 * U, ay + 26 * U, cb[2] - 2 * U, cb[3] - 2 * U)
    d.rectangle(page, fill=(255, 255, 255)); bevel(d, page, False, max(1, U // 2))
    inner = scrollbars(win, d, (page[0] + 2 * U, page[1] + 2 * U, page[2] - 2 * U, page[3] - 2 * U), U)
    # the page itself: serif headline, rule, subtitle, body with [links], a contents box
    px, py = inner[0] + 22 * U, inner[1] + 14 * U; pw = inner[2] - px - 22 * U
    hf = font("georgia", int(30 * U)); sf = font("georgia", int(12 * U)); bf = font("georgia", int(13.5 * U)); lk = (6, 69, 173)
    tab = font("georgia", int(12 * U))
    d.text((px, py), "Article", font=tab, fill=DARKER); d.text((px + 62 * U, py), "Talk", font=tab, fill=lk)
    d.line([(px, py + 20 * U), (px + pw, py + 20 * U)], fill=(170, 170, 170), width=U // 2)
    py += 30 * U
    d.text((px, py), spec["page_title"], font=hf, fill=(0, 0, 0)); py += int(38 * U)
    d.line([(px, py), (px + pw, py)], fill=(170, 170, 170), width=max(1, U // 2)); py += 6 * U
    if spec["subtitle"]:
        d.text((px, py), spec["subtitle"], font=sf, fill=(60, 60, 60)); py += int(22 * U)
    words = []                                             # (word, is_link); "[a b])" -> a, b) as links
    for m in re.finditer(r"\[([^\]]+)\]([^\s\[]*)|(\S+)", spec["body"]):
        if m.group(3):
            words.append((m.group(3), False))
        else:
            parts = m.group(1).split()
            parts[-1] += m.group(2)
            words += [(p_, True) for p_ in parts]
    lh = int(13.5 * U * 1.55); sp = d.textlength(" ", font=bf)
    sel = spec["select"]
    keep = find_phrase([(w[0],) for w in words], sel["text"]) if sel else []
    keep_w = sum(d.textlength(words[k][0], font=bf) for k in keep) + sp * max(0, len(keep) - 1)
    wpos = []; x, y = px, py
    for j, (wd, isl) in enumerate(words):
        w_ = d.textlength(wd, font=bf)
        if (x + w_ > px + pw or (keep and j == keep[0] and x + keep_w > px + pw)) and x > px:
            x = px; y += lh                                # never break the selected phrase across lines
        wpos.append((wd, x, y, x + w_, isl)); x += w_ + sp
    body_end = y + lh
    if spec["toc"]:
        ty = body_end + 18 * U; tw = int(pw * 0.48); th = int((34 + 22 * len(spec["toc"])) * U)
        d.rectangle([px, ty, px + tw, ty + th], fill=(249, 249, 249), outline=(170, 170, 170), width=max(1, U // 2))
        d.text((px + 12 * U, ty + 8 * U), "Contents", font=font("georgia-b", int(13 * U)), fill=(0, 0, 0))
        for k, it in enumerate(spec["toc"]):
            yy = ty + (32 + 22 * k) * U
            d.text((px + 12 * U, yy), f"{k + 1}", font=bf, fill=DARKER)
            d.text((px + 30 * U, yy), it, font=bf, fill=lk)
            d.line([(px + 30 * U, yy + 16 * U), (px + 30 * U + d.textlength(it, font=bf), yy + 16 * U)], fill=lk, width=max(1, U // 2))
    sel_idx = find_phrase([(w[0],) for w in wpos], sel["text"]) if sel else []
    arrow = arrow_cursor(int(26 * U))
    bg = make_bg(spec)
    enc = Encoder(out, spec["crf"]); N = round(spec["dur"] * FPS)
    selc = rgb(spec["sel_color"]); cache = None
    sx0 = wpos[sel_idx[0]][1] if sel_idx else px; sy0 = wpos[sel_idx[0]][2] if sel_idx else py
    for i in range(N):
        t = i / FPS
        tq = (i - i % 2) / FPS if spec["twos"] else t
        if cache is None or not spec["twos"] or i % 2 == 0:
            pg = win.copy(); d = ImageDraw.Draw(pg)
            spp = ramp(tq, sel["t"], sel.get("frames", 8) / FPS) if sel else 0
            cover, sel_x = sel_cover(wpos, sel_idx, spp, sp)
            for k, x1c in cover.items():
                d.rectangle([wpos[k][1], wpos[k][2] - 1 * U, x1c, wpos[k][2] + 18 * U], fill=selc)
            for k, (wd, x0, y0, x1, isl) in enumerate(wpos):
                col = lk if isl else (0, 0, 0)
                d.text((x0, y0), wd, font=bf, fill=col)
                if isl:
                    d.line([(x0, y0 + 16 * U), (x1, y0 + 16 * U)], fill=col, width=max(1, U // 2))
                if k in cover:
                    white_text(pg, (x0, y0), wd, bf, (x0, y0 - U, cover[k], y0 + 18 * U))
            if sel_x:
                pg.alpha_composite(arrow, (int(sel_x[0] + 2 * U), int(sel_x[1] + 6 * U)))
            cache = pg
        pg = cache
        fr = bg.frame(i).convert("RGBA")
        p = spec["punch"]
        if p and t >= p["t"]:                              # hard punch-in: the selected line fills the frame, a slow drift after
            z = p.get("z", 1.8) * (1 + 0.04 * clamp((t - p["t"]) / max(0.1, spec["dur"] - p["t"])))
            sc = z / S
            vis = W / sc                                   # page width the frame shows
            left = px - 14 * U                             # the page's left margin on the frame edge, like the reference
            sx1 = wpos[sel_idx[-1]][3] if sel_idx else px
            if sx1 > left + vis - 40 * U:
                left = sx1 - vis + 60 * U
            lay = place(pg, left + vis / 2, sy0, sc, 0, W / 2, H * 0.40)
        else:
            sc = 1 / S
            lay = place(pg, pg.width / 2, pg.height / 2, sc, 0, W / 2, H * 0.47)
        fr.alpha_composite(lay)
        fr = fr.convert("RGB")
        enc.write(crt(fr, t) if spec["crt"] else fr)
    bg.close(); enc.close()


if __name__ == "__main__":
    spec, out = load_spec(sys.argv[1:], DEF)
    (render_browser if spec["mode"] == "browser" else render_editor)(spec, out)
