"""build.py [--full] : the zero-dollar recreate of anyway.julia DZ8Jt1fA6ji, told as Tal's story.

One shot per phrase, cut on the same line as her reel (her cut times are her voice's phrase onsets; ours are his).
Layout devices copied from her reel: full-bleed shots, white page + TV / rounded card / folder icon, black page +
letterbox panels, kinetic words (bold sans blue/white + serif italic), star stickers, profile card, B&W->colour,
echo trail, name behind the subject, Follow->Following end. No music (her reel has none), sparse real SFX.
Sources are read-only on A:/COPY 12. Preview 540x960 -> preview/preview.mp4. --full = 1080x1920.
"""
import json, os, re, subprocess, sys, math
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

sys.stdout.reconfigure(encoding="utf8")
FULL = "--full" in sys.argv
SC = 1.0 if FULL else 0.5
W, H = int(1080 * SC), int(1920 * SC)
FPS = 30
PROJ = os.path.dirname(os.path.abspath(__file__))
WK = "A:/CLAUDE WORK/zero-dollar-recreate/work"
C12 = "A:/COPY 12/"
LUT = "C\\:/Users/taldo/Downloads/videos to edit/system/assets-luts/iphone-hlg-hable-to-apple.cube"
FS = "A:/CLAUDE WORK/reels/shorts/fonts/Poppins-Bold.ttf"
FSX = "A:/CLAUDE WORK/reels/shorts/fonts/Poppins-ExtraBold.ttf"
FSS = "A:/CLAUDE WORK/reels/shorts/fonts/Poppins-SemiBold.ttf"
FI = "C:/Windows/Fonts/georgiai.ttf"
SFXD = "C:/Users/taldo/Downloads/videos to edit/skills/toolbox/video-edit-skill/assets/template/assets/sfx/"
BLUE = (119, 170, 225)
WHITE = (255, 255, 255)
PAGE = (253, 250, 254)
BLACK = (1, 0, 2)
os.makedirs(WK, exist_ok=True)
os.makedirs(os.path.join(PROJ, "preview"), exist_ok=True)


def s(v):
    return int(round(v * SC))


# ---------------------------------------------------------------- voice: trim pauses, remap word times
words = json.load(open(f"{WK}/vo_a.words.json"))
SR = 48000
raw = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f"{WK}/vo_a.mp3", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                                   capture_output=True, check=True).stdout, np.float32)
GAP_IN, GAP_COMMA, GAP_END = 0.06, 0.14, 0.22   # Tal 2026-11-18: no pauses mid-sentence, it should flow
segs, maps, cur, tnew = [], [], 0.0, 0.0
for i in range(len(words) - 1):
    g = words[i + 1][1] - words[i][2]
    w = words[i][0]
    tgt = GAP_END if re.search(r"[.!?:]$", w) else GAP_COMMA if w.endswith(",") else GAP_IN
    if g > tgt:
        a, b = cur, words[i][2] + tgt / 2
        segs.append((a, b)); maps.append((a, b, tnew)); tnew += b - a
        cur = words[i + 1][1] - tgt / 2
a, b = cur, words[-1][2] + 0.3
segs.append((a, b)); maps.append((a, b, tnew)); tnew += b - a
F = int(0.004 * SR)
parts = []
for a, b in segs:
    x = raw[int(a * SR):int(b * SR)].copy()
    if len(x) > 2 * F:
        x[:F] *= np.linspace(0, 1, F); x[-F:] *= np.linspace(1, 0, F)
    parts.append(x)
VOX = np.concatenate(parts)


def remap(t):
    for a, b, n in maps:
        if t <= b + 1e-6:
            return n + max(0.0, t - a)
    return maps[-1][2] + t - maps[-1][0]


WT = [(w, remap(a), remap(e)) for w, a, e in words]
norm = lambda x: re.sub(r"[^a-z0-9']", "", x.lower())


def find(phrase, start=0):
    toks = [norm(t) for t in phrase.split()]
    for i in range(start, len(WT) - len(toks) + 1):
        if [norm(WT[i + k][0]) for k in range(len(toks))] == toks:
            return i
    raise SystemExit(f"anchor not found: {phrase} (from word {start})")


# ---------------------------------------------------------------- graphics
_fc = {}


def font(path, size):
    k = (path, size)
    if k not in _fc:
        _fc[k] = ImageFont.truetype(path, max(8, s(size)))
    return _fc[k]


def text_img(t, style, size, color, shadow):
    f = font({"S": FS, "X": FSX, "I": FI, "M": FSS}[style], size)
    l, tp, r, bt = f.getbbox(t)
    pad = s(24)
    im = Image.new("RGBA", (r - l + 2 * pad, bt - tp + 2 * pad), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    if shadow:
        sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
        ImageDraw.Draw(sh).text((pad - l, pad - tp + s(3)), t, font=f, fill=(0, 0, 0, 110))
        im = Image.alpha_composite(im, sh.filter(ImageFilter.GaussianBlur(s(6))))
        d = ImageDraw.Draw(im)
    d.text((pad - l, pad - tp), t, font=f, fill=color + (255,))
    return im


def star(size, sparkle=False):
    n = s(size) * 2
    im = Image.new("RGBA", (n, n), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    c = n / 2
    if sparkle:   # 4-point sparkle
        pts = []
        for k in range(8):
            r = c * (0.95 if k % 2 == 0 else 0.22)
            a = -math.pi / 2 + k * math.pi / 4
            pts.append((c + r * math.cos(a), c + r * math.sin(a)))
        d.polygon(pts, fill=(255, 244, 200, 255))
        return im.filter(ImageFilter.GaussianBlur(0.6))
    pts = []
    for k in range(10):
        r = c * (0.92 if k % 2 == 0 else 0.42)
        a = -math.pi / 2 + k * math.pi / 5
        pts.append((c + r * math.cos(a), c + r * math.sin(a)))
    d.polygon(pts, fill=(255, 214, 64, 255), outline=(236, 160, 20, 255), width=max(1, s(4)))
    hi = [(c + (p[0] - c) * 0.55, c + (p[1] - c) * 0.55 - n * 0.04) for p in pts]
    d.polygon(hi, fill=(255, 232, 120, 255))
    return im


def bubble(t):
    f = font(FSS, 34)
    l, tp, r, bt = f.getbbox(t)
    pw, ph = r - l + s(44), bt - tp + s(30)
    im = Image.new("RGBA", (pw + s(20), ph + s(20)), (0, 0, 0, 0))
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle((s(10), s(14), s(10) + pw, s(14) + ph), radius=s(22), fill=(0, 0, 0, 90))
    im = Image.alpha_composite(im, sh.filter(ImageFilter.GaussianBlur(s(6))))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((s(10), s(10), s(10) + pw, s(10) + ph), radius=s(22), fill=(255, 255, 255, 255))
    d.text((s(10) + s(22) - l, s(10) + s(15) - tp), t, font=f, fill=(20, 20, 20, 255))
    return im.rotate(12, resample=Image.BICUBIC, expand=True)


def tv_frame(sw, sh):
    """CRT TV body with a transparent screen hole of sw x sh (pixels); returns (img, screen_xy)."""
    bw, bh = int(sw * 1.18), int(sh * 1.42)
    im = Image.new("RGBA", (bw + s(30), bh + s(30)), (0, 0, 0, 0))
    shd = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(shd).rounded_rectangle((s(15), s(22), s(15) + bw, s(22) + bh), radius=s(40), fill=(0, 0, 0, 70))
    im = Image.alpha_composite(im, shd.filter(ImageFilter.GaussianBlur(s(10))))
    body = Image.new("RGBA", (bw, bh), (0, 0, 0, 0))
    g = np.zeros((bh, bw, 4), np.uint8)
    ramp = np.linspace(232, 168, bh)[:, None]
    g[..., 0] = ramp; g[..., 1] = ramp; g[..., 2] = ramp + 6; g[..., 3] = 255
    body = Image.fromarray(g, "RGBA")
    mask = Image.new("L", (bw, bh), 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, bw - 1, bh - 1), radius=s(40), fill=255)
    im.paste(body, (s(15), s(15)), mask)
    d = ImageDraw.Draw(im)
    sx, sy = s(15) + (bw - sw) // 2, s(15) + int(bw * 0.07)
    d.rounded_rectangle((sx - s(14), sy - s(14), sx + sw + s(14), sy + sh + s(14)), radius=s(34), fill=(70, 70, 76, 255))
    # control strip
    cy = sy + sh + (s(15) + bh - (sy + sh)) // 2
    for k in range(5):
        x0 = sx + int(sw * 0.30) + k * s(34)
        d.ellipse((x0, cy - s(8), x0 + s(16), cy + s(8)), fill=(90, 90, 96, 255))
    d.rounded_rectangle((sx + int(sw * 0.75), cy - s(9), sx + sw - s(10), cy + s(9)), radius=s(6), fill=(120, 120, 128, 255))
    hole = Image.new("L", im.size, 255)
    ImageDraw.Draw(hole).rounded_rectangle((sx, sy, sx + sw, sy + sh), radius=s(26), fill=0)
    a = np.array(im); a[..., 3] = np.minimum(a[..., 3], np.array(hole))
    return Image.fromarray(a, "RGBA"), (sx, sy)


def folder_icon(wd):
    hh = int(wd * 0.74)
    im = Image.new("RGBA", (wd + s(20), hh + s(20)), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((s(10), s(10), s(10) + int(wd * 0.42), s(10) + int(hh * 0.3)), radius=s(12), fill=(88, 176, 238, 255))
    d.rounded_rectangle((s(10), s(10) + int(hh * 0.14), s(10) + wd, s(10) + hh), radius=s(16), fill=(110, 200, 250, 255))
    d.rounded_rectangle((s(10), s(10) + int(hh * 0.26), s(10) + wd, s(10) + hh), radius=s(16), fill=(126, 212, 255, 255))
    return im


def rounded(img, r):
    m = Image.new("L", img.size, 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, img.size[0] - 1, img.size[1] - 1), radius=r, fill=255)
    img = img.convert("RGBA"); img.putalpha(m)
    return img


def profile_card(avatar, following=False, buttons=False):
    cw = s(640)
    chh = s(330 if buttons else 270)
    im = Image.new("RGBA", (cw + s(30), chh + s(30)), (0, 0, 0, 0))
    shd = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(shd).rounded_rectangle((s(15), s(20), s(15) + cw, s(20) + chh), radius=s(30), fill=(0, 0, 0, 80))
    im = Image.alpha_composite(im, shd.filter(ImageFilter.GaussianBlur(s(9))))
    d = ImageDraw.Draw(im)
    x0, y0 = s(15), s(15)
    d.rounded_rectangle((x0, y0, x0 + cw, y0 + chh), radius=s(30), fill=(255, 255, 255, 255))
    av = s(96)
    a = avatar.resize((av, av)).convert("RGBA")
    m = Image.new("L", (av, av), 0); ImageDraw.Draw(m).ellipse((0, 0, av - 1, av - 1), fill=255)
    d.ellipse((x0 + s(26), y0 + s(42), x0 + s(30) + av + s(4), y0 + s(46) + av + s(4)), fill=(230, 60, 120, 255))
    im.paste(a, (x0 + s(30), y0 + s(46)), m)
    fb, fr, fs = font(FS, 27), font(FSS, 22), font(FSS, 19)
    d.text((x0 + s(150), y0 + s(34)), "The Side Quester", font=fb, fill=(15, 15, 15, 255))
    for k, (n, lab) in enumerate((("1", "post"), ("0", "followers"), ("0", "following"))):
        xx = x0 + s(150) + k * s(150)
        d.text((xx, y0 + s(80)), n, font=fb, fill=(15, 15, 15, 255))
        d.text((xx, y0 + s(116)), lab, font=fs, fill=(30, 30, 30, 255))
    bio = ["day 1 of traveling the world with no money", "no plan, just a camera and a backpack"]
    for k, line in enumerate(bio):
        d.text((x0 + s(30), y0 + s(168) + k * s(32)), line, font=fr, fill=(25, 25, 25, 255))
    if buttons:
        by = y0 + s(250)
        bw3 = (cw - s(60) - s(20)) // 3
        labels = [("Following" if following else "Follow"), "Message", "Email"]
        for k, lab in enumerate(labels):
            bx = x0 + s(30) + k * (bw3 + s(10))
            fill = (239, 239, 239, 255) if (k > 0 or following) else (74, 93, 249, 255)
            col = (20, 20, 20, 255) if (k > 0 or following) else (255, 255, 255, 255)
            d.rounded_rectangle((bx, by, bx + bw3, by + s(52)), radius=s(14), fill=fill)
            ff = font(FS, 21)
            l, tp, r, bt = ff.getbbox(lab)
            d.text((bx + (bw3 - (r - l)) // 2 - l, by + (s(52) - (bt - tp)) // 2 - tp), lab, font=ff, fill=col)
    return im


# ---------------------------------------------------------------- media decode
def probe(p):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=color_transfer,width,height:stream_side_data=rotation",
                        "-of", "json", p], capture_output=True, text=True).stdout
    return json.loads(r)["streams"][0]


def decode(src, t0, dur, bw, bh, fx=0.5, fy=0.5, zoom=1.0, rot=None, speed=1.0):
    """frames (n,bh,bw,3) uint8, cover-cropped into bw x bh, focus fx/fy, HDR tone-mapped with the Apple-fitted LUT."""
    p = src if src.startswith("A:") else C12 + src
    pr = probe(p)
    hdr = pr.get("color_transfer") in ("arib-std-b67", "smpte2084")
    vf = []
    if hdr:
        vf.append("zscale=tin=arib-std-b67:min=bt2020nc:pin=bt2020:rin=tv:t=linear:npl=100,format=gbrpf32le,zscale=p=bt709,"
                  "tonemap=tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv," + f"lut3d=file='{LUT}':interp=tetrahedral")
    if rot:
        vf.append(rot)
    if speed != 1.0:
        vf.append(f"setpts=PTS/{speed}")
    cw, ch = int(bw * zoom), int(bh * zoom)
    vf.append(f"fps={FPS},scale={cw}:{ch}:force_original_aspect_ratio=increase:flags=lanczos")
    vf.append(f"crop={bw}:{bh}:(iw-{bw})*{fx}:(ih-{bh})*{fy},format=rgb24")
    n = int(round(dur * FPS))
    r = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t0:.3f}", "-i", p, "-t", f"{dur * speed + 0.5:.3f}", "-an", "-vf", ",".join(vf),
                        "-frames:v", str(n), "-f", "rawvideo", "-"], capture_output=True)
    a = np.frombuffer(r.stdout, np.uint8)
    k = len(a) // (bw * bh * 3)
    assert k > 0, f"no frames from {p}: {r.stderr.decode()[-400:]}"
    a = a[:k * bw * bh * 3].reshape(k, bh, bw, 3)
    if k < n:
        a = np.concatenate([a, np.repeat(a[-1:], n - k, 0)])
    return a, hdr


# ---------------------------------------------------------------- the edit
# Each shot: anchor = first words of its line (the cut lands just before them), layout, media, text.
# Text item: (at, text, style, size, x, y, color[, group]) in 1080x1920 coords; x is the centre.
SHOTS = [
    dict(n="A", at="This is Tal", lay="full", src="a. Mauritania/iCloud Photos/IMG_3540.MP4", t=54.3, fy=0.55,
         why="her: standing in the middle of her street. him: walking up the empty desert road where he hitchhiked, stops facing the lens",
         text=[("This", "this", "S", 96, 250, 820, WHITE, 1), ("is", "is", "S", 96, 860, 820, WHITE, 1),
               ("Tal.", "Tal", "X", 330, 540, 1040, WHITE, 1, "behind"),
               ("He", "he started", "S", 118, 540, 520, WHITE, 2), ("this", "this page", "I", 84, 540, 625, WHITE, 2)],
         card=dict(at="from", x=560, y=1000)),
    dict(n="B", at="Having heard", lay="tv", src="Ecuador/sony videos/00209 (1).MTS", t=5.0, tv_on=0.85,
         why="her: TV switching on, 'aesthetic life'. him: TV switching on to hands counting a stack of dollar bills: 'you need a lot of money'",
         text=[("Having", "having", "S", 112, 450, 420, BLUE, 1), ("heard", "heard", "S", 112, 640, 520, BLUE, 1),
               ("you need", "you need", "I", 84, 540, 470, BLUE, 2), ("a lot", "a lot of", "I", 84, 420, 1265, BLUE, 2),
               ("money", "money", "I", 92, 690, 1350, BLUE, 2)],
         stars=[("money", 800, 700, 70)]),
    dict(n="C", at="a perfect plan", lay="full", src="Greece/IPHONE CLIPS/IMG_4918.MOV", t=0.5, fx=0.6,
         why="her: goofy selfie, 'clever hooks'. him: his finger on a paper map, 'a perfect plan'",
         text=[("a perfect", "a perfect", "S", 112, 540, 400, WHITE, 1), ("plan", "plan", "X", 250, 540, 560, WHITE, 1),
               ("to make", "to make it", "S", 104, 600, 1180, WHITE, 1)],
         sfx=[("plan", "click.mp3", -14)]),
    dict(n="D", at="whatever that means", lay="full", src="a. Mauritania/iCloud Photos/IMG_3794.MOV", t=0.0, fy=0.35,
         why="her: hands on a bookshelf. him: his own deadpan pulled face in the Mauritania desert, 'whatever that means'",
         text=[("whatever", "whatever", "S", 124, 470, 560, WHITE, 1), ("that", "that means", "I", 128, 540, 1170, WHITE, 1)]),
    dict(n="E", at="he has none of that", lay="card", src="oman/gopro vlog/DJI_20250816142611_0509_D.MP4", t=6.0, rot="transpose=1", fx=0.5, fy=0.5,
         why="her: a lonely dog on a beach in a rounded card. him: one tiny figure on an empty Oman desert road",
         text=[("he has", "he has", "I", 118, 540, 470, BLUE, 1), ("none", "none", "X", 230, 540, 1150, BLUE, 1),
               ("of that", "of that..", "I", 66, 540, 1290, BLUE, 1)]),
    dict(n="F", at="Just zero followers", lay="full", src="a mongolia/gopro vlogf/GX012148.MP4", t=3.4, fx=0.5, fy=0.6,
         why="her: lying on the grass on her phone, profile card. him: lying in bed holding his phone up",
         text=[("Just", "just", "S", 120, 330, 470, BLUE, 1), ("zero", "zero followers", "S", 92, 650, 1380, WHITE, 1)],
         card=dict(at="Just", x=540, y=720)),
    dict(n="G", at="an internet full", lay="full", src="Africa Tour - Ethiopia, tanz, vic falls/iCloud Photos/IMG_7336.MP4", t=0.0, fy=0.5, speed=0.93,
         why="her: throwing herself on a bed. him: a crowd of tourists lined up at Victoria Falls, the people who've already done it",
         text=[("an internet", "an internet", "I", 92, 540, 560, WHITE, 1), ("full", "full of", "I", 92, 540, 660, WHITE, 1),
               ("people", "people", "X", 170, 540, 790, WHITE, 1),
               ("already", "already done it", "I", 74, 540, 940, WHITE, 1)]),
    dict(n="H", at="What he does have", lay="full", src="Turkey/iphone clips/IMG_7556.MOV", t=0.3, fy=0.5, bw_until="dream",
         why="her: black-and-white hands over the water, colour on 'a dream'. him: Tal on a Cappadocia cliff looking up at the balloons, colour on 'a dream'",
         text=[("What", "what", "X", 210, 540, 520, BLUE, 1), ("he does", "he does", "S", 120, 540, 640, WHITE, 1),
               ("have", "have?", "X", 210, 540, 760, BLUE, 1), ("a dream", "a dream", "I", 150, 540, 560, WHITE, 2)]),
    dict(n="I", at="to travel the whole", lay="panels2", src="a pakistan/gopro 1 vlog/DJI_20250806190005_0488_D.MP4", t=10.6,
         src2="a pakistan/sony videos/C0035.MP4", t2=1.6, second_at="the whole",
         why="her: two stacked letterbox panels (picnic, train). him: a ride hanging out of a van, then skating under the Passu Cones in Pakistan",
         text=[("to travel", "to travel", "S", 100, 540, 640, WHITE, 1), ("the whole", "the whole", "S", 116, 540, 910, WHITE, 1),
               ("world", "world", "S", 100, 540, 1300, WHITE, 1)]),
    dict(n="J", at="with nothing but", lay="card", src="china/iphone clips/IMG_4101.MP4", t=4.0, fx=0.4, fy=0.5,
         why="her: a folder icon on white. him: on white, a card of him hiking a mountain in China with his backpack, filming",
         text=[("with nothing", "with nothing", "S", 80, 540, 400, BLUE, 1), ("but a", "but a camera", "S", 132, 540, 505, BLUE, 1),
               ("and a", "and a", "S", 80, 540, 1215, BLUE, 1), ("backpack.", "backpack", "S", 140, 540, 1320, BLUE, 1)],
         stars=[("camera", 1000, 430, 52)]),
    dict(n="K", at="Trading his videos", lay="panel", src="a pakistan/gopro 1 vlog/DJI_20250807125519_0573_D.MP4", t=2.9, py=655, ph=607,
         why="her: letterbox of her with a shopping bag, '146K followers' bubble. him: the Pakistan restaurant where he traded a video for a steak dinner",
         text=[("Trading", "trading his", "S", 100, 540, 1335, BLUE, 1), ("videos", "videos", "X", 200, 540, 650, WHITE, 1),
               ("for food", "for food and beds", "S", 76, 540, 1430, BLUE, 1)],
         stars=[("videos", 880, 600, 60)], bubbles=[("food", "free meal", 215, 1215)]),
    dict(n="L", at="and one day", lay="panel", src="a pakistan/gopro 1 vlog/DJI_20250801213527_0002_D.MP4", t=18.6, py=650, ph=610,
         why="her: feet and a suitcase in a letterbox. him: walking an airport with his backpack and skateboard",
         text=[("one day", "one day", "X", 150, 540, 1180, WHITE, 1)]),
    dict(n="M", at="making it all", lay="full", src="a. Mauritania/iCloud Photos/IMG_3212.MP4", t=1.0, fx=0.35,
         why="her: the oval plane window, words stacked. him: his plane window over the Mauritanian coast",
         text=[("making", "making", "S", 110, 540, 740, BLUE, 1), ("it all", "it all", "S", 110, 540, 850, BLUE, 1),
               ("the way", "the way", "S", 110, 540, 960, WHITE, 1), ("around", "around", "S", 120, 540, 1070, WHITE, 1)]),
    dict(n="N", at="the world.", lay="full", src="Africa Tour - Ethiopia, tanz, vic falls/iCloud Photos/IMG_5857.MP4", t=10.6, fy=0.5,
         why="her: 'London' in serif over Big Ben, sparkles. him: 'the world' over him on the edge of Victoria Falls",
         text=[("the world.", "the world", "I", 150, 540, 880, WHITE, 1)],
         sparkles=[(860, 800, 46), (220, 960, 30), (900, 950, 26)]),
    dict(n="O", at="And he's got", lay="card", src="Turkey/iphone clips/IMG_7508.MOV", t=0.0, fy=0.6,
         why="her: a dog at a piano in a rounded card. him: his grin and a peace sign at the Duden waterfall in Turkey",
         text=[("And he's", "he's got", "I", 104, 540, 470, BLUE, 1), ("a plan:", "a plan:", "X", 190, 470, 1170, BLUE, 1)],
         sfx=[("plan:", "pop.mp3", -10)]),
    dict(n="P", at="say yes to", lay="panel", src="a pakistan/gopro 1 vlog/DJI_20250804204926_0298_D.MP4", t=7.4, py=655, ph=607, fx=0.62, flip=True,
         why="her: sitting under a tree while the months flip. him: with the two strangers in Pakistan who took him home, while the countries flip",
         text=[("say yes", "say yes", "S", 112, 540, 600, BLUE, 1), ("to strangers,", "to strangers", "I", 120, 540, 1320, WHITE, 1),
               ("posting", "posting", "I", 150, 540, 600, WHITE, 2), ("the whole", "the whole thing", "S", 96, 540, 1320, BLUE, 2)]),
    dict(n="Q", at="and see where", lay="full", src="a. Mauritania/iCloud Photos/IMG_3445.MP4", t=0.4, live_audio=-16,
         why="her: POV feet walking on stone. him: bare feet walking into the Sahara, with the real sand under them",
         text=[("and see", "and see", "S", 120, 540, 440, WHITE, 1), ("where", "where", "X", 220, 540, 570, BLUE, 1),
               ("it takes", "it takes him", "I", 120, 540, 700, WHITE, 1)]),
    dict(n="R", at="No idea how", lay="panel", src="a. Mauritania/Sd iron ore/C0171.MP4", t=16.0, py=655, ph=607,
         why="her: her face in the wind, letterboxed. him: wrapped in a scarf in the desert wind on the train",
         text=[("No", "no", "S", 110, 250, 1040, WHITE, 1), ("idea", "idea", "S", 110, 800, 1040, WHITE, 1),
               ("how", "how this ends", "I", 64, 540, 1150, WHITE, 1)]),
    dict(n="S", at="but he's going", lay="full", src="a. Mauritania/iCloud Photos/IMG_3540.MP4", t=5.2, fy=0.6, endcard=True,
         why="her: walking away across a field under her profile card, Follow -> Following. him: walking back out to the same desert road, thumb out",
         text=[], sfx=[("anyway.", "click-soft.mp3", -8)]),
]

# timings: cut a hair before the anchor's first word
ends = []
idx = 0
for k, sh in enumerate(SHOTS):
    i = find(sh["at"], idx)
    sh["wi"] = i
    idx = i + 1
for k, sh in enumerate(SHOTS):
    sh["t0"] = 0.0 if k == 0 else round(round((WT[sh["wi"]][1] - 0.04) * FPS) / FPS, 4)
for k, sh in enumerate(SHOTS):
    sh["t1"] = SHOTS[k + 1]["t0"] if k + 1 < len(SHOTS) else round(round((WT[-1][2] + 0.45) * FPS) / FPS, 4)
    sh["dur"] = sh["t1"] - sh["t0"]
TOTAL = SHOTS[-1]["t1"]
NF = int(round(TOTAL * FPS))
print(f"total {TOTAL:.2f}s, {len(SHOTS)} shots, {NF} frames")
for sh in SHOTS:
    print(f"  {sh['n']} {sh['t0']:6.2f}-{sh['t1']:6.2f} ({sh['dur']:.2f}s)  '{sh['at']}'")


def word_time(sh, phrase):
    return WT[find(phrase, sh["wi"])][1]


# ---------------------------------------------------------------- per-shot render
def paste(canvas, im, cx, cy, scale=1.0, alpha=1.0):
    if scale != 1.0:
        im = im.resize((max(1, int(im.size[0] * scale)), max(1, int(im.size[1] * scale))), Image.BICUBIC)
    if alpha < 1.0:
        a = np.array(im); a[..., 3] = (a[..., 3] * alpha).astype(np.uint8); im = Image.fromarray(a, "RGBA")
    canvas.alpha_composite(im, (int(cx - im.size[0] / 2), int(cy - im.size[1] / 2)))


def pop(age):
    """scale + alpha for an element `age` seconds after it appears (4-frame pop)."""
    f = age * FPS
    if f < 0:
        return None
    if f >= 4:
        return 1.0, 1.0
    return [0.72, 0.9, 1.06, 1.02][int(f)], min(1.0, 0.35 + f * 0.3)


AVATAR = None
CUT_A = None
COUNTRIES = ["Mauritania", "Pakistan", "Indonesia", "Mongolia", "Ecuador", "Oman", "China", "Vietnam"]


def render_shot(sh):
    global AVATAR
    n = int(round(sh["dur"] * FPS))
    lay = sh["lay"]
    media = media2 = None
    shadow = lay in ("full", "panel", "panels2")
    if lay == "full":
        media, _ = decode(sh["src"], sh["t"], sh["dur"], W, H, sh.get("fx", 0.5), sh.get("fy", 0.5), rot=sh.get("rot"), speed=sh.get("speed", 1.0))
    elif lay == "tv":
        sw, shh = s(560), s(420)
        media, _ = decode(sh["src"], sh["t"], sh["dur"], sw, shh)
        tvimg, (sx, sy) = tv_frame(sw, shh)
    elif lay == "card":
        cw, chh = s(540), s(560)
        media, _ = decode(sh["src"], sh["t"], sh["dur"], cw, chh, sh.get("fx", 0.5), sh.get("fy", 0.5), rot=sh.get("rot"))
    elif lay == "panel":
        media, _ = decode(sh["src"], sh["t"], sh["dur"], W, s(sh["ph"]), sh.get("fx", 0.5), sh.get("fy", 0.5))
    elif lay == "panels2":
        media, _ = decode(sh["src"], sh["t"], sh["dur"], W, s(620), 0.5, 0.45)
        media2, _ = decode(sh["src2"], sh["t2"], sh["dur"], W, s(650), 0.5, 0.5)
    # text items -> images + appear times
    items = []
    cursor = sh["wi"]
    for it in sh["text"]:
        at, txt, st, sz, x, y, col, grp = it[:8]
        flag = it[8] if len(it) > 8 else None
        cursor = find(at, cursor)
        items.append(dict(t=WT[cursor][1] - sh["t0"], img=text_img(txt, st, sz, col, shadow), x=s(x), y=s(y), g=grp, flag=flag))
    gstart = {}
    for it in items:
        gstart[it["g"]] = min(gstart.get(it["g"], 99), it["t"])
    stickers = []
    for at, x, y, size in sh.get("stars", []):
        stickers.append(dict(t=word_time(sh, at) - sh["t0"], img=star(size), x=s(x), y=s(y)))
    for x, y, size in sh.get("sparkles", []):
        stickers.append(dict(t=0.12 + 0.08 * len(stickers), img=star(size, sparkle=True), x=s(x), y=s(y)))
    for at, txt, x, y in sh.get("bubbles", []):
        stickers.append(dict(t=word_time(sh, at) - sh["t0"], img=bubble(txt), x=s(x), y=s(y)))
    if "card" in sh:
        stickers.append(dict(t=word_time(sh, sh["card"]["at"]) - sh["t0"], img=profile_card(AVATAR), x=s(sh["card"]["x"]), y=s(sh["card"]["y"])))
    bw_t = word_time(sh, sh["bw_until"]) - sh["t0"] if "bw_until" in sh else None
    second_t = word_time(sh, sh["second_at"]) - sh["t0"] if "second_at" in sh else None
    if sh.get("endcard"):
        card0, card1 = profile_card(AVATAR, False, True), profile_card(AVATAR, True, True)
        tap = word_time(sh, "anyway.") - sh["t0"]
    out = []
    prev = None
    for f in range(n):
        tt = f / FPS
        if lay == "full":
            fr = media[f].astype(np.float32)
            if sh.get("echo"):
                fr = fr if prev is None else 0.5 * fr + 0.5 * prev
                prev = fr
            if bw_t is not None and tt < bw_t:
                g = fr @ np.array([0.299, 0.587, 0.114], np.float32)
                fr = np.repeat(g[..., None], 3, 2)
            base = Image.fromarray(np.clip(fr, 0, 255).astype(np.uint8)).convert("RGBA")
        else:
            base = Image.new("RGBA", (W, H), (PAGE if lay in ("tv", "card", "icon") else BLACK) + (255,))
            if lay == "tv":
                scr = Image.fromarray(media[f]) if tt >= sh.get("tv_on", 0) else Image.new("RGB", (sw, shh), (8, 8, 10))
                tvc = Image.new("RGBA", tvimg.size, (0, 0, 0, 0))
                tvc.paste(scr, (sx, sy))
                tvc.alpha_composite(tvimg)
                paste(base, tvc, W / 2, s(880))
            elif lay == "card":
                c = rounded(Image.fromarray(media[f]), s(46))
                sc_ = pop(tt)
                paste(base, c, W / 2, s(860), 1.0 if sc_ is None else min(1.0, 0.94 + 0.06 * sc_[1]))
            elif lay == "icon":
                paste(base, folder_icon(s(300)), W / 2, s(905))
                lab = text_img("everything I own", "I", 34, (120, 120, 120), False)
                paste(base, lab, W / 2, s(1050))
            elif lay == "panel":
                base.paste(Image.fromarray(media[f]), (0, s(sh["py"])))
            elif lay == "panels2":
                shrink = 1.0
                if tt > sh["dur"] - 0.37:
                    shrink = 1.0 - 0.16 * min(1.0, (tt - (sh["dur"] - 0.37)) / 0.25)
                stack = Image.new("RGBA", (W, s(1270)), BLACK + (255,))
                stack.paste(Image.fromarray(media[f]), (0, 0))
                if tt >= second_t:
                    stack.paste(Image.fromarray(media2[f]), (0, s(620)))
                paste(base, stack, W / 2, s(290) + s(1270) / 2, shrink)
        # text behind subject (shot A): words with flag "behind" go under a cut-out of Tal
        cur_g = max([g for g, t0 in gstart.items() if t0 <= tt], default=None)
        behind = [it for it in items if it["flag"] == "behind" and it["g"] == cur_g and tt >= it["t"]]
        for it in items:
            if it["g"] != cur_g or it in behind:
                continue
            p = pop(tt - it["t"])
            if p:
                paste(base, it["img"], it["x"], it["y"], p[0], p[1])
        if behind and CUT_A is not None:
            for it in behind:
                p = pop(tt - it["t"])
                paste(base, it["img"], it["x"], it["y"], p[0], p[1])
            k = min(f, len(CUT_A) - 1)
            fg = Image.fromarray(media[f]).convert("RGBA")
            fg.putalpha(Image.fromarray(CUT_A[k]))
            base.alpha_composite(fg)
        for st in stickers:
            p = pop(tt - st["t"])
            if p:
                paste(base, st["img"], st["x"], st["y"], p[0], p[1])
        if sh.get("flip"):
            c = COUNTRIES[min(len(COUNTRIES) - 1, int(tt / 0.36))]
            paste(base, text_img(c, "M", 44, WHITE, True), s(70) + text_img(c, "M", 44, WHITE, True).size[0] / 2, s(175))
        if sh.get("endcard"):
            cimg = card1 if tt >= tap else card0
            bump = 1.0 + (0.03 if 0 <= tt - tap < 0.1 else 0)
            p = pop(tt - 0.05)
            if p:
                paste(base, cimg, W / 2, s(600), p[0] * bump, p[1])
        out.append(np.array(base.convert("RGB")))
    return out


# ---------------------------------------------------------------- avatar + cut-out for shot A
def prep():
    global AVATAR, CUT_A
    fr, _ = decode("a. Mauritania/iCloud Photos/IMG_3540.MP4", 56.4, 0.04, 1080, 1920)
    im = Image.fromarray(fr[0])
    AVATAR = im.crop((600, 470, 800, 670))
    AVATAR.save(f"{WK}/avatar.png")
    cut = f"{WK}/cutA_{W}.npy"
    if os.path.exists(cut):
        CUT_A = np.load(cut)
    elif os.path.exists(f"{WK}/cutA_540.npy"):   # full render: scale the 540 cut-out up (same frames)
        small = np.load(f"{WK}/cutA_540.npy")
        CUT_A = np.stack([np.array(Image.fromarray(m).resize((W, H), Image.BILINEAR)) for m in small])
    else:
        print("!! no cut-out for shot A yet: run cutout.py; 'Tal' will sit in front of him")


def make_cut():
    """Cut Tal out of shot A (HyperFrames remove-background via video-edit-skill) -> alpha frames npy."""
    sh = SHOTS[0]
    media, _ = decode(sh["src"], sh["t"], sh["dur"], W, H, sh.get("fx", 0.5), sh.get("fy", 0.5))
    d = f"{WK}/cutA"; os.makedirs(f"{d}/assets", exist_ok=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                    "-c:v", "libx264", "-crf", "14", "-pix_fmt", "yuv420p", f"{d}/assets/aroll.mp4"], input=media.tobytes(), check=True)
    hf = "C:/Users/taldo/Downloads/videos to edit/skills/toolbox/video-edit-skill"
    py = f"{hf}/.venv/Scripts/python.exe"
    subprocess.run([py, f"{hf}/scripts/hf.py", "remove-background", "assets/aroll.mp4", "-o", "assets/subject.webm", "--quality", "best"], cwd=d, check=True)
    r = subprocess.run(["ffmpeg", "-v", "error", "-c:v", "libvpx-vp9", "-i", f"{d}/assets/subject.webm", "-vf", "alphaextract,format=gray",
                        "-f", "rawvideo", "-"], capture_output=True, check=True).stdout
    a = np.frombuffer(r, np.uint8).reshape(-1, H, W)
    np.save(f"{WK}/cutA_{W}.npy", a)
    print("cut-out frames", len(a), "of", len(media))


if __name__ == "__main__" and "--cut" in sys.argv:
    make_cut(); sys.exit(0)

if __name__ == "__main__":
    prep()
    frames_total = 0
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                            "-c:v", "libx264", "-preset", "medium", "-crf", "20" if FULL else "23", "-pix_fmt", "yuv420p",
                            "-color_range", "tv", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
                            f"{WK}/video_{W}.mp4"], stdin=subprocess.PIPE)
    for sh in SHOTS:
        fr = render_shot(sh)
        for a in fr:
            enc.stdin.write(a.tobytes())
        frames_total += len(fr)
        print(f"  rendered {sh['n']} ({len(fr)} frames)", flush=True)
    enc.stdin.close(); enc.wait()
    assert frames_total == NF, (frames_total, NF)
    # ---------------- audio: voice + SFX + live sand under shot Q
    L = int(TOTAL * SR) + SR
    mix = np.zeros(L, np.float32)
    mix[:len(VOX)] += VOX[:L]

    def load(p, ss=None, d=None):
        cmd = ["ffmpeg", "-v", "error"] + (["-ss", f"{ss:.3f}"] if ss is not None else []) + ["-i", p] + (["-t", f"{d:.3f}"] if d else []) + \
              ["-vn", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"]
        return np.frombuffer(subprocess.run(cmd, capture_output=True).stdout, np.float32).copy()

    for sh in SHOTS:
        for at, fn, db in sh.get("sfx", []):
            x = load(SFXD + fn) * (10 ** (db / 20))
            i0 = int(word_time(sh, at) * SR)
            mix[i0:i0 + len(x)] += x[:max(0, L - i0)]
        for card in ([sh["card"]] if "card" in sh else []):
            x = load(SFXD + "pop.mp3") * (10 ** (-14 / 20))
            i0 = int(word_time(sh, card["at"]) * SR)
            mix[i0:i0 + len(x)] += x[:max(0, L - i0)]
        for at, *_ in sh.get("stars", []):
            x = load(SFXD + "pop.mp3") * (10 ** (-18 / 20))
            i0 = int(word_time(sh, at) * SR)
            mix[i0:i0 + len(x)] += x[:max(0, L - i0)]
        if "live_audio" in sh:
            x = load(C12 + sh["src"], sh["t"], sh["dur"]) * (10 ** (sh["live_audio"] / 20))
            ramp = int(0.08 * SR)
            if len(x) > 2 * ramp:
                x[:ramp] *= np.linspace(0, 1, ramp); x[-ramp:] *= np.linspace(1, 0, ramp)
            i0 = int(sh["t0"] * SR)
            mix[i0:i0 + len(x)] += x[:max(0, L - i0)]
    mix = mix[:int(TOTAL * SR)]
    wav = f"{WK}/mix.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-af", "loudnorm=I=-14:TP=-1.5:LRA=11",
                    "-ar", str(SR), "-ac", "2", wav], input=mix.tobytes(), check=True)
    out = os.path.join(PROJ, "preview", "preview.mp4") if not FULL else f"{WK}/final_1080.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{WK}/video_{W}.mp4", "-i", wav, "-c:v", "copy", "-c:a", "aac", "-b:a", "160k",
                    "-t", f"{NF / FPS:.4f}", "-movflags", "+faststart", out], check=True)
    json.dump([dict(n=sh["n"], t0=sh["t0"], t1=sh["t1"], line=" ".join(w for w, *_ in WT[sh["wi"]:(SHOTS[k + 1]["wi"] if k + 1 < len(SHOTS) else len(WT))]),
                    src=sh.get("src", "graphic"), at=sh.get("t"), why=sh["why"]) for k, sh in enumerate(SHOTS)],
              open(os.path.join(PROJ, "shots.json"), "w", encoding="utf8"), indent=1, ensure_ascii=False)
    print("wrote", out)
