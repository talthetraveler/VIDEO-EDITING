# inpoints.py (in a v1 folder): for every <video> in index.html, the played file range vs the file length, and any hard change
# (source cut: mean frame diff > 25 at 72x128) inside the played range or within 2 frames of either end.
import re, subprocess, numpy as np, functools
html = open("index.html", encoding="utf-8").read()
@functools.lru_cache(None)
def load(f):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-vf", "scale=72:128,format=gray", "-f", "rawvideo", "-"], capture_output=True).stdout
    fr = np.frombuffer(raw, np.uint8).reshape(-1, 128, 72).astype(np.float32)
    return fr, np.abs(np.diff(fr, axis=0)).mean(axis=(1, 2))
bad = 0
for m in re.finditer(r'<video id="v\d+"[^>]*src="([^"]+)" data-start="([\d.]+)" data-duration="([\d.]+)" data-media-start="([\d.]+)"', html):
    f, st, du, ms = m.group(1), float(m.group(2)), float(m.group(3)), float(m.group(4))
    fr, d = load(f)
    n = len(fr); a, b = int(round(ms * 30)), int(round((ms + du) * 30))
    cuts = [round((i + 1) / 30, 3) for i in range(max(0, a - 2), min(n - 1, b + 1)) if d[i] > 25]
    over = b > n
    if cuts or over:
        bad += 1
        print(f"{st:6.2f} {f:22s} in {ms:.3f} out {ms + du:.3f} file {n / 30:.2f}s", "OVERRUN" if over else "", "hard changes at file t", cuts)
print("checked; flagged", bad)
