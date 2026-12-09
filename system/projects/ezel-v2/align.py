"""Caption timing from the FINAL edited audio.
phrases.txt: one caption per line, '/' = line break, optional ' | spoken words' when the
display text differs from what the recogniser hears. Coarse windows come from two ASR
passes (turbo + large-v3); exact word times from wav2vec2 forced alignment (whisperx).
Writes captions.json and prints every disagreement between the three sources."""
import json, re, sys, os
d = sys.argv[1]
norm = lambda s: re.sub(r"[^a-z0-9']", "", s.lower())
def load(tag):
    j = json.load(open(f"{d}/stt-{tag}.json"))
    return [(norm(w.get("word") or w.get("text")), w["start"], w["end"]) for w in j["words"]]
A, B = load("turbo"), load("large")
phr = []
for line in open(f"{d}/phrases.txt", encoding="utf-8"):
    line = line.rstrip("\n")
    if not line.strip() or line.startswith("#"): continue
    disp, _, say = line.partition(" | ")
    hint = None
    m = re.match(r"^@([\d.]+)\s+(.*)$", disp)
    if m: hint, disp = float(m.group(1)), m.group(2)
    say = say or disp.replace("/", " ")
    phr.append({"text": disp.replace("/", "\n").strip(), "words": [norm(w) for w in say.split() if norm(w)], "hint": hint})
def locate(words, src, pos, hint):
    """find the phrase in src at/after pos (fuzzy: >=60% of words in order)"""
    best = None
    n = len(words)
    for i in range(pos, len(src)):
        if hint is not None and src[i][1] < hint - 1.5: continue
        if hint is None and best is None and i > pos + 14: break
        j, hit, first, last = i, 0, None, None
        for w in words:
            for k in range(j, min(j + 3, len(src))):
                if src[k][0] == w or (len(w) > 3 and src[k][0][:4] == w[:4]):
                    hit += 1; first = k if first is None else first; last = k; j = k + 1; break
        if hit and hit >= max(1, round(0.6 * n)) and first == i:
            return first, last
    return None
pa = pb = 0
for p in phr:
    ra, rb = locate(p["words"], A, pa, p["hint"]), locate(p["words"], B, pb, p["hint"])
    p["asr"] = []
    for r, src in ((ra, A), (rb, B)):
        if r: p["asr"].append((src[r[0]][1], src[r[1]][2]))
    if ra: pa = ra[1] + 1
    if rb: pb = rb[1] + 1
    if not p["asr"]:
        print("!! NOT FOUND in either ASR:", p["text"].replace("\n", " / ")); continue
import whisperx
audio = whisperx.load_audio(f"{d}/locked.wav")
model, meta = whisperx.load_align_model(language_code="en", device="cpu")
# FULL-CONTEXT alignment: one segment per continuous dialogue block (lines of '=== a b' in
# phrases.txt), containing every spoken word incl. '~' lines that are aligned but not shown.
blocks = json.load(open(f"{d}/blocks.json"))
out = []
for (ba, bb) in blocks:
    grp = [p for p in phr if p["asr"] and ba - 0.5 <= min(a for a, _ in p["asr"]) < bb]
    text = " ".join(" ".join(p["words"]) for p in grp)
    res = whisperx.align([{"start": ba, "end": bb, "text": text}], model, meta, audio, "cpu", return_char_alignments=False)
    ws = [w for s_ in res["segments"] for w in s_.get("words", [])]
    k = 0
    for p in grp:
        mine = ws[k:k + len(p["words"])]; k += len(p["words"])
        mine = [w for w in mine if "start" in w]
        a0 = sorted(a for a, _ in p["asr"]); b0 = sorted(b for _, b in p["asr"])
        if mine: t0, t1, sc = mine[0]["start"], mine[-1]["end"], min(w.get("score", 0) for w in mine)
        else: t0, t1, sc = a0[0], b0[-1], 0
        import statistics
        S = [t0] + a0; E = [t1] + b0
        ms, me = statistics.median(S), statistics.median(E)
        flag = ""
        if max(S) - min(S) > 0.45: flag += f"  S[{t0:.2f}|" + ",".join(f"{x:.2f}" for x in a0) + "]"
        if max(E) - min(E) > 0.6: flag += f"  E[{t1:.2f}|" + ",".join(f"{x:.2f}" for x in b0) + "]"
        if p["text"].startswith("~"):
            print(f"   (hidden {ms:.2f}-{me:.2f} {p['text']}){flag}"); continue
        out.append({"text": p["text"], "s": round(ms, 3), "e": round(max(me, ms + 0.2), 3), "flag": flag})
fix = json.load(open(f"{d}/fix.json")) if os.path.exists(f"{d}/fix.json") else {}
for k, c in enumerate(out):
    if str(k) in fix: c["s"], c["e"] = fix[str(k)]; c["flag"] += "  (hand-set)"
for k in range(1, len(out)):
    if out[k]["s"] < out[k - 1]["s"] + 0.3: out[k]["s"] = out[k - 1]["s"] + 0.3
# display windows: lead 0.06s, hold to +0.25 after last word, never overlap, clear on pauses
caps = []
for k, c in enumerate(out):
    t0 = max(0, c["s"] - 0.06); t1 = c["e"] + 0.25
    if t1 - t0 < 0.7: t1 = t0 + 0.7
    if k + 1 < len(out):
        nxt = out[k + 1]["s"] - 0.06
        if nxt - c["e"] < 0.7: t1 = nxt          # continuous speech: hand over exactly
        t1 = min(t1, nxt)
    caps.append({"text": c["text"], "t0": round(t0, 3), "t1": round(t1, 3)})
    print(f"{k:3d} {t0:7.2f}-{t1:7.2f}  {c['text'].replace(chr(10), ' / ')}{c['flag']}")
ov = sum(1 for a, b in zip(caps, caps[1:]) if b["t0"] < a["t1"] - 1e-6)
print("captions", len(caps), "overlaps", ov, "shortest", min(c["t1"] - c["t0"] for c in caps))
json.dump(caps, open(f"{d}/captions.json", "w"), indent=1)
