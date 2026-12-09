# Run AFTER engine.py writes words.json, then `touch voice.wav words.json` and run engine.py again (FIX-BRIEF step 3).
# Groq drops "is" in the sis bite ("My sister Hannah is my best friend." - he slurs "Hannah is"); the engine maps TEXT to word times
# BY POSITION, so a missing word puts "is my best friend." one word late. "is" sits at ~0.68 s (RMS after the 0.20 s in-point trim).
import json
W = json.load(open("words.json", encoding="utf-8"))
for s in W:
    if s["seg"] == "sis" and not any(w["word"].lower().strip(",.") == "is" for w in s["words"]):
        i = next(k for k, w in enumerate(s["words"]) if w["word"].lower().strip(",.") == "my" and k > 0)
        s["words"].insert(i, {"word": "is", "start": 0.68})
json.dump(W, open("words.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)
for s in W:
    if s["seg"] == "sis":
        print("sis", " ".join(w["word"] for w in s["words"]))
