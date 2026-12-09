# Run after engine.py re-transcribes words.json (any story.py edit does), then run engine.py again.
# Groq writes "for $31,500" (and sometimes "$72 billion") as ONE token; the engine maps caption words to tokens by position,
# so one merged token pushes every later key word one word late ("$31,500" showed on "and", Tal 2026-12-05).
import json, re
w = json.load(open("words.json", encoding="utf-8"))
n = 0
for seg in w:
    out = []
    for i, x in enumerate(seg["words"]):
        parts = x["word"].split()
        if len(parts) > 1:
            nxt = seg["words"][i + 1]["start"] if i + 1 < len(seg["words"]) else x["start"] + 0.4 * len(parts)
            step = min(0.25, (nxt - x["start"]) / len(parts))
            out += [{"word": p, "start": round(x["start"] + k * step, 3)} for k, p in enumerate(parts)]
            n += 1
        else:
            out.append(x)
    seg["words"] = out
json.dump(w, open("words.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print("split", n, "merged tokens")
