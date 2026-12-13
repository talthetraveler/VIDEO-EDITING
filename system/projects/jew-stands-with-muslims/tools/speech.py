# speech.py - voice-band energy (120-4000 Hz) of the SOURCE every 10 ms; prints speech runs (> floor + 14 dB, gaps < 0.15 s bridged)
import subprocess, numpy as np, json, sys
SRC = "C:/Users/taldo/Downloads/videos to edit/system/projects/jew-stands-with-muslims/IMG_2872.MOV"
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", SRC, "-map", "0:a:0", "-ac", "1", "-ar", "16000", "-af", "highpass=f=120,lowpass=f=4000", "-f", "s16le", "-"], capture_output=True).stdout
x = np.frombuffer(raw, np.int16).astype(np.float32) / 32768
hop = 160; fr = len(x) // hop
db = 20 * np.log10(np.sqrt(np.mean(x[:fr * hop].reshape(fr, hop) ** 2, axis=1) + 1e-12))
floor = np.percentile(db, 15); thr = float(sys.argv[1]) if len(sys.argv) > 1 else 14
sp = db > floor + thr
runs = []; i = 0
while i < len(sp):
    if sp[i]:
        j = i
        while j < len(sp) and sp[j]: j += 1
        runs.append([i, j]); i = j
    else: i += 1
m = []
for r in runs:
    if m and r[0] - m[-1][1] < 15: m[-1][1] = r[1]
    else: m.append(r)
print("floor", round(float(floor), 1), "dB  p50", round(float(np.percentile(db, 50)), 1), " p95", round(float(np.percentile(db, 95)), 1))
for a, b in m:
    print(f"{a/100:6.2f}-{b/100:6.2f} ({(b-a)*10} ms) peak {db[a:b].max():.1f}")
np.save("C:/Users/taldo/Downloads/videos to edit/system/projects/jew-stands-with-muslims/_review/db.npy", db)
