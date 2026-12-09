# Frame-by-frame glitch scan (2026-12-06, Tal: "you see that there are glitches?"): flashes, jumps inside a shot, stutter.  python framescan.py <video> <timeline.json>
import sys, subprocess, numpy as np, json
f, tl = sys.argv[1], sys.argv[2]
W, H = 72, 128
raw = subprocess.run(["ffmpeg","-v","error","-i",f,"-vf",f"scale={W}:{H},format=gray","-f","rawvideo","-"],capture_output=True).stdout
fr = np.frombuffer(raw, np.uint8).reshape(-1, H, W).astype(np.float32)
n = len(fr); fps = 30
d = np.abs(np.diff(fr, axis=0)).mean(axis=(1, 2))          # d[i] = change from frame i to i+1
shots = json.load(open(tl, encoding="utf-8"))["shots"]
cuts = [round(s[0] * fps) for s in shots]
def near_cut(i, k=2): return any(abs(i - c) <= k for c in cuts)
# 1) flash: frame i differs a lot from both i-1 and i+1, and i-1 ~ i+1
flashes = [i for i in range(1, n - 1) if d[i - 1] > 12 and d[i] > 12 and np.abs(fr[i - 1] - fr[i + 1]).mean() < 0.5 * min(d[i - 1], d[i])]
# 2) hard change inside a shot (not near a planned cut)
jumps = [i + 1 for i in range(n - 1) if d[i] > 18 and not near_cut(i + 1)]
# 3) stutter inside moving video: a frame identical to the previous while neighbours move
stut = [i + 1 for i in range(1, n - 2) if d[i] < 0.15 and d[i - 1] > 2 and d[i + 1] > 2]
print("frames", n, "| flashes", [round(i / fps, 2) for i in flashes][:40])
print("jumps not at a planned cut", [round(i / fps, 2) for i in jumps][:40])
print("stutter frames", len(stut), [round(i / fps, 2) for i in stut][:60])
# 2026-12-09 (qa gate): exit 1 when there is a defect. Flashes and hard jumps not at a planned cut are defects; stutter frames are
# printed but do not fail (25->30 fps sources repeat a frame by design). Output above is unchanged.
sys.exit(1 if (flashes or jumps) else 0)
