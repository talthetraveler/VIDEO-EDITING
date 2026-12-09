# words.json hand fix (run after ANY engine re-run that re-transcribes, then touch voice.wav and run engine.py again):
# Groq (turbo and large-v3) drops "I revolutionized" at the start of Ruth's c0 bite. Times from the full-context Groq pass over the
# CBS source (tx/eye.json: revolutionized 580.52, breast 581.66, business 581.92) and a 40 ms RMS read of vo/c0.wav (voice from 0.12,
# dips at 1.22, 1.38, 1.68), c0 starting at 580.24.
import json
W = json.load(open("words.json", encoding="utf-8"))
for s in W:
    if s["seg"] == "c0":
        s["words"] = [{"word": "I", "start": 0.12}, {"word": "revolutionized", "start": 0.28}, {"word": "the", "start": 1.24},
                      {"word": "breast", "start": 1.40}, {"word": "business.", "start": 1.70}]
json.dump(W, open("words.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print("c0 words fixed")
