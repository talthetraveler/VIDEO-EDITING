# v5seg.py - V5 segments and overlays (Juan's cut adopted: real footage, red-box titles, flags, white article pages).
#
#   python tools/v5seg.py v5.json [--only id,id] [--force]
#
# segs  -> <segDir>/<id>.mp4   1080x1920 / 30 fps, full-frame B-roll laid over his real footage by v5comp.py
#   video | image          render-seg.py's cover crop + slow push (credit line optional)
#   card                   render-seg.py's print (used for the blurred AI stand-in)
#   glitch                 render-seg.py's glitch of his own frames
#   stack                  a base (video / image / colour / his own film blurred) + layers that enter on their own time:
#                          "article" (typeset headline/paragraph on white, yellow highlighter sweeping the key words),
#                          "shot" (a crop of a real web screenshot, highlighter over measured rects), "png", "faces",
#                          "grid" (tiles fly in one by one)
#   graph                  the arrests / prison-years line graph (Article18 annual reports)
#   escape                 dark news map, Iran in red, a dashed route drawing out of Iran with a moving dot, flag pin
#   worldmap               dark world map, the named countries light up red, flags pin on their words, Iman rises in front
# fx    -> <segDir>/fx_<id>.mov  RGBA overlays (qtrle) at their own x/y: "redbox" (white type in a red box, wipes in on
#          the word), "flag" (pops with an overshoot), "bigtext" (IN IRAN), "png" (the cross)
import hashlib, importlib.util, json, math, os, random, subprocess, sys
from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont, ImageEnhance

HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.dirname(HERE)
spec_ = importlib.util.spec_from_file_location("rs", os.path.join(HERE, "render-seg.py"))
RS = importlib.util.module_from_spec(spec_); spec_.loader.exec_module(RS)
W, H, FPS = 1080, 1920, 30
FD = "C:/Users/taldo/Downloads/videos to edit/system/assets-fonts/"
YEL = (255, 222, 58)
RED = (227, 30, 36)


def font(name, size, var=None):
    f = ImageFont.truetype(name if os.path.isabs(name) else FD + name, size)
    if var:
        try:
            f.set_variation_by_name(var)
        except Exception:
            pass
    return f


def ease_out(a):
    a = max(0.0, min(1.0, a)); return 1 - (1 - a) ** 3


def back_out(a, s=1.9):            # overshoot (a pop that lands)
    a = max(0.0, min(1.0, a)) - 1; return 1 + (s + 1) * a ** 3 + s * a ** 2


def writer(out, alpha=False, size=(W, H)):
    if alpha:
        args = ["-c:v", "qtrle", "-pix_fmt", "argb", out]
        pf = "rgba"
    else:
        q = ["-preset", "ultrafast", "-qp", "0"] if os.environ.get("JSWM_LOSSLESS") else ["-preset", "veryfast", "-crf", "16"]   # FINAL master: lossless
        args = ["-c:v", "libx264", *q, "-pix_fmt", "yuv420p", "-color_range", "tv", out]
        pf = "rgb24"
    return subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", pf, "-s", f"{size[0]}x{size[1]}", "-r", str(FPS),
                             "-i", "-", *args], stdin=subprocess.PIPE)


class Reader:
    def __init__(self, src, ss, n, vf):
        self.p = subprocess.Popen(["ffmpeg", "-v", "error", "-ss", f"{ss:.3f}", "-i", src, "-frames:v", str(n + 2), "-vf", vf,
                                   "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
        self.last = None

    def next(self):
        raw = self.p.stdout.read(W * H * 3)
        if len(raw) == W * H * 3:
            self.last = Image.frombytes("RGB", (W, H), raw)
        return self.last


def shadowed(im, r=22, a=0.5, dy=18):
    pad = 60
    sh = Image.new("RGBA", (im.width + 2 * pad, im.height + 2 * pad), (0, 0, 0, 0))
    sh.paste((0, 0, 0, 255), (pad + 6, pad + dy), im.split()[3].point(lambda v: int(v * a)))
    sh = sh.filter(ImageFilter.GaussianBlur(r))
    sh.alpha_composite(im, (pad, pad))
    return sh


# ------------------------------------------------------------------ article pages (typeset, Juan's white pages)
def wrap(d, text, f, maxw):
    lines, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) > maxw and cur:
            lines.append(cur); cur = w
        else:
            cur = t
    if cur:
        lines.append(cur)
    return lines


def article_png(L):
    """-> (RGBA image, [highlight rects in image px]) : outlet + date line, serif headline, optional paragraph."""
    maxw = L.get("w", 940)
    fo = font("Montserrat.ttf", 30, "Bold")
    fh = font("SourceSerif4.ttf", L.get("hsize", 66), "Bold")
    fb = font("SourceSerif4.ttf", L.get("bsize", 42), "Regular")
    tmp = ImageDraw.Draw(Image.new("RGB", (10, 10)))
    blocks = []
    y = 0
    if L.get("outlet"):
        blocks.append(("o", L["outlet"].upper(), fo, y)); y += 62
    for ln in wrap(tmp, L.get("head", ""), fh, maxw):
        blocks.append(("h", ln, fh, y)); y += int(fh.size * 1.22)
    if L.get("body"):
        y += 26
        for ln in wrap(tmp, L["body"], fb, maxw):
            blocks.append(("b", ln, fb, y)); y += int(fb.size * 1.42)
    im = Image.new("RGBA", (maxw + 40, y + 30), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    rects = []
    hl = [h.lower() for h in L.get("hl", [])]
    for kind, ln, f, yy in blocks:
        col = (120, 120, 120, 255) if kind == "o" else (22, 22, 22, 255)
        d.text((20, yy), ln, font=f, fill=col)
        if kind == "o":
            continue
        low = ln.lower()
        for h in hl:              # a highlight phrase may span lines: mark the part of it on this line
            words = h.split()
            for i in range(len(words)):
                for j in range(len(words), i, -1):
                    part = " ".join(words[i:j])
                    k = low.find(part)
                    if k >= 0 and len(part) > 2 and (i == 0 or k == 0) and (j == len(words) or k + len(part) == len(low)):
                        x0 = 20 + d.textlength(ln[:k], font=f); x1 = 20 + d.textlength(ln[:k + len(part)], font=f)
                        rects.append({"x": x0 - 6, "y": yy - f.size * 0.05, "w": x1 - x0 + 12, "h": f.size * 1.18})
                        break
                else:
                    continue
                break
    rects.sort(key=lambda r: (r["y"], r["x"]))
    return im, rects


def shot_png(L):
    """A crop of a real screenshot (png + its pshot rects json), scaled to width w."""
    im = Image.open(L["src"]).convert("RGBA")
    x0, y0, x1, y1 = L["crop"]
    im = im.crop((x0, y0, x1, y1))
    k = L.get("w", 960) / im.width
    im = im.resize((int(im.width * k), int(im.height * k)), Image.LANCZOS)
    rects = []
    meta = json.load(open(L["src"] + ".json")) if os.path.exists(L["src"] + ".json") else {"rects": {}}
    for ph in L.get("hl", []):
        for r in meta["rects"].get(ph) or []:
            rects.append({"x": (r["x"] - x0) * k - 6, "y": (r["y"] - y0) * k - 2, "w": r["w"] * k + 12, "h": r["h"] * k + 4})
    for r in L.get("rects", []):               # extra rects given in screenshot px
        rects.append({"x": (r[0] - x0) * k, "y": (r[1] - y0) * k, "w": r[2] * k, "h": r[3] * k})
    return im, rects


def highlighted(card, rects, t, t0, per, underline=False):
    """multiply a yellow marker under each rect, sweeping left to right one after another (a dark page: a yellow
    underline instead, since a multiply vanishes on black)."""
    if not rects:
        return card
    if underline:
        out = card.copy(); d = ImageDraw.Draw(out)
        for i, r in enumerate(rects):
            a = (t - t0 - i * per) / per
            if a > 0:
                d.rectangle([r["x"], r["y"] + r["h"] * 0.80, r["x"] + r["w"] * ease_out(a), r["y"] + r["h"] * 0.80 + 9], fill=YEL + (255,))
        return out
    hl = Image.new("RGB", card.size, "white")
    d = ImageDraw.Draw(hl)
    any_ = False
    for i, r in enumerate(rects):
        a = (t - t0 - i * per) / per
        if a <= 0:
            continue
        any_ = True
        a = ease_out(a)
        d.rectangle([r["x"], r["y"], r["x"] + r["w"] * a, r["y"] + r["h"]], fill=YEL)
    if not any_:
        return card
    rgb = ImageChops.multiply(card.convert("RGB"), hl)
    out = rgb.convert("RGBA"); out.putalpha(card.split()[3])
    return out


def faces_png(L):
    """A row of anonymous portraits, black and white, faces blurred out (no real person: drawn head-and-shoulders
    silhouettes with grain, so nobody is misidentified as one of the 254)."""
    n, fw, fh = L.get("n", 4), L.get("fw", 220), L.get("fh", 300)
    rnd = random.Random(11)
    row = Image.new("RGBA", (n * fw + (n - 1) * 18, fh), (0, 0, 0, 0))
    for i in range(n):
        tone = rnd.randint(150, 205)
        p = Image.new("L", (fw, fh), tone)
        d = ImageDraw.Draw(p)
        skin = rnd.randint(90, 170); hair = rnd.randint(20, 70); shirt = rnd.randint(30, 120)
        cx = fw // 2 + rnd.randint(-10, 10)
        d.ellipse([cx - 120, fh * 0.70, cx + 120, fh * 1.25], fill=shirt)
        d.rectangle([cx - 26, fh * 0.55, cx + 26, fh * 0.75], fill=skin)
        d.ellipse([cx - 62, fh * 0.20, cx + 62, fh * 0.62], fill=skin)
        d.chord([cx - 66, fh * 0.15, cx + 66, fh * 0.50], 180, 360, fill=hair)
        p = p.filter(ImageFilter.GaussianBlur(3))
        face = p.crop((cx - 70, int(fh * 0.16), cx + 70, int(fh * 0.66)))
        face = face.resize((10, 12), Image.BILINEAR).resize(face.size, Image.NEAREST).filter(ImageFilter.GaussianBlur(9))
        p.paste(face, (cx - 70, int(fh * 0.16)))
        g = Image.effect_noise((fw, fh), 22).convert("L")
        p = ImageChops.add(p, g.point(lambda v: (v - 128) // 6 + 0), scale=1.0)
        tile = Image.merge("RGBA", (p, p, p, Image.new("L", (fw, fh), 255)))
        ImageDraw.Draw(tile).rectangle([0, 0, fw - 1, fh - 1], outline=(255, 255, 255, 255), width=4)
        row.alpha_composite(tile, (i * (fw + 18), 0))
    return row


def tile_png(src, crop, w, ss=None):
    if ss is not None:            # a frame of a video
        raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(ss), "-i", src, "-frames:v", "1", "-f", "image2pipe", "-vcodec", "png", "-"],
                             capture_output=True).stdout
        import io
        im = Image.open(io.BytesIO(raw)).convert("RGB")
    else:
        im = Image.open(src).convert("RGB")
    if crop:
        im = im.crop(tuple(crop))
    k = w / im.width
    im = im.resize((w, int(im.height * k)), Image.LANCZOS).convert("RGBA")
    ImageDraw.Draw(im).rectangle([0, 0, im.width - 1, im.height - 1], outline=(255, 255, 255, 255), width=5)
    return im


def base_reader(s, n):
    b = s["base"]
    if "color" in b:
        im = Image.new("RGB", (W, H), tuple(b["color"]))
        return lambda: im
    if "film" in b:              # his own film, blurred and darkened (the profile card floats over him)
        r = Reader(os.path.join(P, b["film"]), b["ss"], n, "fps=30")
        def f():
            im = r.next()
            return ImageEnhance.Brightness(im.resize((W // 6, H // 6)).filter(ImageFilter.GaussianBlur(5)).resize((W, H), Image.BILINEAR)).enhance(b.get("dim", 0.6))
        return f
    src = b["src"]
    sw, sh = RS.probe(src)
    z0, z1 = b.get("z", [1.0, 1.06])
    vf = RS.cover_vf(sw, sh, b.get("x", 0.5), b.get("y", 0.5), z0, z1, n)
    if b.get("eq"):
        vf = b["eq"] + "," + vf
    if os.path.splitext(src)[1].lower() in (".jpg", ".jpeg", ".png", ".webp"):
        p = subprocess.Popen(["ffmpeg", "-v", "error", "-loop", "1", "-framerate", "30", "-t", f"{n / 30 + 0.3:.2f}", "-i", src,
                              "-vf", "format=rgb24," + vf, "-frames:v", str(n + 2), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
        r = Reader.__new__(Reader); r.p = p; r.last = None
    else:
        r = Reader(src, b.get("ss", 0), n, "fps=30," + vf)
    dim = b.get("dim")
    if dim:
        return lambda: ImageEnhance.Brightness(r.next()).enhance(dim)
    return r.next


def render_stack(s, out):
    n = int(round(s["dur"] * FPS))
    base = base_reader(s, n)
    layers = []
    for L in s.get("layers", []):
        t = L["type"]
        if t == "article":
            im, rects = article_png(L)
        elif t == "shot":
            im, rects = shot_png(L)
        elif t == "png":
            im = Image.open(L["src"]).convert("RGBA"); k = L.get("w", im.width) / im.width
            im = im.resize((int(im.width * k), int(im.height * k)), Image.LANCZOS); rects = []
        elif t == "faces":
            im, rects = faces_png(L), []
        elif t == "tile":
            im, rects = tile_png(L["src"], L.get("crop"), L.get("w", 320), L.get("ss")), []
        else:
            raise SystemExit("layer " + t)
        if L.get("card"):          # a white paper card behind it (articles over footage)
            pad = L.get("pad", 34)
            c = Image.new("RGBA", (im.width + 2 * pad, im.height + 2 * pad), (255, 255, 255, 255))
            c.alpha_composite(im, (pad, pad))
            rects = [dict(r, x=r["x"] + pad, y=r["y"] + pad) for r in rects]
            m = Image.new("L", c.size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, c.width - 1, c.height - 1], radius=L.get("radius", 16), fill=255)
            c.putalpha(m)
            if L.get("torn") or L.get("tape"):
                before = c.size
                c = RS._paperize(c, L.get("seed", 5), L.get("torn", False), L.get("tape", False))
                ox, oy = (c.width - before[0]) // 2, (c.height - before[1]) // 2
                rects = [dict(r, x=r["x"] + ox, y=r["y"] + oy) for r in rects]
            im = c
        layers.append((L, im, rects))
    p = writer(out)
    z0, z1 = s.get("z", [1.0, 1.0])
    for f in range(n):
        t = f / FPS
        fr = base().copy().convert("RGBA")
        for L, im, rects in layers:
            at = L.get("at", 0)
            if t < at or t >= L.get("until", 999):
                continue
            e = (t - at) / L.get("in", 0.22)
            c = highlighted(im, rects, t, at + L.get("hlAt", 0.2), L.get("hlDur", 0.3), L.get("underline", False))
            ent = L.get("enter", "rise")
            sc = 1.0
            dx = dy = 0
            if ent == "pop":
                sc = 0.6 + 0.4 * back_out(e)
            elif ent == "rise":
                dy = int(46 * (1 - ease_out(e)))
            elif ent == "fly":            # tiles fly in from below, rotating into place
                dy = int(700 * (1 - ease_out(e)))
            sc *= 1 + L.get("grow", 0.0) * t / max(0.1, s["dur"])
            if L.get("shadow", True):
                c = shadowed(c)
            if abs(sc - 1) > 1e-3:
                c = c.resize((max(2, int(c.width * sc)), max(2, int(c.height * sc))), Image.BILINEAR)
            rot = L.get("tilt", 0) * (1 if ent != "fly" else (1 + 2.5 * (1 - ease_out(e))))
            if rot:
                c = c.rotate(rot, resample=Image.BICUBIC, expand=True)
            if e < 1:              # (a copy: the layer image itself must never be faded for good)
                c = c.copy()
                c.putalpha(c.split()[3].point(lambda v, q=min(1.0, max(0.0, e * 2.0)): int(v * q)))
            fr.alpha_composite(c, (int(L.get("cx", 540) - c.width / 2 + dx), int(L.get("cy", 800) - c.height / 2 + dy)))
        if s.get("credit"):
            ImageDraw.Draw(fr).text((46, 236), s["credit"], font=font("Montserrat.ttf", 28, "Bold"), fill=(255, 255, 255, 255),
                                    stroke_width=2, stroke_fill=(0, 0, 0, 255))
        img = fr.convert("RGB")
        zz = z0 + (z1 - z0) * f / max(1, n - 1)
        if abs(zz - 1) > 1e-3:
            cw, ch = int(W / zz), int(H / zz)
            img = img.crop(((W - cw) // 2, (H - ch) // 2, (W - cw) // 2 + cw, (H - ch) // 2 + ch)).resize((W, H), Image.BILINEAR)
        p.stdin.write(img.tobytes())
    p.stdin.close(); p.wait()


# ------------------------------------------------------------------ the graph
def render_graph(s, out):
    n = int(round(s["dur"] * FPS))
    series = s["series"]                 # [{name, color, pts:[[year, value]...], label_last}]
    y0v, y1v = 0, s.get("ymax", 300)
    years = s["years"]
    gx0, gx1, gy0, gy1 = 160, 950, 600, 1380
    X = lambda yr: gx0 + (yr - years[0]) / (years[-1] - years[0]) * (gx1 - gx0)
    Y = lambda v: gy1 - (v - y0v) / (y1v - y0v) * (gy1 - gy0)
    ft = font("Montserrat.ttf", 40, "Bold"); fT = font("Montserrat.ttf", 92, "ExtraBold"); fs = font("Montserrat.ttf", 30, "SemiBold")
    fa = font("Montserrat.ttf", 30, "Medium"); fv = font("Montserrat.ttf", 64, "ExtraBold"); fl = font("Montserrat.ttf", 32, "Bold")
    bg = Image.new("RGB", (W, H), (250, 250, 248))
    d = ImageDraw.Draw(bg)
    d.text((W / 2, 300), s["kicker"], font=ft, fill=(90, 90, 90), anchor="mm")
    d.text((W / 2, 395), s["title"], font=fT, fill=RED, anchor="mm")
    d.text((W / 2, 475), s["sub"], font=fs, fill=(110, 110, 110), anchor="mm")
    for v in range(0, y1v + 1, 50):
        d.line([(gx0, Y(v)), (gx1, Y(v))], fill=(228, 228, 228), width=2)
        d.text((gx0 - 18, Y(v)), str(v), font=fa, fill=(150, 150, 150), anchor="rm")
    for yr in years:
        d.text((X(yr), gy1 + 40), str(yr), font=fa, fill=(110, 110, 110), anchor="mm")
    ly = gy1 + 110
    for k, se in enumerate(series):
        lx = 150 + k * 430
        d.rectangle([lx, ly - 6, lx + 46, ly + 6], fill=tuple(se["color"]))
        d.text((lx + 60, ly), se["name"], font=fl, fill=(50, 50, 50), anchor="lm")
    d.text((W / 2, ly + 80), s["source"], font=font("Montserrat.ttf", 24, "Medium"), fill=(140, 140, 140), anchor="mm")
    p = writer(out)
    for f in range(n):
        t = f / FPS
        fr = bg.copy(); d = ImageDraw.Draw(fr)
        for k, se in enumerate(series):
            a = ease_out((t - s.get("at", 0.1) - k * 0.12) / s.get("draw", 0.75))
            pts = [(X(yr), Y(v)) for yr, v in se["pts"]]
            if a <= 0:
                continue
            tot = len(pts) - 1
            upto = a * tot
            seg = [pts[0]]
            for i in range(1, len(pts)):
                if i <= upto:
                    seg.append(pts[i])
                else:
                    q = upto - (i - 1)
                    if q > 0:
                        seg.append((pts[i - 1][0] + (pts[i][0] - pts[i - 1][0]) * q, pts[i - 1][1] + (pts[i][1] - pts[i - 1][1]) * q))
                    break
            d.line(seg, fill=tuple(se["color"]), width=12, joint="curve")
            for i, pt in enumerate(pts):
                if i <= upto:
                    d.ellipse([pt[0] - 13, pt[1] - 13, pt[0] + 13, pt[1] + 13], fill=tuple(se["color"]), outline=(255, 255, 255), width=4)
            if a >= 0.999:
                e = back_out((t - s.get("at", 0.1) - k * 0.12 - s.get("draw", 0.75)) / 0.25)
                yr, v = se["pts"][-1]
                lab = str(v) + se.get("unit", "")
                fvv_dy = se.get("dy", 0)
                fvv = font("Montserrat.ttf", max(8, int(64 * min(1.2, e))), "ExtraBold")
                d.text((X(yr) - 20, Y(v) - 52 + se.get("dy", 0)), lab, font=fvv, fill=tuple(se["color"]), anchor="rb")
        p.stdin.write(fr.tobytes())
    p.stdin.close(); p.wait()


# ------------------------------------------------------------------ maps
def map_base(bbox, box, fill, land=(70, 76, 88), sea=(18, 22, 30), outline=(110, 118, 132)):
    im = Image.new("RGBA", (W, H), sea + (255,))
    RS.W, RS.H = W, H
    P_ = RS._draw_map({"bbox": bbox, "box": box, "fill": {k: tuple(v) for k, v in fill.items()}, "land": land + (255,)}, im)
    return im, P_


def flag_img(src, w, border=5):
    im = Image.open(src).convert("RGBA")
    k = w / im.width
    im = im.resize((w, int(im.height * k)), Image.LANCZOS)
    c = Image.new("RGBA", (im.width + 2 * border, im.height + 2 * border), (255, 255, 255, 255))
    c.alpha_composite(im, (border, border))
    m = Image.new("L", c.size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, c.width - 1, c.height - 1], radius=8, fill=255)
    c.putalpha(m)
    return shadowed(c, r=12, a=0.6, dy=8)


def paste_pop(fr, im, cx, cy, e):
    sc = max(0.05, back_out(e)) if e < 1 else 1.0
    c = im if sc == 1.0 else im.resize((max(2, int(im.width * sc)), max(2, int(im.height * sc))), Image.BILINEAR)
    fr.alpha_composite(c, (int(cx - c.width / 2), int(cy - c.height / 2)))


def render_escape(s, out):
    n = int(round(s["dur"] * FPS))
    base, Pm = map_base(s["bbox"], s["box"], {"Iran": RED})
    vign = Image.new("RGBA", (W, H), (0, 0, 0, 0)); vd = ImageDraw.Draw(vign)
    for yy in range(1150, 1600):              # the caption band stays dark
        a = min(1.0, (yy - 1150) / 120) if yy < 1480 else max(0.0, 1 - (yy - 1480) / 120)
        vd.line([(0, yy), (W, yy)], fill=(0, 0, 0, int(120 * a)))
    base.alpha_composite(vign)
    fl = flag_img(s["flag"], 170)
    pts = [Pm(*q) for q in s["route"]]                 # lon/lat waypoints
    p = writer(out)
    for f in range(n):
        t = f / FPS
        fr = base.copy(); d = ImageDraw.Draw(fr)
        a = ease_out((t - s.get("at", 0.2)) / s.get("draw", 1.2))
        if a > 0:
            segs = list(zip(pts[:-1], pts[1:]))
            L = [math.dist(p0, p1) for p0, p1 in segs]; tot = sum(L); left = tot * a
            head = pts[0]
            for (p0, p1), l in zip(segs, L):
                if left <= 0:
                    break
                u = min(1.0, left / l)
                k = 0
                while k * 30 < l * u:
                    q0, q1 = k * 30 / l, min(u, (k * 30 + 18) / l)
                    d.line([(p0[0] + (p1[0] - p0[0]) * q0, p0[1] + (p1[1] - p0[1]) * q0), (p0[0] + (p1[0] - p0[0]) * q1, p0[1] + (p1[1] - p0[1]) * q1)],
                           fill=(255, 255, 255), width=9)
                    k += 1
                head = (p0[0] + (p1[0] - p0[0]) * u, p0[1] + (p1[1] - p0[1]) * u)
                left -= l
            r = 16 + 4 * math.sin(t * 14)
            d.ellipse([head[0] - r - 10, head[1] - r - 10, head[0] + r + 10, head[1] + r + 10], fill=(255, 222, 58, 90))
            d.ellipse([head[0] - r, head[1] - r, head[0] + r, head[1] + r], fill=(255, 222, 58), outline=(255, 255, 255), width=4)
        st = Pm(*s["route"][0])
        d.ellipse([st[0] - 12, st[1] - 12, st[0] + 12, st[1] + 12], fill=(255, 255, 255))
        if t >= s.get("flagAt", 0):
            paste_pop(fr, fl, *Pm(*s["flagPos"]), (t - s.get("flagAt", 0)) / 0.3)
        lab = s.get("label")
        if lab:
            d.text(Pm(*lab["pos"]), lab["text"], font=font("Montserrat.ttf", 54, "ExtraBold"), fill=(255, 255, 255), anchor="mm",
                   stroke_width=3, stroke_fill=(0, 0, 0))
        zz = 1.0 + 0.05 * f / max(1, n - 1)
        img = fr.convert("RGB")
        cw, ch = int(W / zz), int(H / zz)
        img = img.crop(((W - cw) // 2, (H - ch) // 2, (W - cw) // 2 + cw, (H - ch) // 2 + ch)).resize((W, H), Image.BILINEAR)
        p.stdin.write(img.tobytes())
    p.stdin.close(); p.wait()


def render_worldmap(s, out):
    n = int(round(s["dur"] * FPS))
    base0, Pm = map_base(s["bbox"], s["box"], {})
    names = list(s["countries"].keys())
    lit = {}
    for nm in names:
        im, _ = map_base(s["bbox"], s["box"], {nm: RED})
        lit[nm] = im
    flags = {nm: flag_img(c["flag"], c.get("fw", 120)) for nm, c in s["countries"].items()}
    frames = sorted(os.listdir(s["matte"]))
    p = writer(out)
    for f in range(n):
        t = f / FPS
        fr = base0.copy()
        for nm in names:
            c = s["countries"][nm]
            if t >= c["at"]:
                a = min(1.0, (t - c["at"]) / 0.18)
                fr = Image.blend(fr, Image.composite(lit[nm], fr, ImageChops.difference(lit[nm], base0).convert("L").point(lambda v: 255 if v > 8 else 0)), a)
        for nm in names:
            c = s["countries"][nm]
            if t >= c["at"]:
                paste_pop(fr, flags[nm], *Pm(*c["pin"]), (t - c["at"]) / 0.28)
        # Iman rises at the bottom (true cut-out of his own frames)
        mi = min(len(frames) - 1, int(round((t + s.get("matteOffset", 0)) * FPS)))
        man = Image.open(os.path.join(s["matte"], frames[mi]))
        sc = s.get("scale", 0.62)
        man = man.resize((int(W * sc), int(H * sc)), Image.LANCZOS)
        fh = 220
        r = Image.new("L", man.size, 255); rd = ImageDraw.Draw(r)
        for yy in range(fh):
            rd.line([(0, man.height - 1 - yy), (man.width, man.height - 1 - yy)], fill=int(255 * (yy / fh) ** 1.5))
        sd = Image.new("L", man.size, 255); sdd = ImageDraw.Draw(sd)
        for xx in range(110):              # his shoulders run off the source frame: no straight edge
            v = int(255 * (xx / 110) ** 1.6)
            sdd.line([(xx, 0), (xx, man.height)], fill=v); sdd.line([(man.width - 1 - xx, 0), (man.width - 1 - xx, man.height)], fill=v)
        r = ImageChops.multiply(r, sd)
        man.putalpha(ImageChops.multiply(man.split()[3], r))
        q = min(1.0, t / 0.36); ee = q * q * (3 - 2 * q)
        y = int(s.get("facey", 1390) - 0.37 * man.height + 460 * (1 - ee))
        fr.alpha_composite(man, (int(540 - man.width / 2), y))
        p.stdin.write(fr.convert("RGB").tobytes())
    p.stdin.close(); p.wait()


# ------------------------------------------------------------------ overlays (RGBA movs)
def redbox_line(text, size, pad=(26, 12)):
    f = font("Montserrat.ttf", size, "Bold")
    tw = int(f.getlength(text)); asc, desc = f.getmetrics()
    im = Image.new("RGBA", (tw + 2 * pad[0], asc + desc // 2 + 2 * pad[1]), RED + (255,))
    ImageDraw.Draw(im).text((pad[0], pad[1] - desc // 4), text, font=f, fill=(255, 255, 255, 255))
    return im


def render_fx(fx, out):
    """-> (mov, x, y) : the overlay drawn on its own canvas."""
    n = int(round((fx["t1"] - fx["t"]) * FPS))
    k = fx["kind"]
    if k == "redbox":
        lines = [(redbox_line(L["text"], L.get("size", 70)), L["at"]) for L in fx["lines"]]
        cw = max(im.width for im, _ in lines) + 40
        gap = 10
        ch = sum(im.height for im, _ in lines) + gap * (len(lines) - 1) + 40
        size = (cw // 2 * 2, ch // 2 * 2)
        p = writer(out, True, size)
        for f in range(n):
            t = fx["t"] + f / FPS
            fr = Image.new("RGBA", size, (0, 0, 0, 0))
            y = 20
            for im, at in lines:
                if t >= at:
                    a = ease_out((t - at) / 0.16)           # wipes in left to right (Juan's reveal)
                    wv = max(1, int(im.width * a))
                    x = (size[0] - im.width) // 2
                    sh = Image.new("RGBA", (im.width + 20, im.height + 20), (0, 0, 0, 0))
                    sh.paste((0, 0, 0, 110), (10, 14, 10 + wv, 14 + im.height))
                    fr.alpha_composite(sh.filter(ImageFilter.GaussianBlur(6)), (x - 10, y - 10))
                    fr.alpha_composite(im.crop((0, 0, wv, im.height)), (x, y))
                y += im.height + gap
            p.stdin.write(fr.tobytes())
        p.stdin.close(); p.wait()
        return size
    if k in ("flag", "png", "bigtext"):
        if k == "flag":
            im = flag_img(fx["src"], fx.get("w", 230))
        elif k == "png":
            im = Image.open(fx["src"]).convert("RGBA"); kk = fx["w"] / im.width
            im = shadowed(im.resize((fx["w"], int(im.height * kk)), Image.LANCZOS), r=14, a=0.55, dy=8)
        else:
            f = font("Montserrat.ttf", fx.get("size", 120), "ExtraBold")
            tw = int(f.getlength(fx["text"])) + 60
            im = Image.new("RGBA", (tw, int(fx.get("size", 120) * 1.4)), (0, 0, 0, 0))
            sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
            ImageDraw.Draw(sh).text((30, 10), fx["text"], font=f, fill=(0, 0, 0, 190))
            im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10)))
            ImageDraw.Draw(im).text((30, 4), fx["text"], font=f, fill=(255, 255, 255, 255), stroke_width=2, stroke_fill=(0, 0, 0, 160))
        size = ((im.width + 40) // 2 * 2, (im.height + 40) // 2 * 2)
        p = writer(out, True, size)
        for f in range(n):
            t = f / FPS
            fr = Image.new("RGBA", size, (0, 0, 0, 0))
            e = t / fx.get("pop", 0.28)
            paste_pop(fr, im, size[0] / 2, size[1] / 2, e)
            p.stdin.write(fr.tobytes())
        p.stdin.close(); p.wait()
        return size
    raise SystemExit("fx " + k)


def render_pins(s, out):
    """JSWM: a dark news map; named countries light up red on their word; city pins (red dot + white ring + small label)
    pop one by one; an optional flag pops at its own spot; slow push."""
    n = int(round(s["dur"] * FPS))
    base0, Pm = map_base(s["bbox"], s["box"], {})
    lit = {nm: map_base(s["bbox"], s["box"], {nm: RED})[0] for nm in s.get("light", {})}
    fl = {k: flag_img(f["src"], f.get("w", 170)) for k, f in s.get("flags", {}).items()}
    fp = font("Montserrat.ttf", s.get("labelSize", 34), "ExtraBold")
    p = writer(out)
    for f in range(n):
        t = f / FPS
        fr = base0.copy()
        for nm, at in s.get("light", {}).items():
            if t >= at:
                a = min(1.0, (t - at) / 0.18)
                fr = Image.blend(fr, Image.composite(lit[nm], fr, ImageChops.difference(lit[nm], base0).convert("L").point(lambda v: 255 if v > 8 else 0)), a)
        d = ImageDraw.Draw(fr)
        for pin in s.get("pins", []):
            if t < pin["at"]:
                continue
            e = back_out((t - pin["at"]) / 0.25)
            x, y = Pm(*pin["ll"])
            r = max(1, 15 * e)
            d.ellipse([x - r - 7, y - r - 7, x + r + 7, y + r + 7], fill=(255, 255, 255))
            d.ellipse([x - r, y - r, x + r, y + r], fill=RED)
            if pin.get("label") and t >= pin["at"] + 0.08:
                dx, dy = pin.get("off", [0, -50])
                d.text((x + dx, y + dy), pin["label"], font=fp, fill=(255, 255, 255), anchor="mm", stroke_width=4, stroke_fill=(0, 0, 0))
        for k, f_ in s.get("flags", {}).items():
            if t >= f_["at"]:
                paste_pop(fr, fl[k], *(Pm(*f_["ll"]) if "ll" in f_ else f_["xy"]), (t - f_["at"]) / 0.3)
        zz = 1.0 + s.get("push", 0.05) * f / max(1, n - 1)
        img = fr.convert("RGB")
        cw, ch = int(W / zz), int(H / zz)
        img = img.crop(((W - cw) // 2, (H - ch) // 2, (W - cw) // 2 + cw, (H - ch) // 2 + ch)).resize((W, H), Image.BILINEAR)
        p.stdin.write(img.tobytes())
    p.stdin.close(); p.wait()


def key(d):
    return hashlib.sha1(json.dumps({k: v for k, v in d.items() if k not in ("why", "t", "t1", "sfx")} | {"_d": round(d.get("t1", 0) - d.get("t", 0), 3)},
                                   sort_keys=True).encode()).hexdigest()[:12]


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
        kk = key(s)
        if not force and os.path.exists(out) and os.path.exists(out + ".spec") and open(out + ".spec").read() == kk:
            continue
        k = s["kind"]
        if k == "stack":
            render_stack(s, out)
        elif k == "graph":
            render_graph(s, out)
        elif k == "escape":
            render_escape(s, out)
        elif k == "worldmap":
            render_worldmap(s, out)
        elif k == "pins":
            render_pins(s, out)
        elif k == "glitch":
            RS.render_glitch(s, out)
        else:
            if k == "punch":
                s = dict(s, kind="video", src=os.path.join(P, spec["film"]))
            RS.render(s, out)
        open(out + ".spec", "w").write(kk)
        print("  seg", s["id"], s["dur"])
    for fx in spec.get("fx", []):
        if only and fx["id"] not in only:
            continue
        out = os.path.join(SEG, "fx_" + fx["id"] + ".mov")
        kk = key(fx)
        if not force and os.path.exists(out) and os.path.exists(out + ".spec") and open(out + ".spec").read().split("|")[0] == kk:
            continue
        size = render_fx(fx, out)
        open(out + ".spec", "w").write(kk + "|" + json.dumps(size))
        print("  fx ", fx["id"], size)
