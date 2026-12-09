# fix_words.py - run after engine.py re-transcribes (any story.py edit rebuilds voice.wav -> new words.json), then touch voice.wav
# and run engine.py again. Groq hears Fatima's "cover it" (f3) as ONE token "covered"; engine maps caption words to tokens by
# position, so "reasons." would lose its time (Buffett V2 lesson).
import json
d = json.load(open("words.json", encoding="utf-8"))
for s in d:
    if s["seg"] == "f3":
        ws = s["words"]
        for k, w in enumerate(ws):
            if w["word"].lower().startswith("covered"):
                nxt = ws[k + 1]["start"] if k + 1 < len(ws) else w["start"] + 0.3
                ws[k:k + 1] = [{"word": "cover", "start": w["start"]}, {"word": "it", "start": round((w["start"] + nxt) / 2, 3)}]
                print("f3: split", w["word"])
                break
json.dump(d, open("words.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)
