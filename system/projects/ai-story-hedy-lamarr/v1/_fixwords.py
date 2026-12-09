# _fixwords.py: Groq merged "bonds, $25" into one token in n10; split it on the measured energy gap (RMS 20 ms: "bonds" 0.78-1.20,
# silence 1.22-1.42, "twenty-five" from 1.45). Idempotent. Run after any words.json rebuild.
import json
W = json.load(open("words.json", encoding="utf-8"))
for s in W:
    if s["seg"] == "n10":
        out = []
        for w in s["words"]:
            if w["word"] == "bonds, $25":
                out += [{"word": "bonds,", "start": 0.78}, {"word": "$25", "start": 1.45}]
            else:
                out.append(w)
        s["words"] = out
json.dump(W, open("words.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print("words fixed")
