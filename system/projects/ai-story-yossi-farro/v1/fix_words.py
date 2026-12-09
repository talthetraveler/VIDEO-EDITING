# Run AFTER engine.py writes words.json, then run engine.py again (it keeps words.json while voice.wav is newer than story.py).
# Groq splits "tefillin" into "to fill in" / "the film" and hears Larry's "figure" as "big one": the engine maps caption words to
# word times BY POSITION, so every split token pushes the rest of a segment's captions late (Buffett V2, LESSONS 2026-12-05).
import json, re
W = json.load(open("words.json", encoding="utf-8"))


def merge(ws, seq, new):
    out, i = [], 0
    low = [re.sub(r"[^a-z0-9']", "", w["word"].lower()) for w in ws]
    while i < len(ws):
        if low[i:i + len(seq)] == seq:
            out.append({"word": new, "start": ws[i]["start"]}); i += len(seq)
        else:
            out.append(ws[i]); i += 1
    return out


for s in W:
    ws = s["words"]
    ws = merge(ws, ["to", "fill", "in"], "tefillin")
    ws = merge(ws, ["raps"], "wraps")
    ws = merge(ws, ["rapping"], "wrapping")
    if s["seg"] == "w1":          # "... it's a wrap to fill in" = "... to wrap tefillin" (merged to "it's a wrap tefillin" above)
        k = max(i for i, w in enumerate(ws) if w["word"].lower().startswith("it's"))
        t0 = ws[k]["start"]
        ws = ws[:k] + [{"word": "to", "start": t0}, {"word": "wrap", "start": ws[k + 2]["start"]}, {"word": "tefillin.", "start": ws[k + 3]["start"]}]
    if s["seg"] == "s2":          # Groq: "I've done so and then now over 100 times" for "I've done tefillin with him now over a hundred times"
        ws = [{"word": w, "start": t} for w, t in [("I've", 0.10), ("done", 0.30), ("tefillin", 0.40), ("with", 0.62), ("him", 0.70), ("now", 0.78),
                                                    ("over", 0.92), ("a", 1.12), ("hundred", 1.16), ("times.", 1.38)]]
    if s["seg"] == "l1":
        ws = merge(ws, ["big", "one"], "figure.")
    if s["seg"] == "n11":
        out = []
        for w in ws:
            if w["word"].startswith("6,000"):
                out += [{"word": "six", "start": w["start"]}, {"word": "thousand", "start": round(w["start"] + 0.2, 3)}]
            else:
                out.append(w)
        ws = out
    s["words"] = ws
json.dump(W, open("words.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)
for s in W:
    print(s["seg"], len(s["words"]), " ".join(w["word"] for w in s["words"]))
