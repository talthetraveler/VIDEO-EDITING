# STACK-CAPTIONS - word-by-word stacking captions for a to-camera clip.
#
# The look measured off DffAyPyBO4r (formats/talking-to-camera-effects.md,
# "Measured: the stacked kinetic intro"): each word pops in on its own onset and
# STAYS, building one block per sentence in two sizes (small connecting words,
# big idea words). A block sits above the head or on the chest, never on the
# face. One emoji sticker can pop in beside the head.
#
#   python system/scripts/stack-captions.py <spec.json> <out_dir>
#
# Writes <out_dir>/f%04d.png (transparent, 1080x1920, one per frame). Lay them on
# the clip with ffmpeg:  -i clip.mp4 -framerate 30 -i out/f%04d.png -filter_complex overlay
#
# spec.json:
# { "frames": 95, "fps": 30,
#   "blocks": [ { "out": 1.30, "fade": 0.25,           # block fades out from `out` (omit = holds to the end)
#       "lines": [ { "y": 170, "size": 58, "words": [ {"t": "It", "at": 0.14}, {"t": "is", "at": 0.22} ] }, ... ] } ],
#   "stickers": [ { "emoji": "🌍", "x": 930, "y": 620, "size": 150, "at": 0.36, "out": 1.30 } ] }
# `y` is the line's vertical centre in px; a line is centred on x=540 unless "cx" is given.
# A word may carry its own "size" (a small word riding on a big line).
import json, math, os, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H = 1080, 1920
FONT = "C:/Users/taldo/Downloads/videos to edit/system/assets-fonts/Montserrat.ttf"
EMOJI = "C:/Windows/Fonts/seguiemj.ttf"
POP = 5            # frames a word takes to pop in


def font(sz):
    f = ImageFont.truetype(FONT, sz)
    try:
        f.set_variation_by_axes([800])     # ExtraBold
    except Exception:
        pass
    return f


def sprite(text, sz):
    """White word with a dark outline and a soft drop shadow, on its own canvas."""
    f = font(sz)
    stroke = max(3, round(sz * 0.07))
    l, t, r, b = f.getbbox(text, stroke_width=stroke)
    pad = round(sz * 0.35)
    w, h = r - l + 2 * pad, b - t + 2 * pad
    sh = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    ImageDraw.Draw(sh).text((pad - l, pad - t + round(sz * 0.06)), text, font=f, fill=(0, 0, 0, 170),
                            stroke_width=stroke, stroke_fill=(0, 0, 0, 170))
    sh = sh.filter(ImageFilter.GaussianBlur(sz * 0.09))
    ImageDraw.Draw(sh).text((pad - l, pad - t), text, font=f, fill=(255, 255, 255, 255),
                            stroke_width=stroke, stroke_fill=(18, 18, 18, 255))
    return sh, f.getlength(text), pad


def emoji_sprite(ch, sz):
    f = ImageFont.truetype(EMOJI, sz)
    im = Image.new("RGBA", (sz * 2, sz * 2), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((sz // 2, sz // 2), ch, font=f, embedded_color=True)
    return im.crop(im.getbbox())


def ease_pop(k):
    """k = frames since the word appeared -> (scale, alpha)."""
    if k < 0:
        return 0, 0
    if k >= POP:
        return 1.0, 1.0
    p = k / POP
    return 0.7 + 0.3 * p + 0.12 * math.sin(math.pi * p), min(1.0, (k + 1) / 2)   # grows past its size, settles


def paste(canvas, im, cx, cy, scale, alpha, rot=0):
    if alpha <= 0 or scale <= 0:
        return
    if abs(scale - 1) > 1e-3:
        im = im.resize((max(1, round(im.width * scale)), max(1, round(im.height * scale))), Image.LANCZOS)
    if rot:
        im = im.rotate(rot, resample=Image.BICUBIC, expand=True)
    if alpha < 1:
        a = im.getchannel("A").point(lambda v: round(v * alpha))
        im = im.copy(); im.putalpha(a)
    canvas.alpha_composite(im, (round(cx - im.width / 2), round(cy - im.height / 2)))


def main():
    spec = json.load(open(sys.argv[1], encoding="utf-8"))
    out = sys.argv[2]; os.makedirs(out, exist_ok=True)
    fps, n = spec.get("fps", 30), spec["frames"]
    items = []     # (sprite, cx, cy, at_frame, out_frame, fade_frames)
    for b in spec["blocks"]:
        outf = round(b["out"] * fps) if "out" in b else None
        fade = max(1, round(b.get("fade", 0.25) * fps))
        for ln in b["lines"]:
            gap = ln["size"] * 0.26
            sp = [(sprite(w["t"], w.get("size", ln["size"])), w) for w in ln["words"]]
            total = sum(s[1] for s, _ in sp) + gap * (len(sp) - 1)
            x = ln.get("cx", W / 2) - total / 2
            if x < 40 or x + total > W - 40:
                print(f"  !! line '{' '.join(w['t'] for w in ln['words'])}' is {round(total)}px wide - does not fit", file=sys.stderr)
            for (im, adv, pad), w in sp:
                items.append((im, x + adv / 2, ln["y"], round(w["at"] * fps), outf, fade))
                x += adv + gap
    stickers = [(emoji_sprite(s["emoji"], s.get("size", 150)), s) for s in spec.get("stickers", [])]
    for i in range(n):
        c = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        for im, cx, cy, at, outf, fade in items:
            sc, al = ease_pop(i - at)
            if outf is not None and i >= outf:
                al *= max(0.0, 1 - (i - outf + 1) / fade)
            paste(c, im, cx, cy, sc, al)
        for im, s in stickers:
            at = round(s["at"] * fps); sc, al = ease_pop(i - at)
            if "out" in s and i >= round(s["out"] * fps):
                al *= max(0.0, 1 - (i - round(s["out"] * fps) + 1) / max(1, round(0.25 * fps)))
            paste(c, im, s["x"], s["y"], sc, al, rot=6 * math.sin((i - at) / fps * 2 * math.pi * 0.8))
        c.save(os.path.join(out, f"f{i:04d}.png"))
    print(json.dumps({"frames": n, "dir": out}))


if __name__ == "__main__":
    main()
