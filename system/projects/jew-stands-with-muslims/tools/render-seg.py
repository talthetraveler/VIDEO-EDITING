# RENDER-SEG - one B-roll segment -> a 1080x1920 / 30 fps clip with no audio, cached by its spec.
#
#   python render-seg.py <broll.json> [--only id,id] [--force]
#
# Kinds (each segment in broll.json "segs"):
#   video  {src, ss, dur, x?, y?, z:[z0,z1], speed?, eq?}   cover-crop to 9:16 aimed at (x, y), slow push z0 -> z1
#   image  {src, dur, x?, y?, z:[z0,z1]}                     a still with a slow push (Ken Burns), never static
#   page   {src (screenshot png), rects:[{x,y,w,h}], dur, top?, z:[z0,z1]}
#          a web page full-bleed (Montana's receipts): drops in (scale 1.10 -> 1.0 in 6 frames), slow push,
#          the phrase's lines get a yellow marker sweep one after another from 0.25 s (multiply, so the text stays black)
#   aroll  -> nothing rendered (the speaker stays on screen; used only to document the plan)
# The clip is written to <out>/<id>.mp4; a .spec.json beside it caches the spec (re-run = free).
import json, os, subprocess, sys, hashlib
from PIL import Image, ImageChops, ImageDraw

FF = "ffmpeg"
W, H, FPS = 1080, 1920, 30


def run(args):
    r = subprocess.run(args, capture_output=True, text=True)
    if r.returncode:
        raise SystemExit("ffmpeg failed: " + r.stderr[-1500:])


def cover_vf(sw, sh, x, y, z0, z1, frames):
    # scale to cover 1.5x the frame (so a 1.15 push stays sharp), then zoompan aimed at (x, y)
    k = max(W * 1.5 / sw, H * 1.5 / sh)
    cw, ch = int(sw * k) // 2 * 2, int(sh * k) // 2 * 2
    # zoom 1.0 in zoompan = the whole input; the input is 1.5x the frame in each direction but only by the covering
    # side, so crop it to exactly 9:16 first around the aim point
    tw, th = (cw, int(cw * 16 / 9)) if cw * 16 / 9 <= ch else (int(ch * 9 / 16), ch)
    tw, th = tw // 2 * 2, th // 2 * 2
    cx = int(max(0, min(cw - tw, cw * x - tw / 2)))
    cy = int(max(0, min(ch - th, ch * y - th / 2)))
    # the aim point INSIDE the 9:16 crop (0.5 unless the crop was clamped at an edge) - the zoom pushes toward it
    fx = (cw * x - cx) / tw
    fy = (ch * y - cy) / th
    zx = f"max(0\\,min(iw-iw/zoom\\,iw*{fx:.4f}-(iw/zoom/2)))"
    zy = f"max(0\\,min(ih-ih/zoom\\,ih*{fy:.4f}-(ih/zoom/2)))"
    return (f"scale={cw}:{ch}:flags=lanczos,crop={tw}:{th}:{cx}:{cy},"
            f"zoompan=z='{z0}+({z1}-{z0})*on/{max(1, frames - 1)}':d=1:x='{zx}':y='{zy}':s={W}x{H}:fps={FPS},setsar=1")


def probe(src):
    o = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height",
                        "-of", "csv=p=0", src], capture_output=True, text=True).stdout.strip().split(",")
    return int(o[0]), int(o[1])


def render_page(s, out):
    img = Image.open(s["src"]).convert("RGB")
    if s.get("cropW") and img.width > s["cropW"]:      # a page that overflows sideways: keep the real column only
        img = img.crop((0, 0, s["cropW"], img.height))
    k = W / img.width
    if img.width != W:
        img = img.resize((W, int(img.height * k)), Image.LANCZOS)
    rects = [{q: v * k for q, v in r.items()} for r in s.get("rects", [])]
    ys = [r["y"] for r in rects] or [0]
    top = s.get("top")
    if top is None:                                  # the phrase sits at ~38 % of the frame
        top = int(min(ys) - H * 0.38)
    top = max(0, min(img.height - H, top))
    canvas = Image.new("RGB", (W, max(H, img.height)), "white")
    canvas.paste(img, (0, 0))
    page = canvas.crop((0, top, W, top + H))
    if s.get("scrim", True):
        # a dark band behind the caption slot (y ~0.68): never a white caption on a white page (Tal's rule)
        sc = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        sd = ImageDraw.Draw(sc)
        for yy in range(1080, 1600):
            a = min(1.0, (yy - 1080) / 180) if yy < 1420 else max(0.0, 1 - (yy - 1420) / 180)
            sd.line([(0, yy), (W, yy)], fill=(8, 10, 14, int(200 * a)))
        page = Image.alpha_composite(page.convert("RGBA"), sc).convert("RGB")
    n = int(round(s["dur"] * FPS))
    z0, z1 = s.get("z", [1.0, 1.06])
    g = page.convert("L")
    dark = [sum(g.crop((int(r["x"]), int(max(0, r["y"] - top)), int(r["x"] + r["w"]), int(max(1, r["y"] - top + r["h"])))).getdata()) /
            max(1, int(r["w"]) * int(r["h"])) < 110 for r in rects]
    t0, per = s.get("hlAt", 0.25), s.get("hlDur", 0.32)
    yellow = (255, 226, 70)
    p = subprocess.Popen([FF, "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                          "-i", "-", "-c:v", "libx264", *(["-preset", "ultrafast", "-qp", "0"] if os.environ.get("JSWM_LOSSLESS") else ["-preset", "veryfast", "-crf", "16"]), "-pix_fmt", "yuv420p", out],
                         stdin=subprocess.PIPE)
    for f in range(n):
        t = f / FPS
        fr = page.copy()
        hl = Image.new("RGB", (W, H), "white")
        d = ImageDraw.Draw(hl)
        ul = ImageDraw.Draw(fr)
        for i, r in enumerate(rects):
            a = (t - t0 - i * per) / per
            if a <= 0:
                continue
            a = min(1.0, a)
            a = 1 - (1 - a) ** 2
            x0, y0 = r["x"] - 6, r["y"] - top - 3
            if dark[i]:          # a dark page: a gold underline (a yellow multiply vanishes on black)
                ul.rectangle([x0, y0 + r["h"] + 2, x0 + (r["w"] + 12) * a, y0 + r["h"] + 14], fill=(250, 204, 39))
            else:
                d.rectangle([x0, y0, x0 + (r["w"] + 12) * a, y0 + r["h"] + 6], fill=yellow)
        fr = ImageChops.multiply(fr, hl)
        # the drop-in: 1.10 -> 1.0 over 6 frames (ease-out), then the slow push z0 -> z1
        if f < 6 and s.get("dropin", True):
            zz = 1.10 - 0.10 * (1 - (1 - f / 6) ** 3)
        else:
            zz = z0 + (z1 - z0) * (f - 6) / max(1, n - 7)
        if abs(zz - 1) > 1e-3:
            cw, ch = int(W / zz), int(H / zz)
            cx = (W - cw) // 2
            cy = int(min(H - ch, max(0, (rects[0]["y"] - top if rects else H * 0.4) - ch * 0.38)))
            fr = fr.crop((cx, cy, cx + cw, cy + ch)).resize((W, H), Image.BILINEAR)
        p.stdin.write(fr.tobytes())
    p.stdin.close()
    p.wait()


P = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def resolve_ai(s):
    """kind "ai": the coordinator drops ai/<id>.mp4 (video) or .jpg/.png (still). Missing = pending, skipped."""
    for ext, kind in ((".mp4", "video"), (".mov", "video"), (".jpg", "image"), (".jpeg", "image"), (".png", "image"), (".webp", "image")):
        f = os.path.join(P, "ai", s["ai"] + ext)
        if os.path.exists(f):
            return dict(s, kind=s.get("aiKind", kind), src=f)
    return None


def render_glitch(s, out):
    film = os.path.join(P, s["src"])
    vf = ("fps=30,split[a][b];[b]rgbashift=rh=-14:bh=14:gv=4,noise=alls=22:allf=t,"
          "crop=iw-60:ih-60:x='30+24*sin(n*1.9)':y='30+18*cos(n*2.7)',scale=1080:1920[g];"
          "[a][g]overlay=enable='lt(mod(n,7),4)',eq=contrast=1.08:saturation=0.85")
    run([FF, "-v", "error", "-y", "-ss", str(s["ss"]), "-t", f"{s['dur'] + 0.1:.3f}", "-i", film, "-filter_complex", vf,
         "-frames:v", str(int(round(s["dur"] * FPS))), "-an", "-c:v", "libx264", *(["-preset", "ultrafast", "-qp", "0"] if os.environ.get("JSWM_LOSSLESS") else ["-preset", "veryfast", "-crf", "16"]),
         "-pix_fmt", "yuv420p", "-color_range", "tv", out])


FONTS = "C:/Users/taldo/Downloads/videos to edit/system/assets-fonts/"


def _font(name, size, var=None):
    from PIL import ImageFont
    f = ImageFont.truetype(FONTS + name, size)
    if var:
        try:
            f.set_variation_by_name(var)
        except Exception:
            pass
    return f


def _card_image(s):
    """The photo as a print: optional crop, optional pixelated region + tag, white border, rounded, soft shadow."""
    from PIL import ImageFilter
    im = Image.open(s["src"]).convert("RGB")
    if s.get("crop"):
        im = im.crop(tuple(int(v) for v in s["crop"]))
    cw = s.get("w", 860)
    im = im.resize((cw, int(im.height * cw / im.width)), Image.LANCZOS)
    if s.get("pixelate"):                      # a face that cannot be shown (Dr Jonna V6 device)
        x0, y0, x1, y1 = [int(v * (cw if i % 2 == 0 else im.height)) for i, v in enumerate(s["pixelate"])]
        reg = im.crop((x0, y0, x1, y1))
        reg = reg.resize((max(1, (x1 - x0) // 34), max(1, (y1 - y0) // 34)), Image.BILINEAR).resize((x1 - x0, y1 - y0), Image.NEAREST)
        reg = reg.filter(ImageFilter.GaussianBlur(14))           # pixelated AND blurred: reads as "hidden", unrecognisable
        m = Image.new("L", reg.size, 0)
        ImageDraw.Draw(m).ellipse([0, 0, reg.width - 1, reg.height - 1], fill=255)
        m = m.filter(ImageFilter.GaussianBlur(18))
        im.paste(reg, (x0, y0), m)
    b = s.get("border", 18)
    card = Image.new("RGBA", (im.width + 2 * b, im.height + 2 * b), (255, 255, 255, 255))
    card.paste(im, (b, b))
    if s.get("tag"):                           # a yellow box stamp (Dr Jonna V6 "in 1995")
        d = ImageDraw.Draw(card)
        f = _font("SourceSerif4.ttf", 46, "Bold Italic")
        tw = int(f.getlength(s["tag"])) + 44
        tx, ty = (card.width - tw) // 2, card.height - b - 110
        d.rectangle([tx, ty, tx + tw, ty + 70], fill=(250, 204, 39))
        d.text((tx + 22, ty + 8), s["tag"], font=f, fill=(15, 15, 15))
    mask = Image.new("L", card.size, 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, card.width - 1, card.height - 1], radius=14, fill=255)
    card.putalpha(mask)
    if s.get("torn") or s.get("tape"):
        card = _paperize(card, s.get("seed", 5), s.get("torn", False), s.get("tape", False))
    return card


def _backdrop(s, frame_src=None):
    """The blurred, darkened cover of the photo itself (or a white page) - what the card floats over."""
    from PIL import ImageFilter, ImageEnhance
    if s.get("bg") == "white":
        return Image.new("RGB", (W, H), (236, 236, 233))
    if s.get("bg") == "paper":                 # parchment (the "Levels of editing" reference's paper-collage finish)
        import random
        rnd = random.Random(7)
        base = Image.new("RGB", (W // 4, H // 4), (224, 211, 186))
        px = base.load()
        for yy in range(base.height):
            for xx in range(base.width):
                n = rnd.randint(-14, 14)
                px[xx, yy] = (224 + n, 211 + n, 186 + n - 4)
        base = base.resize((W, H), Image.BICUBIC).filter(ImageFilter.GaussianBlur(1.2))
        vig = Image.new("L", (W, H), 0)
        ImageDraw.Draw(vig).ellipse([-W * 0.25, -H * 0.15, W * 1.25, H * 1.15], fill=255)
        vig = vig.filter(ImageFilter.GaussianBlur(160))
        dark = ImageEnhance.Brightness(base).enhance(0.62)
        out = Image.composite(base, dark, vig)
        # a dark top band: the SA logo (white THE SOCIAL) must stay visible top right (Montana flagged a missing logo)
        top = Image.new("L", (W, H), 0)
        td = ImageDraw.Draw(top)
        for yy in range(0, 460):
            td.line([(0, yy), (W, yy)], fill=int(255 * (1 - yy / 460) ** 1.3))
        return Image.composite(ImageEnhance.Brightness(out).enhance(0.28), out, top)
    im = frame_src or Image.open(s.get("bgsrc", s["src"])).convert("RGB")
    if s.get("crop") and not s.get("bgsrc"):
        im = im.crop(tuple(int(v) for v in s["crop"]))
    k = max(W / im.width, H / im.height) * 1.1
    im = im.resize((int(im.width * k), int(im.height * k)), Image.BILINEAR)
    im = im.crop(((im.width - W) // 2, (im.height - H) // 2, (im.width - W) // 2 + W, (im.height - H) // 2 + H))
    im = im.filter(ImageFilter.GaussianBlur(38))
    return ImageEnhance.Brightness(im).enhance(s.get("bgDim", 0.55))


def _shadowed(card):
    from PIL import ImageFilter
    pad = 60
    sh = Image.new("RGBA", (card.width + 2 * pad, card.height + 2 * pad), (0, 0, 0, 0))
    a = card.split()[3].point(lambda v: int(v * 0.55))
    sh.paste((0, 0, 0, 255), (pad + 10, pad + 22), a)
    sh = sh.filter(ImageFilter.GaussianBlur(22))
    sh.alpha_composite(card, (pad, pad))
    return sh


def render_card(s, out):
    """kind "card": a tilted photo print floating over its own blurred backdrop; drops in (6 frames), settles, pushes.
    A video src plays INSIDE the print (a framed video window)."""
    n = int(round(s["dur"] * FPS))
    isvid = os.path.splitext(s["src"])[1].lower() in (".mp4", ".webm", ".mov")
    if isvid:
        vw, vh = probe(s["src"])
        rd = subprocess.Popen([FF, "-v", "error", "-ss", str(s.get("ss", 0)), "-t", f"{s['dur'] + 0.2:.3f}", "-i", s["src"], "-vf", "fps=30",
                               "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
        first = Image.frombytes("RGB", (vw, vh), rd.stdout.read(vw * vh * 3))
        tmp = os.path.join(os.path.dirname(out), "_vframe.png"); first.save(tmp)
        s = dict(s, src=tmp)
    bg = _backdrop(s)
    if s.get("bg") == "paper":                 # a soft dark band under the caption slot: white captions stay readable on paper
        band = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        bd = ImageDraw.Draw(band)
        for yy in range(1140, 1560):
            a = min(1.0, (yy - 1140) / 150) if yy < 1410 else max(0.0, 1 - (yy - 1410) / 150)
            bd.line([(0, yy), (W, yy)], fill=(20, 14, 8, int(150 * a)))
        bg = Image.alpha_composite(bg.convert("RGBA"), band).convert("RGB")
    card = _shadowed(_card_image(s))
    tilt = s.get("tilt", -4)
    cy = s.get("cy", 860)
    if s.get("credit"):
        f = _font("Montserrat.ttf", 30, "Bold")
        ImageDraw.Draw(bg).text((46, 236), s["credit"], font=f, fill=(255, 255, 255), stroke_width=2, stroke_fill=(0, 0, 0))
    z0, z1 = s.get("z", [1.0, 1.05])
    p = subprocess.Popen([FF, "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                          "-i", "-", "-c:v", "libx264", *(["-preset", "ultrafast", "-qp", "0"] if os.environ.get("JSWM_LOSSLESS") else ["-preset", "veryfast", "-crf", "16"]), "-pix_fmt", "yuv420p", out],
                         stdin=subprocess.PIPE)
    for f in range(n):
        e = min(1.0, f / 7)
        e = 1 - (1 - e) ** 3
        zz = (1.12 - 0.12 * e) * (z0 + (z1 - z0) * f / max(1, n - 1))
        rot = tilt * (1.8 - 0.8 * e)
        if isvid and f > 0:
            raw = rd.stdout.read(vw * vh * 3)
            if len(raw) == vw * vh * 3:
                Image.frombytes("RGB", (vw, vh), raw).save(tmp)
                card = _shadowed(_card_image(s))
        c = card.resize((int(card.width * zz), int(card.height * zz)), Image.BILINEAR).rotate(rot, resample=Image.BICUBIC, expand=True)
        fr = bg.copy().convert("RGBA")
        fr.alpha_composite(c, (int(W / 2 - c.width / 2), int(cy - c.height / 2 + 70 * (1 - e))))
        p.stdin.write(fr.convert("RGB").tobytes())
    p.stdin.close()
    p.wait()


def render_split(s, out):
    """kind "split": Iman's own shot scaled down into the lower part of the frame with feathered edges over a blurred
    copy of himself, a photo print behind/above his head (Dr Jonna V6: the speaker in front of the photos)."""
    from PIL import ImageFilter
    n = int(round(s["dur"] * FPS))
    film = os.path.join(P, s["film"])
    sc = s.get("scale", 0.72)
    fw, fh = int(W * sc) // 2 * 2, int(H * sc) // 2 * 2
    fx, fy = (W - fw) // 2, H - fh
    mask = Image.new("L", (fw, fh), 255)
    md = ImageDraw.Draw(mask)
    feather = 170
    for i in range(feather):                       # top edge fades out, sides a little
        a = int(255 * (i / feather) ** 1.4)
        md.line([(0, i), (fw, i)], fill=a)
    side = Image.new("L", (fw, fh), 255)
    sd = ImageDraw.Draw(side)
    for i in range(60):
        a = int(255 * i / 60)
        sd.line([(i, 0), (i, fh)], fill=a)
        sd.line([(fw - 1 - i, 0), (fw - 1 - i, fh)], fill=a)
    from PIL import ImageChops
    mask = ImageChops.multiply(mask, side)
    card = _shadowed(_card_image(dict(s, w=s.get("w", 640))))
    card = card.rotate(s.get("tilt", 3), resample=Image.BICUBIC, expand=True)
    rd = subprocess.Popen([FF, "-v", "error", "-ss", str(s["ss"]), "-t", f"{s['dur'] + 0.1:.3f}", "-i", film, "-vf", "fps=30",
                           "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    p = subprocess.Popen([FF, "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                          "-i", "-", "-c:v", "libx264", *(["-preset", "ultrafast", "-qp", "0"] if os.environ.get("JSWM_LOSSLESS") else ["-preset", "veryfast", "-crf", "16"]), "-pix_fmt", "yuv420p", out],
                         stdin=subprocess.PIPE)
    for f in range(n):
        raw = rd.stdout.read(W * H * 3)
        if len(raw) < W * H * 3:
            break
        src = Image.frombytes("RGB", (W, H), raw)
        if f % 6 == 0:
            bg = src.resize((W // 8, H // 8)).filter(ImageFilter.GaussianBlur(6)).resize((W, H), Image.BILINEAR)
        fr = bg.copy().convert("RGBA")
        e = 1 - (1 - min(1.0, f / 7)) ** 3
        cy = s.get("cy", 380) + int(60 * (1 - e))
        cc = card if e >= 1 else card.resize((int(card.width * (1.1 - 0.1 * e)), int(card.height * (1.1 - 0.1 * e))))
        fg = src.resize((fw, fh), Image.LANCZOS)
        fr.paste(fg, (fx, fy), mask)
        fr.alpha_composite(cc, (W // 2 - cc.width // 2, cy - cc.height // 2))   # the print sits over the top of his frame
        p.stdin.write(fr.convert("RGB").tobytes())
    rd.stdout.close()
    p.stdin.close()
    p.wait()


BGDIR = "A:/CLAUDE WORK/studio-data/iman-broll/bg/"
MATTE = "A:/CLAUDE WORK/studio-data/iman-broll/matte/"


class RGBAReader:
    """Frames from a video (rgba for ProRes 4444 mattes, rgb otherwise), one at a time."""
    def __init__(self, src, ss, n, size=None, alpha=True):
        w, h = probe(src)
        self.w, self.h = (size or (w, h))
        self.bpp = 4 if alpha else 3
        vf = "fps=30" + (f",scale={self.w}:{self.h}" if size else "")
        self.p = subprocess.Popen([FF, "-v", "error", "-ss", f"{ss:.3f}", "-i", src, "-frames:v", str(n), "-vf", vf, "-f", "rawvideo",
                                   "-pix_fmt", "rgba" if alpha else "rgb24", "-"], stdout=subprocess.PIPE)
        self.last = None

    def next(self):
        raw = self.p.stdout.read(self.w * self.h * self.bpp)
        if len(raw) == self.w * self.h * self.bpp:
            self.last = Image.frombytes("RGBA" if self.bpp == 4 else "RGB", (self.w, self.h), raw)
        return self.last


def _ease(f, n):
    a = max(0.0, min(1.0, f / max(1, n)))
    return 1 - (1 - a) ** 3


def _paperize(card, seed=3, torn=True, tape=True):
    """V3 finish (Alliance reel): a ragged torn edge, paper grain on the white border, and 1-2 strips of masking tape."""
    import random
    from PIL import ImageFilter
    rnd = random.Random(seed)
    w, h = card.size
    if torn:
        m = Image.new("L", (w, h), 0)
        pts = []
        step = 9
        for x in range(0, w + step, step):
            pts.append((min(x, w), rnd.randint(0, 7)))
        for y in range(0, h + step, step):
            pts.append((w - rnd.randint(0, 7), min(y, h)))
        for x in range(w, -step, -step):
            pts.append((max(x, 0), h - rnd.randint(0, 7)))
        for y in range(h, -step, -step):
            pts.append((rnd.randint(0, 7), max(y, 0)))
        ImageDraw.Draw(m).polygon(pts, fill=255)
        card.putalpha(ImageChops.multiply(card.split()[3], m))
    g = Image.effect_noise((w, h), 28).convert("L").point(lambda v: 236 + (v - 128) // 12)
    border = Image.merge("RGB", (g, g, g.point(lambda v: v - 8)))
    inner = card.convert("RGB")
    # grain only where the card is near-white (the border), the photo stays clean
    wm = inner.convert("L").point(lambda v: 255 if v > 238 else 0).filter(ImageFilter.GaussianBlur(1))
    inner = Image.composite(border, inner, wm)
    out = inner.convert("RGBA")
    out.putalpha(card.split()[3])
    if tape:
        for k in range(rnd.choice((1, 2))):
            tw, th = int(w * 0.32), 52
            t = Image.new("RGBA", (tw, th), (236, 226, 196, 175))
            td = ImageDraw.Draw(t)
            for x in range(0, tw, 6):
                td.line([(x, 0), (x, 3 + rnd.randint(0, 3))], fill=(0, 0, 0, 0))
                td.line([(x, th - 1), (x, th - 4 - rnd.randint(0, 3))], fill=(0, 0, 0, 0))
            t = t.rotate(rnd.choice((-1, 1)) * rnd.uniform(28, 40), expand=True, resample=Image.BICUBIC)
            cx = int(w * (0.08 if k == 0 else 0.92))
            big = Image.new("RGBA", (w + t.width, h + t.height), (0, 0, 0, 0))
            big.alpha_composite(out, (t.width // 2, t.height // 2))
            big.alpha_composite(t, (cx, 0))
            out = big
    return out


def _print(im, circle=False, border=16, torn=False, tape=False, seed=3):
    """A photo as a print (white border, rounded, shadow) or a circle portrait (white ring)."""
    im = im.convert("RGB")
    if circle:
        s = min(im.width, im.height)
        im = im.crop(((im.width - s) // 2, (im.height - s) // 2, (im.width - s) // 2 + s, (im.height - s) // 2 + s))
        ring = Image.new("RGBA", (s + 2 * border, s + 2 * border), (0, 0, 0, 0))
        d = ImageDraw.Draw(ring)
        d.ellipse([0, 0, ring.width - 1, ring.height - 1], fill=(255, 255, 255, 255))
        m = Image.new("L", (s, s), 0)
        ImageDraw.Draw(m).ellipse([0, 0, s - 1, s - 1], fill=255)
        ring.paste(im, (border, border), m)
        return _shadowed(ring)
    card = Image.new("RGBA", (im.width + 2 * border, im.height + 2 * border), (255, 255, 255, 255))
    card.paste(im, (border, border))
    m = Image.new("L", card.size, 0)
    ImageDraw.Draw(m).rounded_rectangle([0, 0, card.width - 1, card.height - 1], radius=12, fill=255)
    card.putalpha(m)
    if torn or tape:
        card = _paperize(card, seed, torn, tape)
    return _shadowed(card)


_GEO = None


def _country_poly(name):
    global _GEO
    if _GEO is None:
        _GEO = json.load(open("C:/Users/taldo/Downloads/videos to edit/system/tools/maps/geo/countries.geojson", encoding="utf-8"))
    for f in _GEO["features"]:
        pr = f["properties"]
        if name.lower() in [str(pr.get(k, "")).lower() for k in ("NAME", "name", "ADMIN", "NAME_EN", "admin")]:
            g = f["geometry"]
            polys = g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]
            return [p[0] for p in polys]
    raise SystemExit("no country " + name)


def _all_polys():
    _country_poly("Iran")
    out = []
    for f in _GEO["features"]:
        g = f["geometry"]
        if not g:
            continue
        polys = g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]
        out += [p[0] for p in polys]
    return out


def _draw_map(L, fr):
    """A flat paper-collage map: the named countries filled, the others as faint outlines (equirectangular, cropped)."""
    lon0, lon1, lat0, lat1 = L["bbox"]
    x0, y0, w, h = L["box"]
    def P(lon, lat):
        return (x0 + (lon - lon0) / (lon1 - lon0) * w, y0 + (lat1 - lat) / (lat1 - lat0) * h)
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    for poly in _all_polys():
        pts = [P(a, b) for a, b in poly]
        if all(p[0] < x0 - 200 or p[0] > x0 + w + 200 for p in pts):
            continue
        d.polygon(pts, fill=tuple(L.get("land", (205, 190, 160, 255))), outline=(150, 132, 104, 255))
    for name, col in L.get("fill", {}).items():
        for poly in _country_poly(name):
            d.polygon([P(a, b) for a, b in poly], fill=tuple(col), outline=(90, 60, 30, 255))
    m = Image.new("L", (W, H), 0)
    ImageDraw.Draw(m).rounded_rectangle([x0, y0, x0 + w, y0 + h], radius=10, fill=255)
    lay.putalpha(ImageChops.multiply(lay.split()[3], m))
    fr.alpha_composite(lay)
    return P


def render_comp(s, out):
    """kind "comp": the "Levels of editing" finish - a drawn backdrop, prints / circles / framed videos placed around and
    BEHIND him, Iman as a true cut-out (hyperframes remove-background matte of the zoom-free A-roll), collage maps,
    dashed arrows and cut-out figures. Layers are drawn in order; each enters on its own time."""
    n = int(round(s["dur"] * FPS))
    bgname = s.get("bg", "violet")
    bg = Image.open(bgname if os.path.exists(bgname) else BGDIR + bgname + ".png").convert("RGB")
    if s.get("capband", bgname in ("parchment", "newsprint")):
        band = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        bd = ImageDraw.Draw(band)
        for yy in range(1140, 1560):
            a = min(1.0, (yy - 1140) / 150) if yy < 1410 else max(0.0, 1 - (yy - 1410) / 150)
            bd.line([(0, yy), (W, yy)], fill=(20, 14, 8, int(150 * a)))
        bg = Image.alpha_composite(bg.convert("RGBA"), band).convert("RGB")
    wins = json.load(open(MATTE + "windows.json"))
    readers, statics = {}, {}
    for i, L in enumerate(s["layers"]):
        t = L["type"]
        if t == "iman":
            w = next(w for w in wins if w["film0"] - 0.02 <= s["t"] <= w["film1"])   # a few frames past the window end hold its last frame
            ss = w["offset_frames"] / 30 + (s["t"] - w["film0"])
            readers[i] = RGBAReader(MATTE + "windows_matte.mov", ss, n + 2)
        elif t == "figure":
            readers[i] = RGBAReader(L["src"], L.get("ss", 0), n + 2)
        elif t == "photo" and L.get("video"):
            vw, vh = probe(L["src"])
            readers[i] = RGBAReader(L["src"], L.get("ss", 0), n + 2, alpha=False)
        elif t == "png":
            im = Image.open(L["src"]).convert("RGBA")
            k = L["w"] / im.width
            statics[i] = im.resize((int(im.width * k), int(im.height * k)), Image.LANCZOS)
        elif t == "stamp":
            f = _font("SourceSerif4.ttf", L.get("size", 64), "Bold")
            tw = int(f.getlength(L["text"])) + 60
            st_ = Image.new("RGBA", (tw, int(L.get("size", 64) * 1.55)), (0, 0, 0, 0))
            ImageDraw.Draw(st_).rectangle([0, 0, st_.width - 1, st_.height - 1], fill=tuple(L.get("fill", (250, 204, 39, 255))))
            ImageDraw.Draw(st_).text((30, int(L.get("size", 64) * 0.18)), L["text"], font=f, fill=(18, 14, 10, 255))
            statics[i] = _shadowed(st_)
        elif t == "photo":
            im = Image.open(L["src"]).convert("RGB")
            if L.get("crop"):
                im = im.crop(tuple(int(v) for v in L["crop"]))
            k = L["w"] / im.width
            im = im.resize((int(im.width * k), int(im.height * k)), Image.LANCZOS)
            statics[i] = _print(im, L.get("circle", False), torn=L.get("torn", False), tape=L.get("tape", False), seed=i + 3)
    p = subprocess.Popen([FF, "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", *(["-preset", "ultrafast", "-qp", "0"] if os.environ.get("JSWM_LOSSLESS") else ["-preset", "veryfast", "-crf", "16"]), "-pix_fmt", "yuv420p", "-color_range", "tv", out],
                         stdin=subprocess.PIPE)
    z0, z1 = s.get("z", [1.0, 1.03])
    for f in range(n):
        fr = bg.copy().convert("RGBA")
        for i, L in enumerate(s["layers"]):
            t = L["type"]
            st = int(round(L.get("at", 0) * FPS))
            if f < st:
                if t in readers:
                    readers[i].next() if t != "iman" else None
                continue
            e = _ease(f - st, L.get("in", 7))
            if t == "map":
                P = _draw_map(L, fr)
                L["_P"] = P
            elif t == "arrow":
                pts = L["pts"]
                prog = _ease(f - st, int(L.get("draw", 1.2) * FPS))
                segs = list(zip(pts[:-1], pts[1:]))
                tot = sum(((b[0] - a[0]) ** 2 + (b[1] - a[1]) ** 2) ** 0.5 for a, b in segs)
                left = tot * prog
                d = ImageDraw.Draw(fr)
                last = pts[0]
                for a, b in segs:
                    sl = ((b[0] - a[0]) ** 2 + (b[1] - a[1]) ** 2) ** 0.5
                    if left <= 0:
                        break
                    u = min(1.0, left / sl)
                    steps = int(sl * u / 26)
                    for k in range(steps):
                        q0 = k / max(1, sl / 26)
                        q1 = min(u, (k + 0.55) / max(1, sl / 26))
                        d.line([(a[0] + (b[0] - a[0]) * q0, a[1] + (b[1] - a[1]) * q0), (a[0] + (b[0] - a[0]) * q1, a[1] + (b[1] - a[1]) * q1)],
                               fill=tuple(L.get("color", (40, 28, 18, 255))), width=L.get("width", 9))
                    last = (a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u)
                    left -= sl
                if prog >= 0.98:
                    a, b = pts[-2], pts[-1]
                    import math
                    ang = math.atan2(b[1] - a[1], b[0] - a[0])
                    hl = 34
                    d.polygon([b, (b[0] - hl * math.cos(ang - 0.45), b[1] - hl * math.sin(ang - 0.45)),
                               (b[0] - hl * math.cos(ang + 0.45), b[1] - hl * math.sin(ang + 0.45))], fill=tuple(L.get("color", (40, 28, 18, 255))))
            elif t == "iman":
                im = readers[i].next()
                if im is None:
                    continue
                sc = L.get("scale", 0.9) * (z0 + (z1 - z0) * f / max(1, n - 1))
                c = im.resize((int(im.width * sc), int(im.height * sc)), Image.LANCZOS)
                if c.width < W + 4:          # his shoulders run off the source frame: fade the frame's side edges so no straight cut shows
                    if "_ramp" not in L or L["_ramp"].size != c.size:
                        r = Image.new("L", c.size, 255)
                        rd = ImageDraw.Draw(r)
                        fw = L.get("fade", 110)
                        for xx in range(fw):
                            a = int(255 * (xx / fw) ** 1.6)
                            rd.line([(xx, 0), (xx, c.height)], fill=a)
                            rd.line([(c.width - 1 - xx, 0), (c.width - 1 - xx, c.height)], fill=a)
                        L["_ramp"] = r
                    c.putalpha(ImageChops.multiply(c.split()[3], L["_ramp"]))
                x = int(L.get("cx", 540) - c.width / 2)
                y = int(L.get("bottom", 1920) - c.height)
                if "facey" in L:                     # place him by his eye line (eyes ~0.37 of the frame), fade the cut at his chest
                    y = int(L["facey"] - 0.37 * c.height)
                    if y + c.height > H - 2:
                        pass
                    else:
                        key = ("_bramp", c.size)
                        if L.get("_bkey") != key:
                            r = Image.new("L", c.size, 255)
                            rd = ImageDraw.Draw(r)
                            fh = L.get("fadeb", 260)
                            for yy in range(fh):
                                rd.line([(0, c.height - 1 - yy), (c.width, c.height - 1 - yy)], fill=int(255 * (yy / fh) ** 1.5))
                            L["_br"], L["_bkey"] = r, key
                        c.putalpha(ImageChops.multiply(c.split()[3], L["_br"]))
                ent = L.get("enter", "cut")
                q_ = min(1.0, f / 10)                # V4: smoothstep over 10 frames (V3's 6-frame cubic jumped most of the way on frame 1)
                ee = q_ * q_ * (3 - 2 * q_)
                if ent == "slide-l":
                    x -= int(760 * (1 - ee))
                elif ent == "slide-r":
                    x += int(760 * (1 - ee))
                elif ent == "rise":
                    y += int(420 * (1 - ee))
                elif ent == "pop" and ee < 1:
                    q = 0.75 + 0.25 * ee
                    c = c.resize((max(2, int(c.width * q)), max(2, int(c.height * q))), Image.BILINEAR)
                    x += int(c.width * (1 - q) / (2 * q)); y += int(c.height * (1 - q) / q)
                fr.alpha_composite(c, (x, y))
            elif t == "figure":
                im = readers[i].next()
                if im is None:
                    continue
                if L.get("crop"):
                    im = im.crop(tuple(L["crop"]))
                k = L["h"] / im.height
                c = im.resize((int(im.width * k), int(im.height * k)), Image.LANCZOS)
                if L.get("flip"):
                    c = c.transpose(Image.FLIP_LEFT_RIGHT)
                a = (f - st) / max(1, n - st - 1)
                x = int(L["x0"] + (L["x1"] - L["x0"]) * a - c.width / 2)
                y = int(L["y"] - c.height)
                fr.alpha_composite(c, (x, y))
            elif t in ("photo", "png", "stamp"):
                if L.get("video"):
                    raw = readers[i].next()
                    im = raw.copy()
                    if L.get("crop"):
                        im = im.crop(tuple(int(v) for v in L["crop"]))
                    k = L["w"] / im.width
                    card = _print(im.resize((int(im.width * k), int(im.height * k)), Image.BILINEAR), L.get("circle", False),
                                  torn=L.get("torn", False), tape=L.get("tape", False), seed=i + 3)
                else:
                    card = statics[i]
                ent = L.get("enter", "drop")
                sc = (1.12 - 0.12 * e) if ent == "drop" else (0.2 + 0.8 * e if ent == "pop" else 1.0)
                sc *= 1 + L.get("grow", 0.03) * (f - st) / max(1, n)
                rot = L.get("tilt", 0) * (1.6 - 0.6 * e)
                c = card.resize((max(2, int(card.width * sc)), max(2, int(card.height * sc))), Image.BILINEAR)
                if rot:
                    c = c.rotate(rot, resample=Image.BICUBIC, expand=True)
                if e < 1:
                    a = c.split()[3].point(lambda v: int(v * min(1.0, e * 1.6)))
                    c.putalpha(a)
                dx = {"slide-l": -700 * (1 - e), "slide-r": 700 * (1 - e)}.get(ent, 0)
                dy = 60 * (1 - e) if ent == "drop" else 0
                fr.alpha_composite(c, (int(L["cx"] - c.width / 2 + dx), int(L["cy"] - c.height / 2 + dy)))
        if s.get("credit"):
            ImageDraw.Draw(fr).text((46, 236), s["credit"], font=_font("Montserrat.ttf", 28, "Bold"), fill=(255, 255, 255, 255),
                                    stroke_width=2, stroke_fill=(0, 0, 0, 255))
        p.stdin.write(fr.convert("RGB").tobytes())
    p.stdin.close()
    p.wait()


def render(s, out):
    k = s["kind"]
    if k == "comp":
        return render_comp(s, out)
    if k == "glitch":
        return render_glitch(s, out)
    if k == "card":
        return render_card(s, out)
    if k == "split":
        return render_split(s, out)
    dur = s["dur"]
    frames = int(round(dur * FPS))
    if k == "page":
        return render_page(s, out)
    z0, z1 = s.get("z", [1.0, 1.08])
    x, y = s.get("x", 0.5), s.get("y", 0.5)
    sw, sh = probe(s["src"])
    vf = cover_vf(sw, sh, x, y, z0, z1, frames)
    if s.get("eq"):
        vf = s["eq"] + "," + vf
    if s.get("credit"):
        txt = s["credit"].replace(":", r"\:").replace("'", "")
        vf += (f",drawtext=fontfile='C\\:/Windows/Fonts/arialbd.ttf':text='{txt}':x=46:y=236:fontsize=30:fontcolor=white@0.92:"
               "shadowcolor=black@0.8:shadowx=2:shadowy=2")
    if k == "video":
        sp = s.get("speed", 1.0)
        pre = f"setpts=PTS/{sp}," if sp != 1.0 else ""
        args = [FF, "-v", "error", "-y", "-ss", str(s.get("ss", 0)), "-t", f"{dur * sp + 0.2:.3f}", "-i", s["src"],
                "-vf", f"{pre}fps={FPS}," + vf, "-frames:v", str(frames)]
    else:
        args = [FF, "-v", "error", "-y", "-loop", "1", "-framerate", str(FPS), "-t", f"{dur + 0.2:.3f}", "-i", s["src"],
                "-vf", "format=rgb24," + vf, "-frames:v", str(frames)]
    run(args + ["-an", "-c:v", "libx264", *(["-preset", "ultrafast", "-qp", "0"] if os.environ.get("JSWM_LOSSLESS") else ["-preset", "veryfast", "-crf", "16"]), "-pix_fmt", "yuv420p", "-color_range", "tv", out])


if __name__ == "__main__":
    spec = json.load(open(sys.argv[1], encoding="utf-8"))
    outdir = spec["segDir"]
    os.makedirs(outdir, exist_ok=True)
    only = None
    if "--only" in sys.argv:
        only = set(sys.argv[sys.argv.index("--only") + 1].split(","))
    force = "--force" in sys.argv
    for s in spec["segs"]:
        if s["kind"] == "aroll" or (only and s["id"] not in only):
            continue
        if s["kind"] == "ai":
            r = resolve_ai(s)
            if not r:
                print(f"  .. {s['id']}: AI shot {s['ai']} not delivered yet - his face stays on screen")
                continue
            s = r
        if s["kind"] not in ("glitch", "comp") and not os.path.exists(s.get("src", "")):
            print(f"  !! {s['id']}: missing source {s.get('src')} - skipped")
            continue
        key = hashlib.sha1(json.dumps({k: v for k, v in s.items() if k not in ("why", "t", "sfx")}, sort_keys=True).encode()).hexdigest()[:12]
        out = os.path.join(outdir, f"{s['id']}.mp4")
        meta = out + ".spec"
        if not force and os.path.exists(out) and os.path.exists(meta) and open(meta).read() == key:
            print(f"  cached {s['id']}")
            continue
        render(s, out)
        open(meta, "w").write(key)
        print(f"  rendered {s['id']} ({s['kind']}, {s['dur']:.2f} s)")
