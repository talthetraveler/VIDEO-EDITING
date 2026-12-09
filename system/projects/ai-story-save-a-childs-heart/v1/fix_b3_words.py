# Re-apply after any engine run that re-made words.json (it does so whenever story.py or vo/*.wav is newer than voice.wav).
# b3 is Dr. Abu Jarad in ARABIC; Groq turbo heard nonsense ("ammi ammi ammi"), so the caption timing would bunch up.
# Timings below are from whisper-large-v3 on the source clip (406.08 s = 0): ana 0.14 / colleagues 0.24-1.6 / huna 1.68 /
# ikhwani ("my brothers") 2.04 / na'mal ("we work") 3.28 / ka-majmu'a ("as a group") 5.62, one entry per word of the ENGLISH
# caption (ISRAEL21c's translation), so engine.py's word-count mapping lands each phrase on the Arabic word that carries it.
# Usage: python fix_b3_words.py && PYTHONUTF8=1 python ../../ai-story-kit/engine.py
import json
B3 = [("Me", 0.14), ("and", 0.2), ("my", 0.24), ("colleague", 0.5), ("doctors", 0.76), ("here", 1.68), ("are", 1.85), ("brothers,", 2.04), ("working", 3.28), ("as", 5.4), ("a", 5.5), ("team.", 5.62)]
w = json.load(open("words.json", encoding="utf-8"))
for seg in w:
    if seg["seg"] == "b3":
        seg["words"] = [{"word": a, "start": t} for a, t in B3]
json.dump(w, open("words.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print("b3 words set")
