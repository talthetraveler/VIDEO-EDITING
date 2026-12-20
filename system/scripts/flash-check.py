# FLASH-CHECK - finds a 1-5 frame flash of another shot (Tal 2026-12-20: "there was a glitch on 32 seconds": ONE frame
# of the previous source shot, because the in-point sat 0.02 s before a cut inside the source). min-shot.mjs misses it.
#   python system/scripts/flash-check.py <video> [max frames, default 5]     exit 1 = a flash, with its time
import subprocess, sys
import numpy as np
W, H = 54, 96; MAXN = int(sys.argv[2]) if len(sys.argv) > 2 else 5
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", sys.argv[1], "-vf", f"fps=30,scale={W}:{H},format=gray", "-f", "rawvideo", "-"], capture_output=True).stdout
f = np.frombuffer(raw, np.uint8).reshape(-1, H, W).astype(np.float32)
d = np.abs(f[1:] - f[:-1]).mean((1, 2)); med = np.array([np.median(d[max(0, i - 8):i + 9]) for i in range(len(d))])
cuts = [i + 1 for i in range(len(d)) if d[i] > 14 and d[i] > 3.0 * med[i]]
bad = [(a, b) for a, b in zip(cuts, cuts[1:]) if b - a <= MAXN]
print(f"{len(f)} frames, {len(cuts)} hard cuts")
for a, b in bad: print(f"FLASH {a/30:.2f}s: {b-a} frame(s)")
sys.exit(1 if bad else 0)
