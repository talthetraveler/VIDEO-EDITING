# v5captions.py <cache_dir> - caption inputs for V5 without the A: drive.
# phrase-captions.py reads the clip's aligned words from projects/_frameio/cache/transcripts/<id>.json; that cache is a
# link to the A: drive, offline on 2026-12-13. This rebuilds the same file in <cache_dir>/transcripts/ from the words
# measured on the A-roll itself (filmwords.json = WhisperX onsets; Groq on IMAN_V4_RAW for the word ENDS, because
# WhisperX collapsed the ends of "74 times." and "280 years of prison." - the V4 glitch), mapped back to source seconds
# through the beats. Also writes phrases.json with EVERY word (V5 has no key lines: the red boxes are nocap windows).
import json, os, sys
P = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ID = "local-eb9dbf333715d631"
S = "C:/Users/taldo/AppData/Local/Temp/claude/1b32f1a5c62b844e/d805ccf2-05d2-4875-8beb-cf55318cf9c8/scratchpad/iman"
cache = sys.argv[1]
os.makedirs(os.path.join(cache, "transcripts"), exist_ok=True)
fw = json.load(open(os.path.join(P, "filmwords.json"), encoding="utf-8"))
gq = json.load(open(os.path.join(S, "v4rawcheck.json"), encoding="utf-8"))["words"]
beats = json.load(open(os.path.join(P, "edit.json"), encoding="utf-8"))["beats"]
starts, t = [], 0.0
for b in beats:
    starts.append(t); t += round((b[2] - b[1]) * 30) / 30
norm = lambda x: "".join(c for c in x.lower() if c.isalnum() or c == "'")
j = 0
words = []
for k, w in enumerate(fw):
    s, e = w["t"], w["e"]
    for q in range(max(0, j - 3), min(len(gq), j + 8)):          # the same word in the Groq pass
        if norm(gq[q]["w"]) == norm(w["w"]) and abs(gq[q]["s"] - s) < 0.6:
            j = q + 1
            nxt = fw[k + 1]["t"] if k + 1 < len(fw) else gq[q]["e"]
            if gq[q]["e"] > e + 0.25:
                e = min(gq[q]["e"], nxt - 0.02)
            break
    n = w["beat"] - 1
    off = beats[n][1] - starts[n]
    words.append({"word": " " + w["w"], "start": round(s + off, 3), "end": round(max(e, s + 0.08) + off, 3)})
segs, cur = [], []
for w in words:
    cur.append(w)
    if w["word"].strip()[-1:] in ".?!":
        segs.append({"start": cur[0]["start"], "end": cur[-1]["end"], "text": "".join(x["word"] for x in cur).strip()}); cur = []
if cur:
    segs.append({"start": cur[0]["start"], "end": cur[-1]["end"], "text": "".join(x["word"] for x in cur).strip()})
json.dump({"words": words, "segments": segs, "text": " ".join(s["text"] for s in segs), "_note": "rebuilt by tools/v5captions.py"},
          open(os.path.join(cache, "transcripts", ID + ".json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
json.dump({ID: [{"start": s["start"], "end": s["end"], "text": s["text"]} for s in segs]},
          open(os.path.join(P, "phrases.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
print(len(words), "words,", len(segs), "phrases")
