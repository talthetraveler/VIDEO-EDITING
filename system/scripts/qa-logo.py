# IS THE SOCIAL ACCORDS MARK IN THE TOP RIGHT?  (2026-12-09, for qa-gate.mjs; LESSONS 157/158: a missing logo shipped)
#   python scripts/qa-logo.py <render.mp4> [--times 5,20,40] [--logo assets/brand/social-accords-logo.png]
# stamp-logo.py puts the mark at x = W - w - 44k, y = Y*k (k = W/1080), w = --width*k. Two placements are in use:
#   Studio / _povfinal / _povbuild: --width 170 --y 190      default: --width 260 --y 96
# For each placement, in a +-24 px window around where stamp-logo puts it, it asks which explains the pixels better:
# "the mark composited over the local background" or "the background alone" (see best()). Measured on the per-pixel
# MEDIAN of 8 frames over the film (the mark never moves; the picture averages away).
# Built by control test 2026-12-09: a first version (Pearson correlation + colour difference on the mark's own pixels)
# scored a flat wall with NO mark at corr 0.76 / diff 48 against the stamped 540p review's 0.85 / 35 - useless.
# Prints one JSON line. Exit 0 = found, 1 = not found, 2 = could not measure.
import sys, os, json, subprocess
import numpy as np
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SCORE_MIN = 0.6   # cosine of the matched filter in best(). Control test 2026-12-09: 6 stamped reviews 0.81-0.99,
                  # the same 6 cuts unstamped + 3 unstamped renders -0.01 to 0.30
arg = lambda k, d=None: sys.argv[sys.argv.index(k) + 1] if k in sys.argv else d
src = sys.argv[1]
logo_p = arg("--logo") or os.path.join(ROOT, "assets", "brand", "social-accords-logo.png")
if not os.path.exists(logo_p):
    print(json.dumps({"error": f"no logo file {logo_p}"}))
    sys.exit(2)

pr = json.loads(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height:format=duration",
                                "-of", "json", src], capture_output=True, text=True).stdout or "{}")
try:
    W, H = int(pr["streams"][0]["width"]), int(pr["streams"][0]["height"])
    dur = float(pr["format"]["duration"])
except Exception:
    print(json.dumps({"error": "could not probe"}))
    sys.exit(2)
k = W / 1080
times = ([float(t) for t in arg("--times").split(",")] if arg("--times")
         else [round(dur * f, 2) for f in (0.08, 0.2, 0.32, 0.44, 0.56, 0.68, 0.8, 0.9)])
# the appended 1 s outro carries no mark (stamp-logo overlays BEFORE the outro is joined) - never sample it
times = [min(t, max(0.0, dur - 1.6)) for t in times]

logo = Image.open(logo_p).convert("RGBA")
PLACES = [(170, 190), (260, 96)]
tmpls = []
for (wid, yy) in PLACES:
    w = round(wid * k)
    im = logo.resize((w, round(logo.height * w / logo.width)), Image.LANCZOS)
    a = np.asarray(im).astype(np.float32)
    x0, y0 = W - w - round(44 * k), round(yy * k)
    tmpls.append({"place": f"w{wid}y{yy}", "rgb": a[..., :3], "alpha": a[..., 3] / 255.0, "x": x0, "y": y0})


def frame(t):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.3f}", "-i", src, "-frames:v", "1", "-f", "rawvideo",
                          "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
    if len(raw) < W * H * 3:
        return None
    return np.frombuffer(raw[:W * H * 3], np.uint8).reshape(H, W, 3).astype(np.float32)


def best(fr, T, R=24):
    """A matched filter with a local background. bg = median of the box's fully transparent pixels. The mark predicts
    how each pixel should DEPART from bg: alpha*(mark - bg) (zero in the gaps between letters). Score = cosine between
    that prediction and the frame's actual departure (box - bg), over the whole box. A stamped mark scores high; a flat
    wall departs from bg by noise only (cosine ~0); texture with no mark departs at random (low). Exact colours do not
    have to match (4:2:0 chroma and the bt601/709 matrix shift a 1 px gold letter), only the pattern."""
    h, w = T["alpha"].shape
    a = T["alpha"][..., None]
    gap = T["alpha"] < 0.08
    def at(dx, dy):
        x, y = T["x"] + dx, T["y"] + dy
        if x < 0 or y < 0 or x + w > W or y + h > H:
            return -1.0
        box = fr[y:y + h, x:x + w]
        bg = np.median(box[gap], axis=0)
        pred = (a * (T["rgb"] - bg)).ravel()
        dev = (box - bg).ravel()
        return float(dev @ pred / (np.linalg.norm(dev) * np.linalg.norm(pred) + 1e-6))
    # coarse grid every 3 px, then every pixel around the best: the peak is ~3 px wide at 540p and wider at 1080p
    top = max(((at(dx, dy), (dx, dy)) for dy in range(-R, R + 1, 3) for dx in range(-R, R + 1, 3)), key=lambda t: t[0])
    cx, cy = top[1]
    top = max([top] + [(at(cx + ex, cy + ey), (cx + ex, cy + ey)) for ey in range(-2, 3) for ex in range(-2, 3)], key=lambda t: t[0])
    return top


frames = [f for f in (frame(t) for t in times) if f is not None]
if not frames:
    print(json.dumps({"error": "no frames decoded"}))
    sys.exit(2)
med = np.median(np.stack(frames), axis=0)
sc = {T["place"]: best(med, T) for T in tmpls}
by = {p: {"score": round(c, 3), "offset": off, "match": bool(c >= SCORE_MIN)} for p, (c, off) in sc.items()}
found = any(v["match"] for v in by.values())
print(json.dumps({"found": found, "frames": len(frames), "times": times, "score_min": SCORE_MIN, "by_place": by}))
sys.exit(0 if found else 1)
