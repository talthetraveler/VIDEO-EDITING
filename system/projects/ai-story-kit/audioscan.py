# Clicks, hard drop-outs and hard starts in a finished mix (2026-12-06).  python audioscan.py <video>
import sys, subprocess, numpy as np
f = sys.argv[1]; sr = 48000
raw = subprocess.run(["ffmpeg","-v","error","-i",f,"-vn","-ac","1","-ar",str(sr),"-f","f32le","-"],capture_output=True).stdout
x = np.frombuffer(raw, np.float32)
# clicks: a sample-to-sample jump far above the local level
d = np.abs(np.diff(x)); win = sr // 100
loc = np.convolve(d, np.ones(win) / win, mode="same") + 1e-4
clk = np.where((d > 0.12) & (d > 12 * loc))[0]
clicks = sorted(set(round(i / sr, 2) for i in clk))
# hard cut-offs: 10 ms RMS falls > 30 dB in one step while speech level was high
h = sr // 100; n = len(x) // h
r = 20 * np.log10(np.sqrt((x[: n * h].reshape(n, h) ** 2).mean(axis=1)) + 1e-6)
cuts = [round(i * 0.01, 2) for i in range(1, n) if r[i - 1] > -30 and r[i] < r[i - 1] - 30]
ons = [round(i * 0.01, 2) for i in range(1, n) if r[i - 1] < -55 and r[i] > -25]
print("clicks", clicks[:40]); print("hard drop-outs", cuts[:40]); print("hard starts from silence", ons[:40])
# 2026-12-09 (qa gate): exit 1 on clicks or hard drop-outs. "Hard starts from silence" are printed only (a word after real
# silence is one). Output above is unchanged.
sys.exit(1 if (clicks or cuts) else 0)
