# Run after engine.py re-transcribes words.json (any story.py edit does), then run engine.py again (words.json is then kept).
# 1) j2 (CNN): Groq turbo dropped "holy place," and invented "This key opened it." after "door." (silence 81.77-82.68 in the source,
#    nothing is said there). Times below = whisper-large-v3 on the full CNN file + silencedetect, minus the bite's in-point 76.72.
# 2) The family names as typed in TEXT, so musicshape's "n4@Joudehs" / "n6@Nuseibehs" / "n8@Adeeb" anchors resolve
#    (Groq hears "Judahes", "Nusebes", "Adib"); and Wajeeh's name and "heritage" in w1 (Groq: "Wajid ... Nosebe").
import json
w = json.load(open("words.json", encoding="utf-8"))
seg = {s["seg"]: s for s in w}
J2 = [("This", 0.12), ("is", 0.16), ("the", 0.30), ("key", 0.46), ("to", 0.56), ("one", 0.72), ("of", 0.78), ("the", 0.90),
      ("holy", 0.98), ("place,", 1.18), ("holiest", 1.56), ("places", 1.88), ("in", 2.16), ("Christianity.", 2.40),
      ("And", 3.18), ("every", 3.32), ("morning,", 3.50), ("this", 3.96), ("key", 4.08), ("opens", 4.26), ("the", 4.58), ("door.", 4.76)]
seg["j2"]["words"] = [{"word": a, "start": b} for a, b in J2]
def setw(sg, i, word):          # by position: Groq spells the names differently on every pass
    if 0 <= i < len(seg[sg]["words"]) or -len(seg[sg]["words"]) <= i < 0:
        seg[sg]["words"][i]["word"] = word
setw("n4", -1, "Joudehs.")
setw("n6", 4, "Nuseibehs,")
setw("n8", 0, "Adeeb"); setw("n8", 1, "Joudeh")
if len(seg["w1"]["words"]) == 39:
    setw("w1", 3, "Wajeeh"); setw("w1", 5, "Nuseibeh,")
for x in seg["w1"]["words"]:
    if x["word"].lower().startswith(("herit", "inherit")):
        x["word"] = "heritage,"          # review 2026-12-06: whisper-large-v3 hears "goes from heritage" on the source AND the render; "goes from inherited" was not English
ws = seg["n7"]["words"]          # "lock." came back at 4.52, before "top" at 4.82
if ws[-1]["start"] < ws[-2]["start"]:
    ws[-1]["start"] = round(ws[-2]["start"] + 0.2, 3)
json.dump(w, open("words.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)
for s in w:
    print(s["seg"], len(s["words"]), " ".join(x["word"] for x in s["words"]))
