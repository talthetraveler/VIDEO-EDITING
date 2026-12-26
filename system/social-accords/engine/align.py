# every caption word timed against the real clip sound, using the exact wording in shots.SAY -> words.json (seconds inside each shot)
import json, re, subprocess, numpy as np, warnings; warnings.filterwarnings("ignore")
from shots import *
import whisperx
SR = 16000; A = []; seg = []; o = 0.0
for i, (k, a, z) in enumerate(CUT, 1):
    y = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", src(k)[0], "-map", "0:a:0", "-ac", "1", "-af", f"aresample={SR}:async=1:first_pts=0", "-f", "f32le", "-"], capture_output=True).stdout, np.float32)[int(a * SR):int(z * SR)]
    if i in SAY: seg.append({"start": o, "end": o + len(y) / SR, "text": SAY[i].replace("|", " ").replace("100%", "hundred").replace("7 years", "seven years"), "i": i, "o": o})
    A.append(y); o += len(y) / SR
A = np.concatenate(A).copy(); m, meta = whisperx.load_align_model("en", "cpu"); out = {}
for s in seg:
    r = whisperx.align([{k: s[k] for k in ("start", "end", "text")}], m, meta, A, "cpu"); W = [w for g in r["segments"] for w in g["words"]]; toks = SAY[s["i"]].replace("|", " | ").split(); L = []; j = 0; line = 0
    for t in toks:
        if t == "|": line += 1; continue
        n = 2 if t == "78" else 1; ws = W[j:j + n]; j += n; st = [w["start"] for w in ws if "start" in w]; en = [w["end"] for w in ws if "end" in w]
        L.append([t, round(st[0] - s["o"], 3) if st else None, round(en[-1] - s["o"], 3) if en else None, line, round(float(np.mean([w.get("score", 0) for w in ws])), 2)])
    assert j == len(W), (s["i"], j, len(W)); out[s["i"]] = L
json.dump(out, open("words.json", "w"), indent=0)
for i, L in out.items():
    print(f"S{i:02d}", " ".join(f"{t}@{a:.2f}" + (f"?{c}" if c < .3 else "") if a is not None else t + "@??" for t, a, e, l, c in L))
