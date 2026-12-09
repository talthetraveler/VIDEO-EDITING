# fixwords.py (run after any engine pass that re-transcribed): Groq drops the first word "China:" of n8 (the TTS says it, 0.04-0.44 s,
# RMS -11 dB, then a 0.2 s pause before "Jews" at 0.68). Without it every n8 caption would sit one word early.
import json
W = json.load(open("words.json", encoding="utf-8"))
for s in W:
    if s["seg"] == "n8" and s["words"] and s["words"][0]["word"].lower().strip(",.:") != "china":
        s["words"] = [{"word": w, "start": t} for w, t in [("China:", 0.04), ("Jews", 0.68), ("built", 1.02), ("a", 1.20), ("synagogue", 1.40),
                                                         ("in", 1.66), ("Kaifeng", 1.94), ("in", 2.38), ("1163.", 2.60)]]
        print("fixwords: n8 'China:' restored")
json.dump(W, open("words.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)
