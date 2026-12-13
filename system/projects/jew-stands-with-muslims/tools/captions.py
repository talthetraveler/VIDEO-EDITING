# captions.py - caption input for phrase-captions without the A: drive: the Groq words heard on the A-roll itself
# (_review/rawwords.json, film time) mapped back to SOURCE seconds through the beats, written as the clip's transcript in
# the scratch cache that tools/phrase-captions-jswm.py reads. Auto phrases (nissim, 3 words) come from these words.
import json, os
P = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CACHE = "C:/Users/taldo/AppData/Local/Temp/claude/1b32f1a5c62b844e/d805ccf2-05d2-4875-8beb-cf55318cf9c8/scratchpad/jswm/cache"
os.makedirs(CACHE + "/transcripts", exist_ok=True)
cfg = json.load(open(os.path.join(P, "edit.json"), encoding="utf-8"))
beats = cfg["beats"]; ID = beats[0][0]
starts, t = [], 0.0
for b in beats:
    starts.append(t); t += round((b[2] - b[1]) * 30) / 30
gw = json.load(open(os.path.join(P, "_review", "rawwords.json"), encoding="utf-8"))["words"]
words = []
for k, w in enumerate(gw):
    s, e = w["start"], w["end"]
    n = max(i for i in range(len(beats)) if starts[i] <= s + 0.02)
    nxt = gw[k + 1]["start"] if k + 1 < len(gw) else e
    e = min(e, max(s + 0.12, nxt - 0.02)) if nxt > s else e
    e = min(e, starts[n] + (beats[n][2] - beats[n][1]))            # never past its beat
    off = beats[n][1] - starts[n]
    words.append({"word": " " + w["word"], "start": round(s + off, 3), "end": round(max(e, s + 0.08) + off, 3)})
segs, cur = [], []
for w in words:
    cur.append(w)
    if w["word"].strip()[-1:] in ".?!,":
        segs.append({"start": cur[0]["start"], "end": cur[-1]["end"], "text": "".join(x["word"] for x in cur).strip()}); cur = []
if cur:
    segs.append({"start": cur[0]["start"], "end": cur[-1]["end"], "text": "".join(x["word"] for x in cur).strip()})
json.dump({"words": words, "segments": segs, "aligned": True, "text": " ".join(s["text"] for s in segs), "_note": "rebuilt by jew-stands-with-muslims/tools/captions.py"},
          open(f"{CACHE}/transcripts/{ID}.json", "w", encoding="utf-8"), indent=1, ensure_ascii=False)
print(len(words), "words,", len(segs), "segments ->", ID)
