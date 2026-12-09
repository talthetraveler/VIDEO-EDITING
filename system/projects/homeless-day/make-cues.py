# Captions for homeless-day V6+, laid on at the stitch (the beats are rendered nocap).
#
#   python projects/homeless-day/make-cues.py <beats_dir>
#
# One PHRASE per caption, in the look of Tal's own edit (render-caption.py style "tal").
# Wording and timing come from the timed phrase segments in the translate cache; each
# cue start is snapped to the nearest WhisperX word onset. Nothing here is typed by hand:
# the cue list is derived from edit.json + the caches, and written to cues-v6.json.
#
# Writes: _review/cues/cap_*.png, cues-v6.json, _review/overlay.ffscript
# Film layout: beats 01-02, then selfie-beat.mp4 (its captions are its own), then beats 03...
import json, os, subprocess, sys

ROOT = "C:/Users/taldo/Downloads/videos to edit/system"
P = ROOT + "/projects/homeless-day"
CACHE = ROOT + "/projects/_frameio/cache"
SELFIE_AFTER = 2          # the selfie clip follows beat 2
SIZE, MAXW, CAP_Y = 52, 1000, 0.68
beats_dir = sys.argv[1]


def dur(f):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                 "-of", "csv=p=0", f], capture_output=True, text=True).stdout.strip())


cfg = json.load(open(P + "/edit.json", encoding="utf-8"))
selfie = dur(P + "/selfie-beat.mp4")
from PIL import ImageFont
FONT = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", SIZE)

cues, off, last_start = [], 0.0, 0.0
for n, b in enumerate(cfg["beats"], 1):
    d = dur(f"{beats_dir}/{n:02d}.mp4")
    last_start = off
    push = b[6] or {}
    aid = (push.get("audio") or {}).get("id") or b[0]
    A = (push.get("audio") or {}).get("at", b[1])
    if not push.get("mute") and not push.get("nocue"):
        tp = f"{CACHE}/translate/{aid}.json"
        if not os.path.exists(tp):
            print(f"  !! beat {n}: no phrase file for {aid[:8]} - no captions", file=sys.stderr)
        else:
            segs = json.load(open(tp, encoding="utf-8"))["segments"]
            own = json.load(open(f"{CACHE}/transcripts/{aid}.json", encoding="utf-8"))
            onsets = [w["start"] for w in own.get("words", [])] if own.get("aligned") else []
            mine = []
            for s in sorted(segs, key=lambda s: s["start"]):
                mid = (s["start"] + s["end"]) / 2
                if not (A - 0.05 <= mid <= A + d + 0.05):
                    continue
                st = s["start"]
                near = [o for o in onsets if abs(o - st) <= 0.35]
                if near:
                    st = min(near, key=lambda o: abs(o - st))
                mine.append([max(0.0, st - A), min(d, s["end"] - A), s["text"].strip()])
            # split a phrase that cannot fit on one line
            fit = []
            for a, z, t in mine:
                if FONT.getlength(t) <= MAXW:
                    fit.append([a, z, t]); continue
                w = t.split()
                # the most even split with at least two words each side; a comma is worth a few characters
                ks = [k for k in range(2, len(w) - 1)] or [max(1, len(w) // 2)]
                best = min(ks, key=lambda k: abs(len(" ".join(w[:k])) - len(t) / 2) - (5 if w[k - 1].endswith(",") else 0))
                t1, t2 = " ".join(w[:best]), " ".join(w[best:])
                cut = a + (z - a) * len(t1) / len(t)
                fit += [[a, cut, t1], [cut, z, t2]]
            for k, (a, z, t) in enumerate(fit):
                nxt = fit[k + 1][0] if k + 1 < len(fit) else d
                z = min(nxt, max(z + 0.25, a + 0.8))          # readable, never past the next line or the cut
                if z - a >= 0.25:
                    cues.append({"beat": n, "at": round(off + a, 3), "to": round(off + z, 3), "text": t})
    off += d
    if n == SELFIE_AFTER:
        off += selfie

os.makedirs(P + "/_review/cues", exist_ok=True)
meta = json.loads(subprocess.run(["python", ROOT + "/scripts/render-caption.py", P + "/_review/cues", str(MAXW), str(SIZE)],
                                 input=json.dumps([{"text": c["text"], "style": "tal", "keepcase": True} for c in cues]).encode("utf-8"),
                                 capture_output=True).stdout.decode("utf-8").strip())
for c, m in zip(cues, meta):
    c["file"], c["w"], c["h"] = m["file"], m["w"], m["h"]
# END TEXT over the last shot: white bold lines, each on its own black rounded box, near the top -
# the look of the end card in Tal's own edit ("Follow our journey as we spread ...").
if cfg.get("endText"):
    from PIL import Image, ImageDraw
    ef = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", 46)
    px, py, gap = 20, 11, 0
    boxes = [(ef.getlength(t), t) for t in cfg["endText"]]
    lh = 46 + 2 * py + 6
    im = Image.new("RGBA", (1080, lh * len(boxes) + 8), (0, 0, 0, 0)); dr = ImageDraw.Draw(im)
    for k, (w, t) in enumerate(boxes):
        x0 = (1080 - w) / 2 - px; y0 = k * lh
        dr.rounded_rectangle([x0, y0, x0 + w + 2 * px, y0 + lh + 4], radius=14, fill=(0, 0, 0, 255))
    for k, (w, t) in enumerate(boxes):
        dr.text(((1080 - w) / 2, k * lh + py + 2), t, font=ef, fill=(255, 255, 255, 255))
    ep = P + "/_review/cues/endtext.png"; im.save(ep)
    cues.append({"beat": len(cfg["beats"]), "at": round(last_start + 0.25, 3), "to": round(off, 3), "text": " / ".join(cfg["endText"]),
                 "file": ep, "w": im.width, "h": im.height, "y": 190})
json.dump({"total": round(off, 3), "cues": cues}, open(P + "/cues-v6.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)

# ffmpeg: input 0 = the stitched film, inputs 1..N = the caption PNGs
lines, prev = [], "[0:v]"
for k, c in enumerate(cues, 1):
    y = c.get("y", round(1920 * CAP_Y - c["h"] / 2))
    out = f"[v{k}]"
    lines.append(f"{prev}[{k}:v]overlay=(W-w)/2:{y}:enable='between(t,{c['at']},{c['to']})'{out}")
    prev = out
open(P + "/_review/overlay.ffscript", "w", encoding="utf-8").write(";\n".join(lines))
open(P + "/_review/overlay.last", "w").write(prev)
print(f"{len(cues)} cues, film {off:.2f}s")
for c in cues:
    print(f"  {c['beat']:02d} {c['at']:7.2f}-{c['to']:7.2f}  {c['text']}")
