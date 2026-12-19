# v2seg.py - JSWM V2 segments and overlays. Imports Iman V5's renderer (v5seg.py) and adds what V2 needs:
#   segs:  photocard  a real photo as a white-bordered print on a blurred, darkened copy of itself: pop-in (0.85 -> 1.04 -> 1.0
#                     over 8 frames), slow push, optional camera move onto a point (the swastika patch), a red circle drawing
#                     round it, camera shakes on hits
#          snap       his A-roll with the Erez zoom flow: a 4-frame snap zoom on the word, then a slow drift; shakes on hits
#          flurry     photos that POP in (0.8 -> 1.05 -> 1 over 5 frames) as prints, hold, then SWIPE out sideways with a
#                     motion blur while the next pops in; directions alternate
#          phone      his @talthetraveler profile in a phone: rises in, the grid scrolls, a tile flies out to full screen
#                     and becomes his real footage
#          pins2      the premium map: charcoal with a grid + vignette, the country lit with a glow, a camera move into it,
#                     pins that drop with a pulse ring, labels typed on, a flag sticker with a shadow
#          video      render-seg's cover crop + push, then (grain: true) a light film grain + vignette for news footage
#   fx:    redbox2    SA red box: the box wipes in left -> right over 5 frames, then the text snaps in with an overshoot;
#                     soft shadow, a 1-3 deg tilt per box
#          clip       a real article screenshot as a torn clipping with a shadow, sliding in; a gold #FACC27 highlighter
#                     wipes over the spoken words
#          pill       the credit: small caps in a semi-transparent dark pill (one position/size/style for every credit)
#          sticker    a PNG that pops in with an overshoot and a soft glow (symbols, the emblem, flags)
import importlib.util, json, math, os, random, subprocess, sys
from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageEnhance, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
sp = importlib.util.spec_from_file_location("v5", os.path.join(HERE, "v5seg.py"))
V5 = importlib.util.module_from_spec(sp); sp.loader.exec_module(V5)
RS = V5.RS
W, H, FPS = 1080, 1920, 30
P = V5.P
GOLD = (250, 204, 39)
RED = (227, 30, 36)
CHAR = (21, 21, 21)
font = V5.font
ease_out, back_out, writer, Reader = V5.ease_out, V5.back_out, V5.writer, V5.Reader


def smooth(a):
    a = max(0.0, min(1.0, a)); return a * a * (3 - 2 * a)


def pop_scale(f, n=8, a=0.85, over=1.04):
    """0.85 -> 1.04 -> 1.0 over n frames (first half up, second half settle)"""
    if f >= n:
        return 1.0
    h = n / 2
    return a + (over - a) * smooth(f / h) if f < h else over + (1.0 - over) * smooth((f - h) / h)


def shake_off(t, hits, amp=14):
    dx = dy = 0.0
    for th in hits or []:
        u = t - th
        if 0 <= u < 0.22:
            k = amp * (1 - u / 0.22)
            dx += k * math.sin(u * 95); dy += k * math.cos(u * 77)
    return dx, dy


def camera(img, z, focus=(540, 960), target=(540, 960), dx=0, dy=0):
    """scale the frame by z about `focus`, landing `focus` on `target` (+ shake)"""
    if abs(z - 1) < 1e-4 and focus == target and not dx and not dy:
        return img
    # output (x,y) <- input ((x - target - d) / z + focus)
    a = 1 / z
    c = focus[0] - (target[0] + dx) * a
    f = focus[1] - (target[1] + dy) * a
    return img.transform((W, H), Image.AFFINE, (a, 0, c, 0, a, f), resample=Image.BILINEAR)


def print_card(im, w, border=22, tilt=0.0, shadow=True):
    k = w / im.width
    im = im.resize((int(w), int(im.height * k)), Image.LANCZOS).convert("RGBA")
    c = Image.new("RGBA", (im.width + 2 * border, im.height + 2 * border), (255, 255, 255, 255))
    c.alpha_composite(im, (border, border))
    if tilt:
        c = c.rotate(tilt, resample=Image.BICUBIC, expand=True)
    return V5.shadowed(c, r=24, a=0.6, dy=20) if shadow else c


def blur_bg(im, dim=0.38):
    sw, sh = im.size
    k = max(W / sw, H / sh)
    b = im.convert("RGB").resize((int(sw * k) + 2, int(sh * k) + 2), Image.BILINEAR)
    b = b.crop(((b.width - W) // 2, (b.height - H) // 2, (b.width - W) // 2 + W, (b.height - H) // 2 + H))
    b = b.resize((W // 8, H // 8)).filter(ImageFilter.GaussianBlur(6)).resize((W, H), Image.BILINEAR)
    return ImageEnhance.Brightness(b).enhance(dim).convert("RGBA")


def vignette(strength=0.55):
    v = Image.new("L", (W // 4, H // 4), 0); d = ImageDraw.Draw(v)
    for i in range(60):
        a = i / 60
        d.ellipse([-W // 8 + i * 2, -H // 8 + i * 3, W // 4 + W // 8 - i * 2, H // 4 + H // 8 - i * 3], fill=int(255 * a))
    v = v.filter(ImageFilter.GaussianBlur(12)).resize((W, H), Image.BILINEAR)
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); lay.putalpha(v.point(lambda x: int((255 - x) * strength)))
    return lay


VIG = None


# ------------------------------------------------------------------ photocard
def render_photocard(s, out):
    global VIG
    VIG = VIG or vignette(0.5)
    n = int(round(s["dur"] * FPS))
    src = Image.open(s["src"]).convert("RGB")
    if s.get("crop"):
        src = src.crop(tuple(s["crop"]))
    bg = blur_bg(src, s.get("dim", 0.38)); bg.alpha_composite(VIG)
    cw = s.get("w", 900); border = 22; tilt = s.get("tilt", -2.0)
    k = cw / src.width
    base = src.resize((int(cw), int(src.height * k)), Image.LANCZOS).convert("RGBA")
    cy = s.get("cy", 900)
    circ = s.get("circle")                       # {"at", "dur", "xy": [px in src], "r": px in src}
    zt = s.get("zoomTo")                         # {"at", "dur", "z", "xy": [px in src], "target": [x, y]}
    p = writer(out)
    cache = None
    for f in range(n):
        t = f / FPS
        draw_circle = circ and t >= circ["at"]
        if cache is None or draw_circle:
            im = base.copy()
            if draw_circle:
                a = ease_out((t - circ["at"]) / circ.get("dur", 0.3))
                cx_, cy_ = circ["xy"][0] * k, circ["xy"][1] * k; r = circ["r"] * k
                ImageDraw.Draw(im).arc([cx_ - r, cy_ - r, cx_ + r, cy_ + r], -90, -90 + 360 * a, fill=RED + (255,), width=max(6, int(9 * cw / 900)))
            card = Image.new("RGBA", (im.width + 2 * border, im.height + 2 * border), (255, 255, 255, 255))
            card.alpha_composite(im, (border, border))
            card = V5.shadowed(card.rotate(tilt, resample=Image.BICUBIC, expand=True), r=26, a=0.65, dy=22)
            if not draw_circle:
                cache = card
        else:
            card = cache
        fr = bg.copy()
        sc = pop_scale(f) if s.get("pop", True) else 1.0
        c = card if abs(sc - 1) < 1e-3 else card.resize((int(card.width * sc), int(card.height * sc)), Image.BILINEAR)
        fr.alpha_composite(c, (int(540 - c.width / 2), int(cy - c.height / 2)))
        # camera: slow push, then (optionally) the move onto a point of the photo
        z = 1.0 + s.get("push", 0.05) * f / max(1, n - 1)
        focus = target = (540, cy)
        if zt and t >= zt["at"]:
            a = smooth((t - zt["at"]) / zt.get("dur", 0.35))
            # the point's position on the frame (card centred at (540, cy), rotated by tilt about its centre)
            px, py = (zt["xy"][0] * k - base.width / 2), (zt["xy"][1] * k - base.height / 2)
            th = math.radians(-tilt)
            rx, ry = px * math.cos(th) - py * math.sin(th), px * math.sin(th) + py * math.cos(th)
            pt = (540 + rx, cy + ry)
            focus = (540 + (pt[0] - 540) * a, cy + (pt[1] - cy) * a)
            target = (540 + (zt["target"][0] - 540) * a, cy + (zt["target"][1] - cy) * a)
            z = z * (1 + (zt["z"] - 1) * a)
        dx, dy = shake_off(t, s.get("shake"))
        img = camera(fr, z, focus, target, dx, dy).convert("RGB")
        bl = s.get("bloom") or []                 # the reveal's white flash, faded INSIDE the shot (a separate white frame
        if f < len(bl):                           # scored as a 0.03 s micro-shot in qa-gate's flash_cuts)
            img = Image.blend(img, Image.new("RGB", (W, H), (255, 255, 255)), bl[f])
        p.stdin.write(img.tobytes())
    p.stdin.close(); p.wait()


# ------------------------------------------------------------------ snap (Erez zoom flow on his A-roll)
def render_snap(s, out):
    n = int(round(s["dur"] * FPS))
    r = Reader(os.path.join(P, s["film"]), s["ss"], n, "fps=30")
    keys = s["keys"]                              # [[t, z, dur]] : at t (seg time) ease to z over dur (snap = 4 frames)
    fy = s.get("y", 0.36)
    p = writer(out)
    for f in range(n):
        t = f / FPS
        im = r.next().convert("RGB")
        z = s.get("z0", 1.0)
        for kt, kz, kd in keys:
            if t >= kt:
                z = z + (kz - z) * smooth((t - kt) / max(kd, 1e-3))
        z *= 1 + s.get("drift", 0.03) * f / max(1, n - 1)
        dx, dy = shake_off(t, s.get("shake"), 10)
        cw, ch = W / z, H / z
        x0 = (W - cw) / 2 - dx / z; y0 = max(0, min(H - ch, H * fy - ch / 2)) - dy / z
        img = im.transform((W, H), Image.EXTENT, (x0, y0, x0 + cw, y0 + ch), resample=Image.BILINEAR)
        p.stdin.write(img.tobytes())
    p.stdin.close(); p.wait()


def render_snap4k(s, out, spec):
    """FINAL master: the same snap zoom as render_snap, but every frame is cut from the 2160x3840 SOURCE through the look chain
    (base beat framing + snap zoom + shake composed into ONE crop) and scaled DOWN to 1080x1920 with lanczos."""
    cfg = json.load(open(os.path.join(P, "edit.json"), encoding="utf-8"))
    beats = cfg["beats"]; t, starts = 0.0, []
    for b in beats:
        starts.append(t); t += round((b[2] - b[1]) * 30) / 30
    n_ = max(i for i in range(len(beats)) if starts[i] <= s["t"] + 1e-6)
    b = beats[n_]; push = b[6]; zb = push["z"][0]; byf = push.get("y", 0.36)
    if zb > 1.001:
        bw, bh = int(2160 / zb) // 2 * 2, int(3840 / zb) // 2 * 2
        bx = (2160 - bw) // 2; by = int(max(0, min(3840 - bh, 3840 * byf - bh / 2))) // 2 * 2
    else:
        bw, bh, bx, by = 2160, 3840, 0, 0
    sx, sy = bw / W, bh / H
    src_t = b[1] + (s["t"] - starts[n_])
    n = int(round(s["dur"] * FPS))
    look = open(os.path.join(P, "tools", "look.txt")).read().strip()
    # the SAME source frames the A-roll uses: absolute timestamps (-copyts) on the source's 30 fps grid, then the frame the
    # A-roll's trim picked (first frame at or after the beat's in-point) plus this segment's offset into the beat
    OFF = {int(k): v for k, v in json.load(open(os.path.join(P, "_review", "aroll_final_offsets.json"))).items()}
    # the SAME frame selection as tools/aroll_final.py (verified frame-for-frame against V4): one decode from the start of
    # the source on its 30 fps grid, trimmed at the beat's in-point (+ the measured beat offset) + this segment's offset.
    # (Input seeks landed 1 frame off on 2 of 8 snaps, and a timestamp trim after a seek returned wrong frames.)
    T = b[1] + OFF.get(n_, 0) / 30
    m = round(s["t"] * 30) - round(starts[n_] * 30)
    pr = subprocess.Popen(["ffmpeg", "-v", "error", "-i", os.path.join(P, "IMG_2872.MOV"), "-map", "0:v:0",
                           "-vf", f"fps=30,trim=start={T:.4f},setpts=PTS-STARTPTS,trim=start_frame={m},setpts=PTS-STARTPTS," + look + ",format=rgb24",
                           "-frames:v", str(n + 1), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    keys = s["keys"]; fy = s.get("y", 0.36)
    p = writer(out)
    last = None
    for f in range(n):
        raw = pr.stdout.read(2160 * 3840 * 3)
        if len(raw) == 2160 * 3840 * 3:
            last = Image.frombytes("RGB", (2160, 3840), raw)
        t = f / FPS
        z = s.get("z0", 1.0)
        for kt, kz, kd in keys:
            if t >= kt:
                z = z + (kz - z) * smooth((t - kt) / max(kd, 1e-3))
        z *= 1 + s.get("drift", 0.03) * f / max(1, n - 1)
        dx, dy = shake_off(t, s.get("shake"), 10)
        cw, ch = W / z, H / z
        x0 = (W - cw) / 2 - dx / z; y0 = max(0, min(H - ch, H * fy - ch / 2)) - dy / z
        box = [bx + x0 * sx, by + y0 * sy, bx + (x0 + cw) * sx, by + (y0 + ch) * sy]
        # a shake near the frame edge would reach past the 4K picture: shift the window back inside (the 1080 version
        # filled that sliver with black for a frame or two)
        for i0, lim in ((0, 2160), (1, 3840)):
            if box[i0] < 0:
                box[i0 + 2] -= box[i0]; box[i0] = 0.0
            if box[i0 + 2] > lim:
                box[i0] -= box[i0 + 2] - lim; box[i0 + 2] = float(lim)
        img = last.resize((W, H), Image.LANCZOS, box=box)
        p.stdin.write(img.tobytes())
    pr.stdout.close(); pr.wait()
    p.stdin.close(); p.wait()


# ------------------------------------------------------------------ flurry (pop in, swipe out)
def _load(it):
    if it.get("ss") is not None:
        raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(it["ss"]), "-i", it["src"], "-frames:v", "1", "-f", "image2pipe", "-vcodec", "png", "-"],
                             capture_output=True).stdout
        import io
        im = Image.open(io.BytesIO(raw)).convert("RGB")
    else:
        im = Image.open(it["src"]).convert("RGB")
    if it.get("crop"):
        im = im.crop(tuple(it["crop"]))
    return im


def render_flurry(s, out):
    global VIG
    VIG = VIG or vignette(0.5)
    n = int(round(s["dur"] * FPS))
    items = s["items"]; per = s["dur"] / len(items)
    rnd = random.Random(7)
    cards = []
    for i, it in enumerate(items):
        im = _load(it)
        wmax, hmax = it.get("w", 820), 1180
        k = min(wmax / im.width, hmax / im.height)
        cards.append(print_card(im, im.width * k, border=20, tilt=rnd.uniform(-4, 4)))
    bgs = [Image.new("RGBA", (W, H), CHAR + (255,))]
    p = writer(out)
    for f in range(n):
        t = f / FPS
        i = min(len(items) - 1, int(t / per))
        fr = Image.new("RGBA", (W, H), CHAR + (255,)); fr.alpha_composite(VIG)
        for j in (i - 1, i):                     # the previous card swipes out while this one pops in
            if j < 0:
                continue
            tj = t - j * per                      # time since card j started
            c = cards[j]
            fj = int(round(tj * FPS))
            sc = pop_scale(fj, 5, 0.8, 1.05)
            dx = 0
            out_at = per - 0.07                   # the swipe starts 2 frames before the next card
            if tj > out_at:
                a = (tj - out_at) / 0.13
                dx = (1 if j % 2 == 0 else -1) * 1400 * a ** 2
                if j == i and i == len(items) - 1:
                    dx = 0                        # the last card stays (the cut takes it)
            cc = c if abs(sc - 1) < 1e-3 else c.resize((int(c.width * sc), int(c.height * sc)), Image.BILINEAR)
            if abs(dx) > 30:
                cc = cc.filter(ImageFilter.BoxBlur(min(30, abs(dx) / 30)))
            fr.alpha_composite(cc, (int(540 - cc.width / 2 + dx), int(s.get("cy", 900) - cc.height / 2)))
        p.stdin.write(fr.convert("RGB").tobytes())
    p.stdin.close(); p.wait()


# ------------------------------------------------------------------ phone (his Instagram)
def render_phone(s, out):
    global VIG
    VIG = VIG or vignette(0.5)
    n = int(round(s["dur"] * FPS))
    sw_, sh_ = 640, s.get("screenH", 1100)        # screen (the column is ~1318 px: a 1100 screen leaves room to scroll)
    head = Image.open(s["header"]).convert("RGB")
    # clean the logged-in desktop UI: cover the "Edit profile / View archive" row and the note bubble with the page white
    hd = ImageDraw.Draw(head)
    for r in s.get("cover", []):
        hd.rectangle(r, fill=(255, 255, 255))
    grids = [Image.open(g).convert("RGB") for g in s["grids"]]
    k = sw_ / head.width
    col = Image.new("RGB", (sw_, int(head.height * k) + sum(int(g.height * sw_ / g.width) for g in grids)), (255, 255, 255))
    y = 0
    col.paste(head.resize((sw_, int(head.height * k)), Image.LANCZOS), (0, 0)); y = int(head.height * k)
    for g in grids:
        gg = g.resize((sw_, int(g.height * sw_ / g.width)), Image.LANCZOS); col.paste(gg, (0, y)); y += gg.height
    # the phone body
    bez = 26
    phone = Image.new("RGBA", (sw_ + 2 * bez, sh_ + 2 * bez), (0, 0, 0, 0))
    ImageDraw.Draw(phone).rounded_rectangle([0, 0, phone.width - 1, phone.height - 1], 78, fill=(12, 12, 14, 255))
    mask = Image.new("L", (sw_, sh_), 0); ImageDraw.Draw(mask).rounded_rectangle([0, 0, sw_ - 1, sh_ - 1], 56, fill=255)
    bg = Image.new("RGBA", (W, H), CHAR + (255,))
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(glow).ellipse([140, 360, 940, 1560], fill=GOLD + (70,))
    bg.alpha_composite(glow.filter(ImageFilter.GaussianBlur(120))); bg.alpha_composite(VIG)
    scroll = s["scroll"]                          # [t0, t1, px]
    fly = s.get("fly")                            # {"at", "rect": [x, y, w, h] in col px, "clip": {...}}
    clipr = None
    if fly:
        fl = fly["clip"]
        clipr = Reader(fl["src"], fl["ss"], int(round((s["dur"] - fly["at"]) * FPS)) + 4, "fps=30," + RS.cover_vf(*RS.probe(fl["src"]), fl.get("x", 0.5), fl.get("y", 0.5), *fl.get("z", [1.0, 1.06]), int(round((s["dur"] - fly["at"]) * FPS))))
    p = writer(out)
    for f in range(n):
        t = f / FPS
        a = smooth((t - scroll[0]) / (scroll[1] - scroll[0]))
        off = int(scroll[2] * a)
        scr = col.crop((0, off, sw_, off + sh_)).convert("RGBA"); scr.putalpha(mask)
        ph = phone.copy(); ph.alpha_composite(scr, (bez, bez))
        ph = V5.shadowed(ph, r=30, a=0.7, dy=26)
        e = smooth(t / 0.35)
        sc = 0.9 + 0.1 * e
        phy = 980 + 500 * (1 - e)
        fr = bg.copy()
        c = ph.resize((int(ph.width * sc), int(ph.height * sc)), Image.BILINEAR)
        fr.alpha_composite(c, (int(540 - c.width / 2), int(phy - c.height / 2)))
        if fly and t >= fly["at"]:
            u = smooth((t - fly["at"]) / 0.3)
            fx, fy_, fw, fh = fly["rect"]
            # the tile's place on the frame now
            sx = 540 - c.width / 2 + (60 * sc) + fx * sc
            sy = phy - c.height / 2 + (60 * sc) + (fy_ - off) * sc
            x0 = sx * (1 - u); y0 = sy * (1 - u); x1 = (sx + fw * sc) * (1 - u) + W * u; y1 = (sy + fh * sc) * (1 - u) + H * u
            vid = clipr.next()
            if vid is not None:
                tile = vid.resize((max(2, int(x1 - x0)), max(2, int(y1 - y0))), Image.BILINEAR).convert("RGBA")
                fr.alpha_composite(tile, (int(x0), int(y0)))
        p.stdin.write(fr.convert("RGB").tobytes())
    p.stdin.close(); p.wait()


# ------------------------------------------------------------------ pins2 (the premium map)
def _map_layer(bbox, box, lit, land=(46, 48, 54), edge=(70, 74, 82)):
    """land + lit country on transparent, equirectangular over `bbox` into `box`"""
    lon0, lon1, lat0, lat1 = bbox; x0, y0, w, h = box
    Pf = lambda lon, lat: (x0 + (lon - lon0) / (lon1 - lon0) * w, y0 + (lat1 - lat) / (lat1 - lat0) * h)
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for poly in RS._all_polys():
        pts = [Pf(a, b) for a, b in poly]
        if all(q[0] < -300 or q[0] > W + 300 for q in pts) or all(q[1] < -300 or q[1] > H + 300 for q in pts):
            continue
        d.polygon(pts, fill=land + (255,), outline=edge + (255,))
    litl = None
    if lit:
        litl = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dl = ImageDraw.Draw(litl)
        for poly in RS._country_poly(lit):
            dl.polygon([Pf(a, b) for a, b in poly], fill=RED + (255,), outline=(255, 120, 110, 255))
    return lay, litl, Pf


def render_pins2(s, out):
    global VIG
    VIG = VIG or vignette(0.6)
    n = int(round(s["dur"] * FPS))
    bg = Image.new("RGBA", (W, H), CHAR + (255,)); d = ImageDraw.Draw(bg)
    for gx in range(0, W, 60):
        d.line([(gx, 0), (gx, H)], fill=(32, 32, 34, 255), width=1)
    for gy in range(0, H, 60):
        d.line([(0, gy), (W, gy)], fill=(32, 32, 34, 255), width=1)
    b0, b1 = s["bbox0"], s["bbox1"]
    fl = {k_: V5.flag_img(f["src"], f.get("w", 170)) for k_, f in s.get("flags", {}).items()}
    fp = font("Montserrat.ttf", s.get("labelSize", 36), "ExtraBold")
    p = writer(out)
    for f in range(n):
        t = f / FPS
        a = smooth(t / s.get("move", s["dur"] * 0.8))
        # interpolate the view (centre + span, geometric on span)
        c0 = ((b0[0] + b0[1]) / 2, (b0[2] + b0[3]) / 2); c1 = ((b1[0] + b1[1]) / 2, (b1[2] + b1[3]) / 2)
        sp0, sp1 = (b0[1] - b0[0]), (b1[1] - b1[0])
        span = sp0 * (sp1 / sp0) ** a; cx = c0[0] + (c1[0] - c0[0]) * a; cy = c0[1] + (c1[1] - c0[1]) * a
        asp = (b1[3] - b1[2]) / (b1[1] - b1[0])
        bb = [cx - span / 2, cx + span / 2, cy - span * asp / 2, cy + span * asp / 2]
        lay, litl, Pf = _map_layer(bb, s["box"], s.get("lit"))
        fr = bg.copy(); fr.alpha_composite(lay)
        if litl is not None and t >= s.get("litAt", 0.1):
            q = min(1.0, (t - s.get("litAt", 0.1)) / 0.25)
            glow = litl.filter(ImageFilter.GaussianBlur(22))
            for _ in range(2):
                fr.alpha_composite(Image.blend(Image.new("RGBA", (W, H), (0, 0, 0, 0)), glow, q))
            fr.alpha_composite(Image.blend(Image.new("RGBA", (W, H), (0, 0, 0, 0)), litl, q))
        dd = ImageDraw.Draw(fr)
        for pin in s.get("pins", []):
            if t < pin["at"]:
                continue
            u = t - pin["at"]
            x, y = Pf(*pin["ll"])
            drop = 1 - ease_out(u / 0.22)
            py = y - 70 * drop
            # pulse ring
            for ring in (0, 0.45):
                v = (u - ring) % 0.9
                if u >= ring:
                    rr = 14 + 46 * (v / 0.9); al = int(200 * (1 - v / 0.9))
                    dd.ellipse([x - rr, y - rr, x + rr, y + rr], outline=GOLD + (al,), width=4)
            dd.ellipse([x - 21, py - 21, x + 21, py + 21], fill=(255, 255, 255, 255))
            dd.ellipse([x - 14, py - 14, x + 14, py + 14], fill=RED + (255,))
            lab = pin.get("label")
            if lab and u >= 0.15:
                nch = min(len(lab), int((u - 0.15) / 0.03) + 1)
                ox, oy = pin.get("off", [0, -60])
                dd.text((x + ox, y + oy), lab[:nch], font=fp, fill=(255, 255, 255, 255), anchor="mm", stroke_width=5, stroke_fill=(0, 0, 0, 255))
        for k_, f_ in s.get("flags", {}).items():
            if t >= f_["at"]:
                V5.paste_pop(fr, fl[k_], *f_["xy"], (t - f_["at"]) / 0.3)
        fr.alpha_composite(VIG)
        p.stdin.write(fr.convert("RGB").tobytes())
    p.stdin.close(); p.wait()


# ------------------------------------------------------------------ fx
def redbox_line(text, size, pad=(28, 12)):
    f = font("Montserrat.ttf", size, "ExtraBold")
    tw = int(f.getlength(text)); asc, desc = f.getmetrics()
    bh = asc + desc // 2 + 2 * pad[1]
    box = Image.new("RGBA", (tw + 2 * pad[0], bh), RED + (255,))
    txt = Image.new("RGBA", box.size, (0, 0, 0, 0))
    ImageDraw.Draw(txt).text((pad[0], pad[1] - desc // 4), text, font=f, fill=(255, 255, 255, 255))
    return box, txt


def render_fx2(fx, out):
    n = int(round((fx["t1"] - fx["t"]) * FPS))
    k = fx["kind"]
    if k == "redbox2":
        lines = [(*redbox_line(L["text"], L.get("size", 70)), L["at"]) for L in fx["lines"]]
        gap = 12
        cw = max(b.width for b, _, _ in lines) + 80
        ch = sum(b.height for b, _, _ in lines) + gap * (len(lines) - 1) + 80
        size = (cw // 2 * 2, ch // 2 * 2)
        assert size[0] <= 1060, f"red box {fx['id']} too wide: {size[0]}"
        tilt = fx.get("tilt", 0)
        p = writer(out, True, size)
        for f in range(n):
            t = fx["t"] + f / FPS
            fr = Image.new("RGBA", size, (0, 0, 0, 0))
            sh = Image.new("RGBA", size, (0, 0, 0, 0))
            y = 40
            for box, txt, at in lines:
                if t >= at:
                    fa = (t - at) * FPS                                  # frames since this line landed
                    wv = max(1, int(box.width * ease_out(fa / 5)))         # the box wipes in over 5 frames
                    x = (size[0] - box.width) // 2
                    sh.paste((0, 0, 0, 120), (x + 6, y + 12, x + 6 + wv, y + 12 + box.height))
                    fr.alpha_composite(box.crop((0, 0, wv, box.height)), (x, y))
                    if fa >= 5:                                           # then the text snaps in with an overshoot
                        sc = {5: 1.14, 6: 1.05}.get(int(fa), 1.0)
                        tt = txt if sc == 1.0 else txt.resize((int(txt.width * sc), int(txt.height * sc)), Image.BILINEAR)
                        fr.alpha_composite(tt, (int(x + box.width / 2 - tt.width / 2), int(y + box.height / 2 - tt.height / 2)))
                y += box.height + gap
            o = sh.filter(ImageFilter.GaussianBlur(9)); o.alpha_composite(fr)
            if tilt:
                o = o.rotate(tilt, resample=Image.BICUBIC)
            p.stdin.write(o.tobytes())
        p.stdin.close(); p.wait()
        return size
    if k == "clip":
        im = Image.open(fx["src"]).convert("RGBA")
        kk = fx.get("w", 900) / im.width
        im = im.resize((int(im.width * kk), int(im.height * kk)), Image.LANCZOS)
        meta = json.load(open(fx["src"] + ".json")) if os.path.exists(fx["src"] + ".json") else {"rects": {}}
        rects = [{"x": r["x"] * kk - 6, "y": r["y"] * kk - 2, "w": r["w"] * kk + 12, "h": r["h"] * kk + 4} for ph in fx.get("hl", []) for r in meta["rects"].get(ph, [])]
        pad = 18
        c = Image.new("RGBA", (im.width + 2 * pad, im.height + 2 * pad), (255, 255, 255, 255)); c.alpha_composite(im, (pad, pad))
        rects = [dict(r, x=r["x"] + pad, y=r["y"] + pad) for r in rects]
        before = c.size
        c = RS._paperize(c, fx.get("seed", 5), True, False)
        ox, oy = (c.width - before[0]) // 2, (c.height - before[1]) // 2
        rects = [dict(r, x=r["x"] + ox, y=r["y"] + oy) for r in rects]
        V5.YEL = GOLD
        size = ((c.width + 160) // 2 * 2, (c.height + 120) // 2 * 2)
        p = writer(out, True, size)
        for f in range(n):
            t = f / FPS
            cc = V5.highlighted(c, rects, t, fx.get("hlAt", 0.4), fx.get("hlDur", 0.3))
            cc = cc.rotate(fx.get("tilt", -1.5), resample=Image.BICUBIC, expand=True)
            cc = V5.shadowed(cc, r=20, a=0.55, dy=16)
            fr = Image.new("RGBA", size, (0, 0, 0, 0))
            e = ease_out(t / 0.27)                                         # slides in from the left over 8 frames
            dx = int(-900 * (1 - e)) * fx.get("from", 1)
            fr.alpha_composite(cc, (int(size[0] / 2 - cc.width / 2 + dx), int(size[1] / 2 - cc.height / 2)))
            p.stdin.write(fr.tobytes())
        p.stdin.close(); p.wait()
        return size
    if k == "plaintitle":
        # V4 (Tal's beach reference): plain white sentence-case text straight on the picture, soft dark shadow, no box,
        # centred lines at ~1.15 line height. V5 (Tal 2026-12-19: "a Jew should be highlighted in red"): any phrase in
        # fx["red"] is drawn in SA red with a white-free dark shadow, and with fx["stagger"] the lines land one after
        # another (fade + 14 px rise over 6 frames each), the red phrase popping last.
        f = font("Montserrat.ttf", fx.get("size", 54), fx.get("weight", "SemiBold"))
        fb = font("Montserrat.ttf", fx.get("size", 54), "ExtraBold")
        asc, desc = f.getmetrics(); lh = int(fx.get("size", 54) * 1.15)
        reds = fx.get("red", [])
        def runs(L):                                   # [(text, is_red)]
            for r in reds:
                i = L.find(r)
                if i >= 0:
                    return [(L[:i], False), (r, True), (L[i + len(r):], False)]
            return [(L, False)]
        def width(L):
            return sum((fb if red else f).getlength(t) for t, red in runs(L))
        tw = int(max(width(L) for L in fx["lines"]))
        size = ((tw + 120) // 2 * 2, (lh * len(fx["lines"]) + desc + 100) // 2 * 2)
        assert size[0] - 120 <= 0.8 * W, f"title line too wide: {tw}"
        layers = []                                    # one RGBA per line, so each can land on its own
        for i, L in enumerate(fx["lines"]):
            im = Image.new("RGBA", size, (0, 0, 0, 0)); sh = Image.new("RGBA", size, (0, 0, 0, 0))
            x = (size[0] - width(L)) / 2; y = 50 + i * lh
            for t_, red in runs(L):
                ff = fb if red else f
                ImageDraw.Draw(sh).text((x + 2, y + 4), t_, font=ff, fill=(0, 0, 0, 220 if red else 200))
                ImageDraw.Draw(im).text((x, y), t_, font=ff, fill=(RED + (255,)) if red else (255, 255, 255, 255))
                x += ff.getlength(t_)
            o = sh.filter(ImageFilter.GaussianBlur(7)); o.alpha_composite(sh.filter(ImageFilter.GaussianBlur(2))); o.alpha_composite(im)
            layers.append(o)
        st = fx.get("stagger", 0)
        p = writer(out, True, size)
        for f_ in range(n):
            fr = Image.new("RGBA", size, (0, 0, 0, 0))
            for i, o in enumerate(layers):
                a = smooth((f_ - i * st) / fx.get("fade", 6)) if f_ >= i * st else 0.0
                if a <= 0:
                    continue
                lo = o.copy(); lo.putalpha(o.split()[3].point(lambda v, a=a: int(v * a)))
                fr.alpha_composite(lo, (0, int(round(14 * (1 - a)))) if st else (0, 0))
            p.stdin.write(fr.tobytes())
        p.stdin.close(); p.wait()
        return size
    if k == "pill":
        f = font("Montserrat.ttf", 26, "Bold")
        txt = fx["text"].upper()
        tw = int(f.getlength(txt)) + 2 * len(txt)
        size = ((tw + 44) // 2 * 2 + 2, 52)
        im = Image.new("RGBA", size, (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        d.rounded_rectangle([0, 0, size[0] - 1, size[1] - 1], 26, fill=(0, 0, 0, 140))
        x = 22
        for ch_ in txt:                                                    # letter-spaced small caps
            d.text((x, size[1] / 2), ch_, font=f, fill=(255, 255, 255, 235), anchor="lm"); x += f.getlength(ch_) + 2
        p = writer(out, True, size)
        for f_ in range(n):
            a = min(1.0, f_ / 4)
            fr = im.copy(); fr.putalpha(im.split()[3].point(lambda v, a=a: int(v * a)))
            p.stdin.write(fr.tobytes())
        p.stdin.close(); p.wait()
        return size
    if k == "sticker":
        im = Image.open(fx["src"]).convert("RGBA")
        kk = fx["w"] / im.width
        im = im.resize((int(fx["w"]), int(im.height * kk)), Image.LANCZOS)
        if fx.get("border"):
            im = V5.flag_img(fx["src"], fx["w"])
        if fx.get("glow"):
            pad = 40
            g = Image.new("RGBA", (im.width + 2 * pad, im.height + 2 * pad), (0, 0, 0, 0))
            a_ = Image.new("L", g.size, 0); a_.paste(im.split()[3], (pad, pad))
            gl = Image.new("RGBA", g.size, tuple(fx["glow"]) + (0,)); gl.putalpha(a_.filter(ImageFilter.GaussianBlur(18)).point(lambda v: int(v * 0.85)))
            g.alpha_composite(gl); g.alpha_composite(im, (pad, pad)); im = g
        size = ((im.width + 40) // 2 * 2, (im.height + 40) // 2 * 2)
        p = writer(out, True, size)
        for f in range(n):
            t = f / FPS
            fr = Image.new("RGBA", size, (0, 0, 0, 0))
            V5.paste_pop(fr, im, size[0] / 2, size[1] / 2, t / fx.get("pop", 0.25))
            p.stdin.write(fr.tobytes())
        p.stdin.close(); p.wait()
        return size
    return V5.render_fx(fx, out)


def grain(out):
    tmp = out + ".g.mp4"
    q = ["-preset", "ultrafast", "-qp", "0"] if os.environ.get("JSWM_LOSSLESS") else ["-preset", "veryfast", "-crf", "16"]
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", out, "-vf", "noise=alls=7:allf=t:all_seed=7,vignette=angle=PI/5", "-c:v", "libx264", *q,
                    "-pix_fmt", "yuv420p", "-color_range", "tv", tmp], check=True)
    os.replace(tmp, out)


if __name__ == "__main__":
    spec = json.load(open(sys.argv[1], encoding="utf-8"))
    SEG = spec["segDir"]; os.makedirs(SEG, exist_ok=True)
    only = set(sys.argv[sys.argv.index("--only") + 1].split(",")) if "--only" in sys.argv else None
    force = "--force" in sys.argv
    for s in spec["segs"]:
        if only and s["id"] not in only:
            continue
        s = dict(s, dur=round(s["t1"] - s["t"], 3))
        out = os.path.join(SEG, s["id"] + ".mp4")
        kk = V5.key(s)
        if not force and os.path.exists(out) and os.path.exists(out + ".spec") and open(out + ".spec").read() == kk:
            continue
        k = s["kind"]
        if k == "photocard":
            render_photocard(s, out)
        elif k == "snap" and spec.get("snap4k"):
            render_snap4k(s, out, spec)
        elif k == "snap":
            render_snap(dict(s, film=spec["film"]), out)
        elif k == "flurry":
            render_flurry(s, out)
        elif k == "phone":
            render_phone(s, out)
        elif k == "pins2":
            render_pins2(s, out)
        elif k == "stack":
            V5.YEL = GOLD
            V5.render_stack(s, out)
        else:
            RS.render(s, out)
        if s.get("grain"):
            grain(out)
        open(out + ".spec", "w").write(kk)
        print("  seg", s["id"], s["dur"], flush=True)
    for fx in spec.get("fx", []):
        if only and fx["id"] not in only:
            continue
        out = os.path.join(SEG, "fx_" + fx["id"] + ".mov")
        kk = V5.key(fx)
        if not force and os.path.exists(out) and os.path.exists(out + ".spec") and open(out + ".spec").read().split("|")[0] == kk:
            continue
        size = render_fx2(fx, out)
        open(out + ".spec", "w").write(kk + "|" + json.dumps(size))
        print("  fx ", fx["id"], size, flush=True)
