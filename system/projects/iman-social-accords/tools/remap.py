# remap.py - old film time (V3 A-roll, beats_3580050) -> new film time (V4 A-roll, edit.json beats, frame-exact).
# A time within 0.08 s of an old beat END stays at the new beat end (a cut on a word boundary stays on it); otherwise the
# time follows its source second.
import json, os, subprocess
P = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def _dur(f):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f], capture_output=True, text=True).stdout)
old_b = json.load(open(os.path.join(P, "edit-v3.json"), encoding="utf-8"))["beats"]
new_b = json.load(open(os.path.join(P, "edit.json"), encoding="utf-8"))["beats"]
cache = os.path.join(P, "_review", "old_beat_durs.json")
if os.path.exists(cache):
    od = json.load(open(cache))
else:
    od = [_dur(os.path.join(P, "beats_3580050", f"{n:02d}.mp4")) for n in range(1, len(old_b) + 1)]
    json.dump(od, open(cache, "w"))
nd = [round((b[2] - b[1]) * 30) / 30 for b in new_b]
oo, no = [0.0], [0.0]
for d in od: oo.append(oo[-1] + d)
for d in nd: no.append(no[-1] + d)
def remap(t):
    if t >= oo[-1]: return round(no[-1] - (oo[-1] - t), 3)
    for n in range(len(od)):
        if oo[n] - 1e-6 <= t < oo[n + 1]:
            u = t - oo[n]
            if od[n] - u <= 0.08:
                return round(no[n] + nd[n] - (od[n] - u), 3)
            src = old_b[n][1] + u
            return round(min(no[n] + nd[n], max(no[n], no[n] + (src - new_b[n][1]))), 3)
    return t
if __name__ == "__main__":
    for t in (0, 1.52, 2.62, 3.52, 9.20, 16.30, 41.30, 46.07, 49.11, 56.87, 59.05, 65.58, 89.47, 90.93):
        print(t, "->", remap(t))
    print("old film", round(oo[-1], 3), "new film", round(no[-1], 3))
