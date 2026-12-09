#!/usr/bin/env python
"""THE SNAP: a white flash, a shutter sound and the printed photo popping up on screen.

Tal, 2026-11-15, the INST shoot (instant-camera portraits of strangers): "when I snap the picture ... a picture
camera SFX or VFX, and then the picture can pop up on the screen for a second too" - "for like 2 seconds".

    PYTHONUTF8=1 python scripts/polaroid-fx.py <slug> <in.mp4> <out.mp4> [--crf 20]

Runs AFTER phrase-captions.py, on its _preview.mp4 (review) or _CAP.mp4 (final). Reads projects/<slug>/edit.json
and the latest beats_* folder to place every effect on the film's own timeline:

  push.pop = "photos/N.jpg"  -> at the beat's first frame: 2-frame white flash + shutter sound; the photo, as an
                                instant print (white frame, thick bottom edge, slight tilt, drop shadow), pops in
                                (0.6 -> 1.04 -> 1.0 in 0.25 s), holds, fades out; picture behind it dimmed and the
                                original sound ducked to 60% for the beat (35% left the Adisalen snap at -51 dB) (up to 2.0 s).
  push.speed < 1 (slow-mo)   -> the original sound is ducked to 22% (12% left a quiet clip at -49 dB): build-edit plays REAL-TIME audio under a
                                slowed picture, so the next words would otherwise be heard twice (LESSONS 223).
  push.popX / popY = 0..1    -> centre of the 3:4 crop of the photo (default 0.5 / 0.55)
  push.popZoom               -> crop tighter than the full height (default 1.3, so faces read on a phone)

The shutter is synthesised here (two clicks and a shutter-curtain burst) - no third-party sound, nothing to license.
"""
import json, os, shutil, subprocess, sys, glob, math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

ROOT = "C:/Users/taldo/Downloads/videos to edit/system"
slug, src, dst = sys.argv[1], sys.argv[2], sys.argv[3]
crf = sys.argv[sys.argv.index("--crf") + 1] if "--crf" in sys.argv else "20"
P = f"{ROOT}/projects/{slug}"
cfg = json.load(open(f"{P}/edit.json", encoding="utf-8"))
_bds = sorted(glob.glob(P + "/beats_*"), key=os.path.getmtime)
bd = _bds[-1].replace("\\", "/") if _bds else None
# No beats_* folder (cleaned up after the render - INST V7, 2026-11-20): take the lengths from BUILD-LOG.json's
# snapped in/out points, scaled so they add up to the film itself. Error stays well under a frame per snap.
_logd = None
if bd is None:
    _log = json.load(open(f"{P}/BUILD-LOG.json", encoding="utf-8"))
    _key = lambda bs: [(b[0], round(float(b[1]), 3), round(float(b[2]), 3)) for b in bs]   # node writes 5, python 5.0
    if _key(_log["beats"]) != _key(cfg["beats"]):
        sys.exit("no beats_* folder and BUILD-LOG.json is from a different edit - rebuild first")
    _raw = [(b[2] - b[1]) / (((b[6] if len(b) > 6 else None) or {}).get("speed") or 1) for b in _log["beats"]]
    _film = float(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=duration",
                                  "-of", "csv=p=0", src], capture_output=True, text=True).stdout.strip().split(",")[0])
    _logd = [d * _film / sum(_raw) for d in _raw]
    print(f"  no beats_* folder - beat lengths from BUILD-LOG.json, scaled {sum(_raw):.3f} -> {_film:.3f}s")


def probe(f, entries):
    return subprocess.run(["ffprobe", "-v", "error", "-show_entries", entries, "-of", "csv=p=0", f],
                          capture_output=True, text=True).stdout.strip()


W, H = [int(v) for v in probe(src, "stream=width,height").splitlines()[0].split(",")[:2]]
FPS = 30
pops, ducks, off = [], [], 0.0
for n, b in enumerate(cfg["beats"], 1):
    d = _logd[n - 1] if _logd else float(probe(f"{bd}/{n:02d}.mp4", "format=duration"))
    push = (b[6] if len(b) > 6 else None) or {}
    if push.get("pop"):
        pops.append({"t": off, "d": min(d, 2.0), "photo": push["pop"], "x": push.get("popX", 0.5), "y": push.get("popY", 0.55),
                     "z": push.get("popZoom", 1.3), "k": len(pops)})
        ducks.append((off, off + min(d, 2.0), 0.6))
    elif (push.get("speed") or 1) < 1:
        ducks.append((off, off + d, 0.22))
    off += d
print(f"{len(pops)} snap(s), {len(ducks) - len(pops)} slow-mo duck(s), film {off:.2f}s, {W}x{H}")

work = f"{P}/_review/fx"
shutil.rmtree(work, ignore_errors=True)
os.makedirs(work)


def print_card(photo, xc, angle, yc=0.55, zoom=1.3):
    """The instant print: 3:4 photo in a white frame with a thicker bottom edge, tilted, with a soft shadow."""
    im = Image.open(f"{P}/{photo}").convert("RGB")
    iw, ih = im.size
    cw = int((iw if iw / ih <= 0.75 else ih * 0.75) / zoom)
    ch = int(cw / 0.75)
    x0 = int(min(max(0, xc * iw - cw / 2), iw - cw))
    y0 = int(min(max(0, yc * ih - ch / 2), ih - ch))
    im = im.crop((x0, y0, x0 + cw, y0 + ch))
    card_w = int(W * 0.64)
    pw = int(card_w * 0.88)
    ph = int(pw / 0.75)
    side = (card_w - pw) // 2
    card_h = side + ph + int(side * 3.4)
    card = Image.new("RGBA", (card_w, card_h), (250, 249, 245, 255))
    card.paste(im.resize((pw, ph), Image.LANCZOS), (side, side))
    pad = int(W * 0.06)
    sh = Image.new("RGBA", (card_w + 2 * pad, card_h + 2 * pad), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rectangle((pad + 6, pad + 10, pad + card_w + 6, pad + card_h + 10), fill=(0, 0, 0, 150))
    sh = sh.filter(ImageFilter.GaussianBlur(pad / 3))
    sh.alpha_composite(card, (pad, pad))
    return sh.rotate(angle, resample=Image.BICUBIC, expand=True)


def ease(u):
    return 1 - (1 - u) ** 3


inputs, chains = [], []
for p in pops:
    card = print_card(p["photo"], p["x"], (-3.5, 3.0, -2.5, 3.5)[p["k"] % 4], p["y"], p["z"])
    cw, chh = card.size
    canvas = (int(cw * 1.06) // 2 * 2, int(chh * 1.06) // 2 * 2)
    fdir = f"{work}/pop{p['k']}"
    os.makedirs(fdir)
    nfr = max(1, int(round(p["d"] * FPS)))
    for f in range(nfr):
        t = f / FPS
        s = 0.6 + 0.44 * ease(min(1, t / 0.15)) if t < 0.15 else (1.04 - 0.04 * min(1, (t - 0.15) / 0.10))
        a = 1.0 if t < p["d"] - 0.17 else max(0.0, (p["d"] - t) / 0.17)
        fr = Image.new("RGBA", canvas, (0, 0, 0, 0))
        im = card.resize((max(2, int(cw * s)), max(2, int(chh * s))), Image.BICUBIC)
        if a < 1:
            im.putalpha(im.getchannel("A").point(lambda v: int(v * a)))
        fr.alpha_composite(im, ((canvas[0] - im.width) // 2, (canvas[1] - im.height) // 2))
        fr.save(f"{fdir}/{f:03d}.png", compress_level=1)
    inputs += ["-framerate", str(FPS), "-i", f"{fdir}/%03d.png"]
    p["canvas"] = canvas

# the shutter: click - curtain - click, 48 kHz
SR = 48000
rng = np.random.default_rng(7)


def burst(ms, tau_ms, hp=True):
    n = int(SR * ms / 1000)
    x = rng.standard_normal(n)
    if hp:
        x = np.diff(np.concatenate([[0], x]))
    return x * np.exp(-np.arange(n) / (SR * tau_ms / 1000))


shut = np.zeros(int(SR * 0.16))
for at, ms, tau, amp in ((0.000, 6, 1.2, 1.0), (0.010, 50, 14, 0.45), (0.072, 6, 1.5, 0.8)):
    seg = burst(ms, tau) * amp
    i = int(at * SR)
    shut[i:i + len(seg)] += seg[:len(shut) - i]
shut = shut / np.max(np.abs(shut)) * 0.55
track = np.zeros(int(SR * (off + 1)))
for p in pops:
    i = int(p["t"] * SR)
    track[i:i + len(shut)] += shut
pcm = (np.clip(track, -1, 1) * 32767).astype(np.int16)
sfx = f"{work}/shutter.raw"
pcm.tofile(sfx)

vf = ["[0:v]null[v0]"]
cur = "v0"
for p in pops:
    t0, t1 = p["t"], p["t"] + p["d"]
    vf.append(f"[{cur}]eq=brightness=-0.10:saturation=0.85:enable='between(t,{t0:.3f},{t1:.3f})',"
              f"drawbox=x=0:y=0:w=iw:h=ih:color=white@1:t=fill:enable='between(t,{t0:.3f},{t0 + 1.9 / FPS:.3f})'[d{p['k']}]")
    vf.append(f"[{p['k'] + 1}:v]setpts=PTS-STARTPTS+{t0:.3f}/TB[p{p['k']}]")
    vf.append(f"[d{p['k']}][p{p['k']}]overlay=x=(W-w)/2:y=(H-h)/2-H*0.03:eof_action=pass[o{p['k']}]")
    cur = f"o{p['k']}"
nin = len(pops) + 1
duck = ",".join(f"volume=volume={g}:enable='between(t,{a:.3f},{z:.3f})'" for a, z, g in ducks) or "anull"
af = (f"[0:a]{duck}[main];[{nin}:a]volume=0.9[sh];"
      f"[main][sh]amix=inputs=2:duration=first:dropout_transition=0:normalize=0,alimiter=limit=0.89:level=false[a]")
cmd = (["ffmpeg", "-y", "-v", "error", "-i", src] + inputs +
       ["-f", "s16le", "-ar", str(SR), "-ac", "1", "-i", sfx,
        "-filter_complex", ";".join(vf) + f";[{cur}]format=yuv420p[v];" + af,
        "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "veryfast", "-crf", crf,
        "-pix_fmt", "yuv420p", "-color_range", "tv", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
        "-movflags", "+faststart", dst])
r = subprocess.run(cmd, capture_output=True, text=True)
if r.returncode:
    sys.exit("ffmpeg failed:\n" + r.stderr[-3000:])
for p in pops:
    print(f"  snap {p['k'] + 1}: {p['t']:7.2f}s  {p['d']:.2f}s  {p['photo']}")
print("->", dst, f"({os.path.getsize(dst) / 1e6:.1f} MB)")
shutil.rmtree(work, ignore_errors=True)
