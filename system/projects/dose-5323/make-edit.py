# Tal 2026-12-19: Dose of Society style (formats/street-qa-dose.md), clip IMG_5323 - the woman who moved from Russia three years ago.
# Priorities in Tal's words: the person centred, the camera on him, clean audio. autoFrame centres the face; denoise auto.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from povlib import Pov
p = Pov("dose-2026-12-19"); p.dir = os.path.dirname(os.path.abspath(__file__))
B = p.B
beats = [
    B("5323", "What's the hardest thing", "over it?", question=True),
    B("5323", "It's more moving", "from Russia."),
    B("5323", "It was very hard", "from nothing."),
    B("5323", "I'm Jewish,", "speak Hebrew.", after=12.5),
    B("5323", "And I still,", "speak Hebrew.", after=16),
    B("5323", "you need to make", "new people.", after=20),
    B("5323", "But you know,", "them all.", after=30),
    B("5323", "I think they will", "and hug."),
    # (Tal 2026-12-19: the hate question is out)
    B("5323", "And what's your favorite", "being Jewish?", after=41),
    B("5323", "Everything,", "love everything."),
]
# Dose cuts on every pause inside an answer: split a beat wherever the speaker stops for > 0.7 s
def split(b):
    W = [w for w in p.words("5323") if b[1] - 0.05 <= w["start"] and w["end"] <= b[2] + 0.05]
    out, cur = [], [W[0]]
    for a, z in zip(W, W[1:]):
        if z["start"] - a["end"] > 0.7:
            out.append(cur); cur = []
        cur.append(z)
    out.append(cur)
    k = 0                                # never leave a piece under 1.2 s (a flash): join it to the next one
    while k < len(out) - 1:
        if out[k][-1]["end"] - out[k][0]["start"] < 1.2:
            out[k:k + 2] = [out[k] + out[k + 1]]
        else:
            k += 1
    if len(out) > 1 and out[-1][-1]["end"] - out[-1][0]["start"] < 1.2:     # a short last piece joins the one before
        out[-2:] = [out[-2] + out[-1]]
    if len(out) == 1:
        return [b]
    return [[b[0], round(g[0]["start"], 2), round(g[-1]["end"], 2), b[3], " ".join(w["word"] for w in g), None, dict(b[6])] for g in out]
beats = [x for b in beats[:-1] for x in split(b)] + beats[-1:]
beats[-1][2] = round(beats[-1][2] + 1.0, 2)          # hold the smile ~1 s after the last word (the reference ends this way)
beats[-1][6]["keepOut"] = True
p.write(beats, "", "DOSE_5323_RAW.mp4", name="edit.json",
        _brief="Tal 2026-12-19: Dose of Society style. One person, centred, clean audio, tight jump cuts, no music.",
        autoFrame=True, denoise="auto", captionStyle="dose", capSize=84, capY=0.62, maxZoom=1.12,
        fix={"It's more moving": "It was moving"})   # Tal 2026-12-19: she says "It was moving to Israel" (Groq x6 agree)
# povlib.write carries the POV karaoke/pill defaults; this format uses none of them
import json
_p = os.path.join(p.dir, "edit.json"); _d = json.load(open(_p, encoding="utf-8"))
for _k in ["karaokeCase", "karaokeItalic", "karaokeOutline", "karaokeWords", "capColor", "titleStyle", "titleSize", "titleY", "titleHold"]:
    _d.pop(_k, None)
json.dump(_d, open(_p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
