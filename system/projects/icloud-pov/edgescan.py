# Flag a cut that lets a FRAGMENT of the next/previous word in: a level jump in the last 0.12 s before an out-point
# (a word starting, e.g. Tal's loud "A lot" 30 ms before the cut) or in the first 0.12 s after an in-point.
#   python edgescan.py pov-muslim pov-ghana ...
import json, subprocess, sys
import numpy as np
from pathlib import Path

P = Path(__file__).resolve().parent.parent
SRC = json.loads((P / "_frameio/cache/local-sources.json").read_text(encoding="utf-8"))

def lv(path, t0, dur):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{max(0, t0):.3f}", "-t", f"{dur:.3f}", "-i", path, "-map", "0:a:0",
                          "-ac", "1", "-ar", "16000", "-f", "s16le", "-"], capture_output=True).stdout
    a = np.frombuffer(raw, dtype=np.int16).astype(float)
    n = 320
    return [20 * np.log10(np.sqrt((a[i:i + n] ** 2).mean()) / 32768 + 1e-9) for i in range(0, len(a) - n + 1, n)]

for slug in sys.argv[1:]:
    beats = json.loads((P / slug / "edit.json").read_text(encoding="utf-8"))["beats"]
    for k, b in enumerate(beats, 1):
        path = SRC[b[0]]["path"]
        nxt = beats[k] if k < len(beats) else None
        if not (nxt and nxt[0] == b[0] and abs(nxt[1] - b[2]) < 0.05):      # a shared join is continuous audio
            L = lv(path, b[2] - 0.30, 0.30)                                 # 15 frames ending at the cut
            base, edge = np.median(L[:8]), max(L[-6:])
            if edge - min(L[-9:-5]) > 12 and edge > -22:
                print(f"{slug} beat {k:02d} OUT {b[2]:.2f}: onset in the last 0.12 s ({min(L[-9:-5]):.0f} -> {edge:.0f} dB)")
        prv = beats[k - 2] if k > 1 else None
        if not (prv and prv[0] == b[0] and abs(prv[2] - b[1]) < 0.05):
            L = lv(path, b[1], 0.30)
            edge = max(L[:6])
            if edge - min(L[5:9]) > 12 and edge > -22:
                print(f"{slug} beat {k:02d} IN  {b[1]:.2f}: a word tail in the first 0.12 s ({edge:.0f} -> {min(L[5:9]):.0f} dB)")
    print(f"{slug}: scanned {len(beats)} beats")
