"""socialcard.py - recreated social UI on pure white: a COMMENT card, a stack of COMMENTS arriving one by one, or a PROFILE
header whose follower count rolls up. A highlighter sweeps the words in time with the narrator. Captions go OFF over it.
1080x1920 30 fps H.264 yuv420p (tv, bt709).

Measured from @theobsession DgKb-8QySub (Gazi: profile on white #FDFDFD, the follower number rolls up inside a red box,
then the top comment with a #F8765E highlighter sweeping word by word with the narration; no captions on UI cards) and
DfwmvCkydzn (Grandma Droniak: comment cards, counts rolling, a new value every 2 frames over 20-24 frames).
Generic look-alike layout only: no platform logos, a drawn generic verified badge and heart, system fonts.

  PYTHONUTF8=1 python fx/socialcard.py spec.json OUT.mp4 [--key value ...]

COMMENT  {"type": "comment", "dur": 3.5, "style": "ig" | "tiktok",
          "avatar": "face.jpg" (optional; else a coloured initial), "user": "hogs_and_kisses", "age": "17 w",
          "text": "What the heck, I thought bro was lip syncing.", "likes": "23,684",
          "hl": [{"text": "What the heck,", "t": 0.3, "frames": 8},
                 {"text": "I thought bro was lip syncing", "times": [0.9, 1.05, 1.2, 1.4, 1.55, 1.7]}],   # per-word onsets = in sync
          "hl_color": "#F8765E", "accent": "#FACC27", "y": 0.5, "size": 46, "push": 0.03, "in": "cut" | "pop"}
COMMENTS {"type": "comments", "dur": 4.0, "items": [{"user": "voidstriker", "age": "14 w", "text": "...", "likes": "18,420",
          "t": 0.0, "hl": [...]}, {...,"t": 1.2}], "y": 0.30}                            # each item cuts in at its "t"
PROFILE  {"type": "profile", "dur": 2.5, "avatar": "face.jpg", "user": "gazi_screams", "verified": true,
          "name": "Gazi Fahmidur Rahman", "posts": "144", "following": "1", "bio": ["Artiste", "Vocal lessons: link below"],
          "from": 103000, "to": 222000, "count_t": 0.5, "count_frames": 22, "step": 2, "fmt": "k" | "m" | "comma",
          "box": true, "label": "followers"}
Times are seconds from the clip start. "times" in a highlight = one onset per word of its text (take them from words.json).
"""
import math, sys
from PIL import Image, ImageDraw, ImageFilter, ImageOps
from fxlib import (W, H, FPS, font, rgb, ramp, ease_out, clamp, load_spec, Encoder, Doc, draw_items, text_w, wrap_words, highlight)

DEF = dict(type="comment", dur=3.5, style="ig", avatar=None, user="username", age="2 w", text="", likes="", hl=[], hl_color="#F8765E",
           accent="#FACC27", y=0.5, size=46, push=0.03, items=[], verified=False, name="", posts="", following="", bio=[],
           count_t=0.5, count_frames=22, step=2, fmt="k", box=True, label="followers", crf=16, bg="#FDFDFD", **{"from": 0, "to": 0})
INK, GREY = (17, 17, 17), (115, 115, 115)


def avatar(path, d, initial="A", color=(250, 204, 39)):
    """a round avatar, antialiased (drawn at 4x then reduced)."""
    S = 4; D = d * S
    mask = Image.new("L", (D, D), 0); ImageDraw.Draw(mask).ellipse([0, 0, D - 1, D - 1], fill=255)
    if path:
        im = ImageOps.fit(Image.open(path).convert("RGB"), (D, D), Image.LANCZOS)
    else:
        im = Image.new("RGB", (D, D), color)
        f = font("sans-b", int(D * 0.48)); dd = ImageDraw.Draw(im)
        bb = dd.textbbox((0, 0), initial.upper(), font=f)
        dd.text(((D - (bb[2] - bb[0])) / 2 - bb[0], (D - (bb[3] - bb[1])) / 2 - bb[1]), initial.upper(), font=f, fill=(255, 255, 255))
    out = Image.new("RGBA", (D, D), (0, 0, 0, 0)); out.paste(im, (0, 0), mask)
    ImageDraw.Draw(out).ellipse([0, 0, D - 1, D - 1], outline=(219, 219, 219, 255), width=S * 2)
    return out.reduce(S)


def heart(size, color=(115, 115, 115), width=3):
    """outline heart, antialiased."""
    S = 4; D = size * S
    im = Image.new("RGBA", (D, D), (0, 0, 0, 0)); dd = ImageDraw.Draw(im)
    pts = []
    for k in range(200):
        a = k / 200 * 2 * math.pi
        x = 16 * math.sin(a) ** 3
        y = 13 * math.cos(a) - 5 * math.cos(2 * a) - 2 * math.cos(3 * a) - math.cos(4 * a)
        pts.append((D / 2 + x * D / 36, D / 2 - y * D / 36 - D * 0.04))
    dd.line(pts + [pts[0]], fill=color + (255,), width=width * S, joint="curve")
    return im.reduce(S)


def badge(size, color=(56, 151, 240)):
    """a generic verified badge: scalloped blue disc with a white tick (not any platform's artwork)."""
    S = 4; D = size * S
    im = Image.new("RGBA", (D, D), (0, 0, 0, 0)); dd = ImageDraw.Draw(im)
    pts = [(D / 2 + (D * 0.47 if k % 2 == 0 else D * 0.40) * math.cos(k * math.pi / 8), D / 2 + (D * 0.47 if k % 2 == 0 else D * 0.40) * math.sin(k * math.pi / 8)) for k in range(16)]
    dd.polygon(pts, fill=color + (255,))
    dd.line([(D * 0.30, D * 0.52), (D * 0.44, D * 0.65), (D * 0.70, D * 0.37)], fill=(255, 255, 255, 255), width=int(D * 0.09), joint="curve")
    return im.reduce(S)


def comment_layout(c, x, y, size, style, accent, maxw=640):
    """-> (doc, static RGBA layer pieces [(img, xy)], height)"""
    doc = Doc(); pieces = []
    av = int(size * 2.25)
    pieces.append((avatar(c.get("avatar"), av, (c.get("user") or "a")[0], rgb(accent)), (x, y)))
    tx = x + av + int(size * 0.65)
    us = int(size * 0.95)
    if style == "tiktok":
        doc.text(c.get("user", ""), tx, y, "sans-sb", int(us * 0.9), GREY, words=False)
    else:
        doc.text(c.get("user", ""), tx, y, "sans-b", us, INK, words=False)
        uw = text_w(ImageDraw.Draw(Image.new("L", (1, 1))), c.get("user", ""), font("sans-b", us))
        if c.get("age"):
            doc.text(c["age"], tx + uw + size * 0.35, y, "sans", us, GREY, words=False)
    ty = y + int(us * 1.22)
    dd = ImageDraw.Draw(Image.new("L", (1, 1)))
    lines = wrap_words(dd, c.get("text", ""), font("sans", size), maxw)
    base_line = len(doc.words)
    for ln, words in enumerate(lines):
        doc.text(" ".join(w[0] for w in words), tx, ty, "sans", size, INK, line=(id(c), ln))
        ty += int(size * 1.25)
    ty += int(size * 0.45)
    ls = int(size * 0.80)
    if style == "tiktok":
        meta = "  ".join(v for v in (c.get("age", ""), "Reply") if v)
        doc.text(meta, tx, ty, "sans-sb", ls, GREY, words=False)
        hx = x + av + int(size * 0.65) + maxw + int(size * 0.9)
        pieces.append((heart(int(size * 1.0), GREY), (hx, y + int(size * 0.9))))
        if c.get("likes"):
            lw = text_w(dd, c["likes"], font("sans", ls))
            doc.text(c["likes"], hx + size * 0.5 - lw / 2, y + int(size * 2.05), "sans", ls, GREY, words=False)
    else:
        lk = (c["likes"] + " likes") if c.get("likes") and not str(c["likes"]).endswith("likes") else (c.get("likes") or "")
        if lk:
            doc.text(lk, tx, ty, "sans-sb", ls, GREY, words=False)
            rx = tx + text_w(dd, lk, font("sans-sb", ls)) + size * 0.75
        else:
            rx = tx
        doc.text("Reply", rx, ty, "sans-sb", ls, GREY, words=False)
        pieces.append((heart(int(size * 0.95), GREY), (tx + maxw + int(size * 0.8), y + int(size * 1.35))))
    return doc, pieces, ty + ls - y


def fmt_count(v, fmt):
    v = int(round(v))
    if fmt == "comma":
        return f"{v:,}"
    if fmt == "m" or v >= 1_000_000:
        x = v / 1e6; return (f"{x:.1f}".rstrip("0").rstrip(".") if x < 100 else f"{x:.0f}") + "M"
    if v >= 10_000:
        return f"{v / 1000:.0f}k"
    if v >= 1000:
        return f"{v / 1000:.1f}".rstrip("0").rstrip(".") + "k"
    return str(v)


def frame_push(img, t, dur, push):
    if not push:
        return img
    z = 1 + push * (t / dur)
    w, h = W / z, H / z
    return img.resize((W, H), Image.BICUBIC, box=((W - w) / 2, (H - h) / 2, (W + w) / 2, (H + h) / 2))


def render(spec, out):
    enc = Encoder(out, spec["crf"]); N = round(spec["dur"] * FPS)
    bgc = rgb(spec["bg"]); hlc = rgb(spec["hl_color"]); size = spec["size"]
    blocks = []                                       # (doc, pieces, t_in, hl list)
    if spec["type"] in ("comment", "comments"):
        items = spec["items"] if spec["type"] == "comments" else [dict(spec, t=0.0)]
        maxw = 640 if spec["style"] == "ig" else 600
        bw = int(size * 2.25) + int(size * 0.65) + maxw + int(size * 2.2)
        x = (W - bw) // 2
        lays = []
        for c in items:
            lays.append(comment_layout(c, x, 0, size, spec["style"], spec["accent"], maxw))
        gap = int(size * 1.6)
        total = sum(l[2] for l in lays) + gap * (len(lays) - 1)
        y = int(H * spec["y"] - (total / 2 if spec["type"] == "comment" else 0))
        for c, (doc, pieces, h) in zip(items, lays):
            doc.items = [(s, xx, yy + y, fn, sz, fl, sp) for (s, xx, yy, fn, sz, fl, sp) in doc.items]
            doc.words = [(wd, x0, yy + y, x1, sz, ln) for (wd, x0, yy, x1, sz, ln) in doc.words]
            pieces = [(im, (px, py + y)) for im, (px, py) in pieces]
            blocks.append((doc, pieces, c.get("t", 0.0), c.get("hl", [])))
            y += h + gap
        for i in range(N):
            t = i / FPS
            fr = Image.new("RGBA", (W, H), bgc + (255,)); d = ImageDraw.Draw(fr)
            for doc, pieces, t_in, hls in blocks:
                k = (t - t_in) * FPS
                if k < 0:
                    continue
                for h_ in hls:
                    highlight(d, doc, h_, t, rgb(h_.get("color") or hlc), top=0.12, bot=1.24, pad_x=0.10)
                lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
                for im, xy in pieces:
                    lay.alpha_composite(im, (int(xy[0]), int(xy[1])))
                draw_items(lay, doc)
                if spec.get("in") == "pop" and k < 5:
                    u = ease_out(k / 5)
                    lay = lay.resize((W, H), Image.BICUBIC, box=(W * 0.02 * (1 - u), H * 0.02 * (1 - u), W - W * 0.02 * (1 - u), H - H * 0.02 * (1 - u)))
                    lay.putalpha(lay.split()[3].point(lambda v, u=u: int(v * u)))
                fr.alpha_composite(lay)
            enc.write(frame_push(fr.convert("RGB"), t, spec["dur"], spec["push"]))
    elif spec["type"] == "profile":
        dd = ImageDraw.Draw(Image.new("L", (1, 1)))
        av = 290; x0 = 70; cx = x0 + av + 60; y0 = int(H * spec["y"]) - av // 2
        static = Image.new("RGBA", (W, H), bgc + (255,))
        static.alpha_composite(avatar(spec["avatar"], av, spec["user"][:1], rgb(spec["accent"])), (x0, y0))
        sd = ImageDraw.Draw(static)
        us = 58; uf = font("sans-b", us)
        uy = y0 + 18
        sd.text((cx, uy), spec["user"], font=uf, fill=INK)
        ux = cx + text_w(dd, spec["user"], uf) + 14
        if spec["verified"]:
            static.alpha_composite(badge(48), (int(ux), uy + 14)); ux += 60
        sd.text((ux + 8, uy - 4), "···", font=font("sans-b", 40), fill=INK)
        ny = uy + int(us * 1.35)
        if spec["name"]:
            sd.text((cx, ny), spec["name"], font=font("sans", 38), fill=INK)
        sy = ny + 70
        fs = 40                                   # fit the stats row to the frame at its widest value
        while fs > 22:
            bf, nf = font("sans-b", fs), font("sans", fs)
            row = sum(text_w(dd, v, f_) for v, f_ in ((spec["posts"], bf), ("posts", nf), (fmt_count(max(spec["from"], spec["to"]), spec["fmt"]), bf),
                                                       (spec["label"], nf), (spec["following"], bf), ("following", nf)) if v) + 3 * 10 + 2 * 40
            if cx + row <= W - 40:
                break
            fs -= 1
        by = sy + 92
        for k, line in enumerate(spec["bio"]):
            sd.text((x0 + 10, y0 + av + 34 + k * 50), line, font=font("sans", 36), fill=INK)
        lo = spec["from"]; hi = spec["to"]
        for i in range(N):
            t = i / FPS
            fr = static.copy(); d = ImageDraw.Draw(fr)
            kf = (t - spec["count_t"]) * FPS
            st = max(1, spec["step"])
            u = clamp((math.floor(kf / st) * st) / max(1, spec["count_frames"])) if kf >= 0 else 0.0
            val = fmt_count(lo + (hi - lo) * u, spec["fmt"])
            x = cx
            if spec["posts"]:
                d.text((x, sy), spec["posts"], font=bf, fill=INK); x += text_w(dd, spec["posts"], bf) + 10
                d.text((x, sy), "posts", font=nf, fill=INK); x += text_w(dd, "posts", nf) + 40
            vw = text_w(dd, val, bf)
            if spec["box"]:
                bu = clamp((t - (spec["count_t"] - 6 / FPS)) / (5 / FPS))       # the box wipes in just before the count starts
                if bu > 0:
                    d.rectangle([x - 8, sy + fs * 0.12, x - 8 + (vw + 16) * bu, sy + fs * 1.36], fill=rgb(spec["hl_color"]))
            d.text((x, sy), val, font=bf, fill=INK); x += vw + 16
            d.text((x, sy), spec["label"], font=nf, fill=INK); x += text_w(dd, spec["label"], nf) + 40
            if spec["following"]:
                d.text((x, sy), spec["following"], font=bf, fill=INK); x += text_w(dd, spec["following"], bf) + 10
                d.text((x, sy), "following", font=nf, fill=INK)
            enc.write(frame_push(fr.convert("RGB"), t, spec["dur"], spec["push"]))
    else:
        raise SystemExit("type must be comment, comments or profile")
    enc.close()


if __name__ == "__main__":
    spec, out = load_spec(sys.argv[1:], DEF)
    render(spec, out)
