# (copied from ai-story-damascus-torah 2026-12-06) Translated bites (here Dari + the Persian chant): Groq's word times on non-English audio are not trustworthy (LESSONS 2026-12-05, Thaha V2), and the
# engine maps caption words to Groq tokens by position. This rewrites words.json for every BITELANG segment: one token per ENGLISH
# caption word, their starts spread evenly over the bite's SPEECH time (50 ms frames above -38 dBFS; pauses get no words).
# Run inside v1 after engine.py has written words.json, then run engine.py again:  python fix_words.py
import json, re, subprocess, sys, os
import numpy as np
sys.path.insert(0, os.getcwd())
import story as S

W = json.load(open("words.json", encoding="utf-8"))
for seg in W:
    n = seg["seg"]
    if n not in getattr(S, "BITELANG", {}):
        continue
    eng = [w for w in re.sub(r"&[a-z]+;", "'", S.TEXT[n]).replace("|", " ").split() if w.strip("*~!")]
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", f"vo/{n}.wav", "-ac", "1", "-ar", "16000", "-f", "s16le", "-"], capture_output=True).stdout
    x = np.frombuffer(raw, dtype=np.int16).astype(float) / 32768
    fr = 800
    db = [20 * np.log10(np.sqrt(np.mean(x[i:i + fr] ** 2)) + 1e-9) for i in range(0, len(x) - fr, fr)]
    act = [i * 0.05 for i, d in enumerate(db) if d > -38]          # times (s) of speech frames
    assert act, f"{n}: no speech found"
    k = len(act)
    starts = [round(act[min(k - 1, int(j * k / len(eng)))], 3) for j in range(len(eng))]
    seg["words"] = [{"word": w.strip("*~!"), "start": s} for w, s in zip(eng, starts)]
    print(n, len(eng), "words over", round(k * 0.05, 2), "s of speech, first", starts[0], "last", starts[-1])
json.dump(W, open("words.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)
