# Make words.json tokens line up with the caption words in story.TEXT (engine maps caption words to tokens BY POSITION):
#   n1: Groq hears the name "Yu Aw" as one token ("UAOW" / "You Are Wabu") -> two tokens "Yu" + "Aw,"
#   n2: "a thousand" (two tokens) -> "1,000" (the caption's one token)
# Idempotent; run after every engine run that rewrote words.json, then run the engine again.
import json
W = json.load(open("words.json", encoding="utf-8"))
for s in W:
    ws = s["words"]
    if s["seg"] == "n1" and not any(w["word"] == "Yu" for w in ws):
        i = next(k for k, w in enumerate(ws) if w["word"].lower() == "is") + 1
        j = next(k for k, w in enumerate(ws) if w["word"].lower() == "in")
        a, b = ws[i]["start"], ws[j]["start"]
        ws[i:j] = [{"word": "Yu", "start": a}, {"word": "Aw,", "start": round(a + (b - a) * 0.45, 3)}]
    if s["seg"] == "n2":
        for k in range(len(ws) - 1):
            if ws[k]["word"].lower() == "a" and ws[k + 1]["word"].lower().startswith("thousand"):
                ws[k:k + 2] = [{"word": "1,000", "start": ws[k]["start"]}]
                break
json.dump(W, open("words.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)
for s in W:
    if s["seg"] in ("n1", "n2"):
        print(s["seg"], " ".join(f"{w['word']}@{w['start']}" for w in s["words"]))
