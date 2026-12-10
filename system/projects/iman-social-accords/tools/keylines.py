# keylines.py - turns the KEY LINES below (Dr Jonna V6 device) into broll.json "keylines" (film times from the aligned
# words) and writes phrases.json for every OTHER word, so phrase-captions never doubles a key line.
import json, os
P = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ID = "local-eb9dbf333715d631"
fw = json.load(open(os.path.join(P, "filmwords.json"), encoding="utf-8"))
tr = json.load(open(r"C:/Users/taldo/Downloads/videos to edit/system/projects/_frameio/cache/transcripts/" + ID + ".json", encoding="utf-8"))
# (film time of the first word ~, number of small words, number of big words, big text, gold)
KL = [(2.75, 0, 2, "HER CRIME?", False),
      (16.42, 2, 6, "NO ONE IS TALKING ABOUT THIS.", False),
      (25.05, 0, 2, "PEACEFULLY PROTESTING.", False),
      (47.07, 4, 2, "A BIBLE.", True),
      (57.02, 3, 2, "IS SILENT.", False),
      (59.19, 1, 4, "SHOULDN'T BE A CRIME.", False),
      (60.60, 2, 4, "SHOULDN'T BE A CRIME.", False),
      (62.38, 3, 5, "SHOULD NOT BE A CRIME.", False),
      (89.59, 3, 2, "FOR GOOD.", True)]
import sys as _s; _s.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
if os.environ.get("KL_REMAP"):            # V4: the KL times above are V3 film times
    from remap import remap as _R
    KL = [(_R(t0), ns, nb, big, gold) for t0, ns, nb, big, gold in KL]
excl, out = set(), []
for t0, ns, nb, big, gold in KL:
    i = min(range(len(fw)), key=lambda k: abs(fw[k]["t"] - t0))
    ws = fw[i:i + ns + nb]
    nxt = fw[i + ns + nb]["t"] if i + ns + nb < len(fw) else ws[-1]["e"] + 0.6
    small = " ".join(w["w"] for w in ws[:ns])
    t1 = min(ws[-1]["e"] + 0.4, nxt - 0.03)
    out.append({"t": round(ws[0]["t"] - 0.04, 3), "bt": round(ws[ns]["t"] - 0.04, 3), "t1": round(t1, 3), "small": small, "big": big, "gold": gold,
                "words": " ".join(w["w"] for w in ws)})
    excl.update(range(i, i + ns + nb))
# phrases.json: the remaining words, grouped by sentence (transcript segments), in SOURCE seconds
words = tr["words"]
keep = []
# filmwords index k corresponds to the k-th transcript word that fell inside a beat; rebuild that mapping
src_idx = []
beats = json.load(open(os.path.join(P, "edit.json"), encoding="utf-8"))["beats"]
for j, w in enumerate(words):
    if any(b[1] - 0.01 <= w["start"] < b[2] for b in beats):
        src_idx.append(j)
assert len(src_idx) == len(fw), (len(src_idx), len(fw))
excl_src = {src_idx[k] for k in excl}
phr = []
for seg in tr["segments"]:
    run = []
    for j, w in enumerate(words):
        if not (seg["start"] - 0.05 <= w["start"] < seg["end"] + 0.05):
            continue
        if j in excl_src or j not in set(src_idx):
            if run: phr.append(run); run = []
            continue
        run.append(w)
    if run: phr.append(run)
seen, phrases = set(), []
for r in phr:
    key = (r[0]["start"], r[-1]["end"])
    if key in seen: continue
    seen.add(key)
    phrases.append({"start": round(r[0]["start"], 3), "end": round(r[-1]["end"], 3), "text": " ".join(w["word"].strip() for w in r)})
json.dump({ID: phrases}, open(os.path.join(P, "phrases.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
b = json.load(open(os.path.join(P, "broll.json"), encoding="utf-8"))
b["keylines"] = out
json.dump(b, open(os.path.join(P, "broll.json"), "w", encoding="utf-8"), indent=1)
for o in out: print(o["t"], o["bt"], o["t1"], "|", o["words"], "->", o["small"], "/", o["big"])
print(len(phrases), "phrases")
