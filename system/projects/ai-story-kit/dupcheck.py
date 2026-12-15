# dupcheck.py <render.mp4> <cut.mp4> [t0 dur ...]: repeated-frame rate of a podcast/story RENDER against its own cut.mp4 (2026-12-15).
# Montana on Dalia V1 at 0:01: "Her mouth is off timing". The cut was in sync with the source; the HyperFrames DRAFT render repeated
# frames (43-51% vs 20-23% in cut.mp4), so the mouth moved in jerks. A render that repeats > cut + 8 points in any window FAILS (exit 1).
# Measures the face area only (y 26-57%, x 18-82%) so captions and the headline do not count. Windows default: 0.5-3.0, 10-16, 40-48 s.
import sys, subprocess, numpy as np
r, c = sys.argv[1], sys.argv[2]
w = [float(x) for x in sys.argv[3:]] or [0.5, 2.5, 10, 6, 40, 8]
def rep(p, t0, d):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(t0), "-t", str(d), "-i", p, "-vf", "scale=108:192,format=gray", "-f", "rawvideo", "-"], capture_output=True).stdout
    v = np.frombuffer(raw, np.uint8).reshape(-1, 192, 108).astype(float)[:, 50:110, 20:88]
    return float((np.abs(np.diff(v, axis=0)).mean(axis=(1, 2)) < 0.35).mean())
bad = 0
for t0, d in zip(w[0::2], w[1::2]):
    a, b = rep(c, t0, d), rep(r, t0, d)
    ok = b <= a + 0.08
    bad += not ok
    print(f"{t0:6.1f}+{d:<4} cut {a:.2f}  render {b:.2f}  {'ok' if ok else 'REPEATED FRAMES'}")
sys.exit(1 if bad else 0)
