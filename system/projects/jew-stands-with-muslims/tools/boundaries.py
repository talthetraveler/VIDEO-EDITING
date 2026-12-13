# boundaries.py - check every beat's in/out point against the SOURCE audio energy (not the word timings, which collapse at
# sentence ends: "74 times" and "280 years of prison" were aligned into 0.06-0.2 s and the cuts clipped them).
# Speech = voice-band (120-4000 Hz) RMS more than 14 dB over the take's floor. Prints, per beat, whether speech runs
# into the in-point or past the out-point, and a suggested safe point (0.12 s before onset, 0.30 s after the last speech).
import json, subprocess, sys, numpy as np
SRC = "C:/Users/taldo/Downloads/videos to edit/system/projects/jew-stands-with-muslims/JSWM_SDR_MEZZ.mov"
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", SRC, "-ac", "1", "-ar", "16000", "-af", "highpass=f=120,lowpass=f=4000", "-f", "s16le", "-"],
                     capture_output=True).stdout
x = np.frombuffer(raw, np.int16).astype(np.float32) / 32768
hop = 160
fr = len(x) // hop
rms = np.sqrt(np.mean(x[: fr * hop].reshape(fr, hop) ** 2, axis=1) + 1e-12)
db = 20 * np.log10(rms)
floor = np.percentile(db, 15)
sp = db > floor + 14
T = lambda t: int(round(t * 100))
cfg = json.load(open("edit.json", encoding="utf-8"))
out = []
for n, b in enumerate(cfg["beats"], 1):
    a, z = b[1], b[2]
    # speech touching the in-point: any speech in the 0.12 s before it
    pre = sp[max(0, T(a) - 12):T(a)].any()
    on = T(a)
    while on > 0 and sp[on - 1]: on -= 1
    # speech running past the out-point: walk forward while speech continues (gaps < 0.15 s allowed)
    e = T(z); k = e; gap = 0
    while k < len(sp) and gap < 15:
        if sp[k]: gap = 0
        else: gap += 1
        k += 1
    last = k - gap
    post = last > T(z) - 25            # speech within the last 0.25 s before the out-point or after it
    sug_a = round(min(a, on / 100 - 0.12), 2) if pre else a
    sug_z = round(max(z, last / 100 + 0.30), 2) if post else z
    flag = ("HEAD " if pre else "") + ("TAIL" if post and last > T(z) else "")
    print(f"beat {n:2d} {a:6.2f}-{z:6.2f}  speech-into-in:{'Y' if pre else '-'}  last speech {last/100:6.2f}  -> {sug_a:6.2f}-{sug_z:6.2f} {flag}")
    out.append(dict(n=n, a=a, z=z, sug_a=sug_a, sug_z=sug_z, last=last / 100, flag=flag))
json.dump(out, open("_review/boundaries.json", "w"), indent=1)
print("floor", round(float(floor), 1), "dBFS")

# --- the real test: speech DROPPED by the edit = speech frames inside the removed gap between two consecutive beats
print("\nGAPS removed by the edit (speech inside them = a clipped word):")
gaps = []
for (b1, b2) in zip(cfg["beats"], cfg["beats"][1:]):
    g0, g1 = b1[2], b2[1]
    if g1 <= g0 + 0.01:
        continue
    seg = sp[T(g0):T(g1)]
    if seg.any():
        idx = np.where(seg)[0]
        s0, s1 = g0 + idx[0] / 100, g0 + (idx[-1] + 1) / 100
        print(f"  {g0:6.2f}-{g1:6.2f}: speech {s0:6.2f}-{s1:6.2f} ({len(idx)*10} ms) DROPPED")
        gaps.append(dict(after_beat=cfg["beats"].index(b1) + 1, gap=[g0, g1], speech=[round(s0, 2), round(s1, 2)]))
    else:
        print(f"  {g0:6.2f}-{g1:6.2f}: clean")
json.dump(gaps, open("_review/dropped_speech.json", "w"), indent=1)
