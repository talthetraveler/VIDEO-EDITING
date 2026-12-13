# wordcheck.py <render_words.json> - Groq on the RENDER vs the A-roll's own words (_review/rawwords.json): every word heard?
import json, sys, difflib, re, os
P = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
n = lambda w: re.sub(r"[^a-z0-9']", "", w.lower().replace("-", ""))
ref = [w for w in json.load(open(os.path.join(P, "_review", "rawwords.json"), encoding="utf-8"))["words"]]
got = json.load(open(sys.argv[1], encoding="utf-8"))["words"]
A = [n(w["word"]) for w in ref]; B = [n(w["word"]) for w in got]
sm = difflib.SequenceMatcher(None, A, B, autojunk=False)
miss = 0
for op, a0, a1, b0, b1 in sm.get_opcodes():
    if op != "equal":
        miss += a1 - a0
        print(f"  {op:8s} ref {ref[a0]['start'] if a0 < len(ref) else '-':>6} {' '.join(w['word'] for w in ref[a0:a1])!r:40s} -> heard {' '.join(w['word'] for w in got[b0:b1])!r}")
print(f"{len(A) - miss} of {len(A)} reference words matched exactly; ratio {sm.ratio():.3f}")
