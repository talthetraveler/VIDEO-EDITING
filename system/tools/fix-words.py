# fix-words.py - re-time one stretch of a clip's transcript with the words actually SAID there (false starts and
# all), when the aligner slipped because the transcript left a false start or a word out (2026-11-27).
#   python system/tools/fix-words.py <clip id> <from s> <to s> "<what is said, in order>" [more "from|to|text" segments]
# The text comes from listening by measurement: Groq on that short window alone, checked against the sound level.
import json, os, sys, whisperx
SYS = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
cid = sys.argv[1]
T = os.path.join(SYS, "projects/_frameio/cache/transcripts", cid + ".json")
SRC = json.load(open(os.path.join(SYS, "projects/_frameio/cache/local-sources.json"), encoding="utf-8"))
segs = [{"start": float(sys.argv[2]), "end": float(sys.argv[3]), "text": sys.argv[4]}]
segs += [dict(zip(("start", "end", "text"), (float(x.split("|")[0]), float(x.split("|")[1]), x.split("|")[2]))) for x in sys.argv[5:]]
lo, hi = min(s["start"] for s in segs), max(s["end"] for s in segs)
tr = json.load(open(T, encoding="utf-8"))
audio = whisperx.load_audio(SRC[cid]["path"])
m, meta = whisperx.load_align_model(language_code="en", device="cpu")
r = whisperx.align(segs, m, meta, audio, "cpu", return_char_alignments=False)
new = [{"word": w["word"], "start": round(float(w["start"]), 3), "end": round(float(w["end"]), 3), "realigned": True}
       for w in r["word_segments"] if "start" in w]
# Replace only the words INSIDE each given segment. It used to drop everything from the first segment's start to the
# last one's end: "58.7-60.65" + "133.6|139.6|..." deleted 313 words of IMG_1211 in between (2026-11-27).
inside = lambda t: any(s["start"] <= t < s["end"] for s in segs)
tr["words"] = sorted([w for w in tr["words"] if not inside(w["start"])] + new, key=lambda w: w["start"])
json.dump(tr, open(T, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(" ".join(f"{w['word']}@{w['start']:.2f}" for w in new))
