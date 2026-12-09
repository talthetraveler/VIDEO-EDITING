# rms.py ID a b -> 0.1 s RMS dB line
import sys, subprocess, numpy as np
i, a, b = sys.argv[1], float(sys.argv[2]), float(sys.argv[3])
raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(a), "-to", str(b), "-i", f"clips/{i}.mp4", "-ac", "1", "-ar", "16000", "-f", "s16le", "-"], capture_output=True).stdout
x = np.frombuffer(raw, np.int16).astype(float) / 32768
n = 1600
for k in range(len(x) // n):
    r = np.sqrt(np.mean(x[k*n:(k+1)*n] ** 2)) + 1e-9
    db = 20 * np.log10(r)
    print(f"{a + k*0.1:7.1f} {db:6.1f} " + "#" * max(0, int((db + 60) / 2)))
