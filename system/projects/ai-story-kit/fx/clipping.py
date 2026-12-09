"""clipping.py - a torn newspaper CLIPPING over footage, or a typed LEDGER on paper, with highlighter wipes,
a hand-drawn red ellipse and a red marker underline, timed in seconds. 1080x1920 30 fps H.264 yuv420p (tv, bt709).

Measured from @deploytlv Dfo4Qn5Ce2t / DfFHYOJtB9y (clipping: panel fades up 4 f at 30 -> 100 %, text 3 f more, 1-2 deg tilt,
outlet small caps + italic date + rule, soft red #E59090 wipe ~7-9 f in time with the words) and @theobsession DeoY3BsSaH-
(Togi ledger: typewriter rows on paper, solid red boxes wipe ~12 f each, zoom out to the desk, red ellipse ~10 f).

  PYTHONUTF8=1 python fx/clipping.py spec.json OUT.mp4 [--key value ...]       (any spec key can be overridden on the command line)

CLIPPING spec (all keys optional except body):
  {"mode": "clipping", "dur": 3.0,
   "bg": "path/to/broll.mp4" | "photo.jpg" | "paper" | "#141414", "bg_start": 12.4, "bg_vf": "eq=brightness=-0.05", "bg_dim": 0.15,
   "outlet": "CTECH", "date": "Oct 1, 2026 · Reported", "body": "Nebius is buying it for up to $150 million",
   "quote": false, "body_size": 56, "width": 880, "y": 0.60, "tilt": -1.5, "in": 0.15, "grid": true,
   "hl": [{"text": "$150 million", "t": 1.0, "frames": 9}], "hl_color": "#E59090",
   "circle": {"text": "$150 million", "t": 2.0, "frames": 10}, "underline": {"text": "Nebius", "t": 1.6, "frames": 10},
   "mark_color": "#D42A1E", "zoom": [1.0, 0.95]}
LEDGER spec:
  {"mode": "ledger", "dur": 4.2, "bg": "wood", "title": "THE TRUCK, YEAR ONE",
   "rows": [["Truck", "$45,000"], ["Transport to Austin", "$3,000"], [], ["Total costs", "$66,000"]],
   "big": "+$4,000", "big_label": "Projected profit",
   "hl": [{"text": "$66,000", "t": 0.5}], "hl_color": "#E5432B", "circle": {"text": "+$4,000", "t": 3.1, "pad": 40},
   "camera": [[0, 0.30, 0.22, 2.0], [1.4, 0.70, 0.45, 2.0], [2.6, 0.5, 0.52, 0.86]]}   # [t, x, y (paper 0..1), z (paper width / frame width)]
Times are seconds from the clip start. Highlight/circle/underline "text" must appear in the body/rows (punctuation ignored).
Captions are meant to be OFF over this clip (the clipping is the caption).
"""
import math, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from fxlib import (W, H, FPS, font, rgb, ramp, ease_out, ease_io, clamp, load_spec, paper, wood, vignette, torn_edge, Background,
                   Encoder, text_w, draw_spaced, wrap_words, find_phrase, hand_ellipse, stroke, place, shadow_of, with_alpha,
                   Doc, draw_items, wipe)

DEF = dict(mode="clipping", dur=3.0, bg="paper", bg_start=0.0, bg_vf="", bg_dim=0.0, outlet="", date="", body="", quote=False,
           body_size=56, width=880, y=0.60, tilt=-1.5, grid=True, hl=[], hl_color=None, circle=None, underline=None,
           mark_color="#D42A1E", zoom=None, title="", rows=[], big="", big_label="", camera=None, seed=7, crf=16)
SS = 2                                                     # clipping is drawn at 2x and box-reduced: crisp small type


def marks(spec, doc, t, d, scale_px, off=(0, 0)):
    """highlights (behind text) are drawn by the caller; this draws ellipse + underline (over text)."""
    mc = rgb(spec["mark_color"], 255)
    for key in ("circle", "underline"):
        m = spec.get(key)
        if not m:
            continue
        fr = m.get("frames", 10)
        prog = ease_io(ramp(t, m["t"], fr / FPS))
        if prog <= 0:
            continue
        rects = doc.boxes(m["text"], pad_x=0, top=0.12, bot=1.02)
        x0 = min(r[0] for r in rects) - off[0]; x1 = max(r[2] for r in rects) - off[0]
        y0 = min(r[1] for r in rects) - off[1]; y1 = max(r[3] for r in rects) - off[1]
        wpx = m.get("width", 6) * scale_px
        if key == "circle":
            pad = m.get("pad", 14) * scale_px
            pts = hand_ellipse((x0 + x1) / 2, (y0 + y1) / 2, (x1 - x0) / 2 * 1.15 + pad, (y1 - y0) / 2 * 1.38 + pad * 0.5, prog, seed=spec["seed"])
        else:
            n = 40; yb = y1 + 6 * scale_px
            pts = [(x0 - 6 * scale_px + (x1 - x0 + 12 * scale_px) * k / n,
                    yb + 3 * scale_px * math.sin(k / n * 5.5) + (k / n) * 4 * scale_px) for k in range(int(n * prog) + 1)]
        stroke(d, pts, mc, wpx)


# ------------------------------------------------------------------ CLIPPING
def build_clipping(spec):
    S = SS
    pw = int(spec["width"] * S); mx = int(46 * S)
    hd = Image.new("L", (1, 1)); dd = ImageDraw.Draw(hd)
    doc = Doc()
    y = int(36 * S)
    hs = int(30 * S)
    if spec["outlet"] or spec["date"]:
        doc.text(spec["outlet"].upper(), mx, y, "serif-b", hs, (40, 38, 36), spacing=int(4 * S), words=False)
        if spec["date"]:
            fi = font("serif-i", int(hs * 1.05))
            doc.text(spec["date"], pw - mx - text_w(dd, spec["date"], fi), y - 2 * S, "serif-i", int(hs * 1.05), (70, 66, 60), words=False)
        y += int(hs * 1.45)
        rule_y = y; y += int(26 * S)
    else:
        rule_y = None
    bs = int(spec["body_size"] * S)
    body = spec["body"]
    if spec["quote"]:
        body = "“" + body.strip("\"“”") + "”"
    lines = wrap_words(dd, body, font("serif", bs), pw - 2 * mx)
    lh = int(bs * 1.22)
    for ln, words in enumerate(lines):
        doc.text(" ".join(w[0] for w in words), mx, y, "serif", bs, (20, 19, 18), line=ln)
        y += lh
    ph = y + int(40 * S)
    # paper with a straight top and a torn bottom edge
    pad = int(60 * S)
    pap = paper(pw, ph, tint=(242, 240, 235), seed=spec["seed"], grain=3.0, blotch=4.0).convert("RGBA")
    if spec["grid"]:
        g = ImageDraw.Draw(pap); step = int(38 * S)
        for gx in range(0, pw, step):
            g.line([(gx, 0), (gx, ph)], fill=(205, 205, 205, 255), width=1)
        for gy in range(0, ph, step):
            g.line([(0, gy), (pw, gy)], fill=(205, 205, 205, 255), width=1)
        pap = Image.blend(paper(pw, ph, tint=(242, 240, 235), seed=spec["seed"], grain=3.0, blotch=4.0).convert("RGBA"), pap, 0.35)
    if rule_y is not None:
        ImageDraw.Draw(pap).line([(mx, rule_y), (pw - mx, rule_y)], fill=(120, 116, 110, 255), width=max(2, int(1.3 * S)))
    edge = torn_edge(pw, amp=10 * S, seed=spec["seed"])
    al = np.full((ph, pw), 255, np.uint8)
    yy = np.arange(ph)[:, None]
    al[yy > (ph - 12 * S + edge[None, :])] = 0
    pap.putalpha(Image.fromarray(al))
    world = Image.new("RGBA", (pw + 2 * pad, ph + 2 * pad), (0, 0, 0, 0))
    world.alpha_composite(pap, (pad, pad))
    sh = shadow_of(world, blur=14 * S, offset=(0, 10 * S), opacity=0.5)
    # shift the doc into world coords
    doc.items = [(s, x + pad, yv + pad, fn, size, fill, sp) for (s, x, yv, fn, size, fill, sp) in doc.items]
    doc.words = [(wd, x0 + pad, yv + pad, x1 + pad, s, ln) for (wd, x0, yv, x1, s, ln) in doc.words]
    return doc, world, sh


def render_clipping(spec, out):
    doc, world, sh = build_clipping(spec)
    bg = Background(spec["bg"], spec["bg_start"], spec["dur"], spec["bg_vf"], spec["bg_dim"], seed=spec["seed"])
    enc = Encoder(out, spec["crf"])
    hlc = rgb(spec["hl_color"] or "#E59090", 235)
    t_in = spec.get("in", 0.15)
    z0, z1 = (spec["zoom"] or [1.0, 1.0])
    N = round(spec["dur"] * FPS)
    for i in range(N):
        t = i / FPS
        fr = bg.frame(i).convert("RGBA")
        k = (t - t_in) * FPS                                  # frames since entry
        if k >= 0:
            pa = 0.3 + 0.7 * clamp(k / 4)                     # panel 30 -> 100 % over 4 frames
            ta = clamp((k - 4) / 3)                           # text over the next 3
            zs = 1.04 - 0.04 * ease_out(k / 4)
            zz = z0 + (z1 - z0) * ease_io(t / spec["dur"])
            frame_world = world.copy()
            d = ImageDraw.Draw(frame_world)
            for h in spec["hl"] or []:
                prog = ramp(t, h["t"], h.get("frames", 9) / FPS)
                if prog > 0:
                    wipe(d, doc.boxes(h["text"], pad_x=0.08, top=0.16, bot=1.10), prog, rgb(h.get("color") or hlc[:3], 235))
            tl = Image.new("RGBA", world.size, (0, 0, 0, 0))
            draw_items(tl, doc, ta)
            frame_world.alpha_composite(tl)
            if ta >= 1:
                marks(spec, doc, t, ImageDraw.Draw(frame_world), SS)
            frame_world = Image.alpha_composite(sh, frame_world)
            sc = zs * zz / SS
            lay = place(frame_world, world.width / 2, world.height / 2, sc, spec["tilt"], W / 2, H * spec["y"])
            fr.alpha_composite(with_alpha(lay, pa))
        enc.write(fr)
    bg.close(); enc.close()


# ------------------------------------------------------------------ LEDGER
def build_ledger(spec):
    pw, ph = 2000, 2600
    doc = Doc(); dd = ImageDraw.Draw(Image.new("L", (1, 1)))
    mx = 150; y = 190; rs = 78; ln = 0
    ink = (28, 26, 26)
    if spec["title"]:
        doc.text(spec["title"], mx, y, "mono-b", 86, ink, line=ln); ln += 1; y += 190
    for row in spec["rows"]:
        if not row:
            y += int(rs * 0.9); continue
        doc.text(row[0], mx, y, "mono-b", rs, ink, line=ln)
        if len(row) > 1:
            f = font("mono-b", rs)
            doc.text(row[1], pw - mx - text_w(dd, row[1], f), y, "mono-b", rs, ink, line=ln + 1000)
        ln += 1; y += int(rs * 1.55)
    if spec["big"]:
        y += 120; bs = 250
        f = font("mono-b", bs); bw = text_w(dd, spec["big"], f)
        doc.text(spec["big"], (pw - bw) / 2, y, "mono-b", bs, ink, line=5000); y += int(bs * 1.12)
        if spec["big_label"]:
            f2 = font("mono-b", 64); doc.text(spec["big_label"], (pw - text_w(dd, spec["big_label"], f2)) / 2, y, "mono-b", 64, ink, line=5001)
            y += 130
    ph = max(ph, y + 200)
    pap = vignette(paper(pw, ph, tint=(240, 238, 232), seed=spec["seed"]), 0.12).convert("RGBA")
    # the desk: paper sits in the middle of a wood (or given) world twice its size
    Wd, Hd = int(pw * 1.6), ph + 2000
    desk = (wood(Wd, Hd, seed=spec["seed"]) if spec["bg"] in ("wood", "paper", None, "") else
            Image.new("RGB", (Wd, Hd), rgb(spec["bg"])) if str(spec["bg"]).startswith("#") else
            Image.open(spec["bg"]).convert("RGB").resize((Wd, Hd), Image.LANCZOS)).convert("RGBA")
    ox, oy = (Wd - pw) // 2, (Hd - ph) // 2
    tmp = Image.new("RGBA", (Wd, Hd), (0, 0, 0, 0)); tmp.alpha_composite(pap, (ox, oy))
    desk.alpha_composite(shadow_of(tmp, blur=30, offset=(0, 26), opacity=0.55))
    desk.alpha_composite(pap, (ox, oy))
    doc.items = [(s, x + ox, yv + oy, fn, size, fill, sp) for (s, x, yv, fn, size, fill, sp) in doc.items]
    doc.words = [(wd, x0 + ox, yv + oy, x1 + ox, s, l) for (wd, x0, yv, x1, s, l) in doc.words]
    # ink texture for the typewriter: a fixed mask that eats a little of every glyph
    rng = np.random.default_rng(spec["seed"])
    n = rng.random((Hd // 3 + 1, Wd // 3 + 1)).astype(np.float32)
    ink_mask = Image.fromarray((np.clip(0.62 + 0.5 * n, 0, 1) * 255).astype(np.uint8)).resize((Wd, Hd), Image.NEAREST).filter(ImageFilter.GaussianBlur(1.2))
    return doc, desk, (ox, oy, pw, ph), ink_mask


def cam_at(keys, t):
    if t <= keys[0][0]:
        return keys[0][1:]
    for a, b in zip(keys, keys[1:]):
        if t <= b[0]:
            u = ease_io((t - a[0]) / max(1e-6, b[0] - a[0]))
            return [a[j] + (b[j] - a[j]) * u for j in (1, 2, 3)]
    return keys[-1][1:]


def render_ledger(spec, out):
    doc, world, (ox, oy, pw, ph), ink_mask = build_ledger(spec)
    D = spec["dur"]
    keys = spec["camera"] or [[0, 0.30, 0.24, 2.0], [D * 0.35, 0.66, 0.42, 1.9], [D * 0.62, 0.5, 0.5, 1.04], [D, 0.5, 0.5, 0.98]]
    hlc = rgb(spec["hl_color"] or "#E5432B")
    enc = Encoder(out, spec["crf"])
    # text layer once (static), highlight boxes go between paper and ink
    txt = Image.new("RGBA", world.size, (0, 0, 0, 0)); draw_items(txt, doc)
    a = np.asarray(txt.split()[3], np.float32) * (np.asarray(ink_mask, np.float32) / 255)
    txt.putalpha(Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)))
    N = round(D * FPS)
    tilt = spec.get("tilt", -1.0)
    for i in range(N):
        t = i / FPS
        x, y, z = cam_at(keys, t)
        sc = z * W / pw
        cx, cy = ox + x * pw, oy + y * ph
        # only the part of the world the camera sees (rotation-safe half-diagonal + margin)
        r = (math.hypot(W, H) / 2) / sc + 40
        bx0, by0 = int(max(0, cx - r)), int(max(0, cy - r))
        bx1, by1 = int(min(world.width, cx + r)), int(min(world.height, cy + r))
        fw = world.crop((bx0, by0, bx1, by1)); d = ImageDraw.Draw(fw); off = (bx0, by0)
        for h in spec["hl"] or []:
            prog = ramp(t, h["t"], h.get("frames", 12) / FPS)
            if prog > 0:
                wipe(d, doc.boxes(h["text"], pad_x=0.12, top=-0.02, bot=1.10), prog, rgb(h.get("color") or hlc), off)
        fw.alpha_composite(txt.crop((bx0, by0, bx1, by1)))
        marks(spec, doc, t, ImageDraw.Draw(fw), 2.2, off)
        enc.write(place(fw.convert("RGB"), cx - bx0, cy - by0, sc, tilt, W / 2, H / 2, fill=(60, 32, 18)))
    enc.close()


if __name__ == "__main__":
    spec, out = load_spec(sys.argv[1:], DEF)
    (render_ledger if spec["mode"] == "ledger" else render_clipping)(spec, out)
