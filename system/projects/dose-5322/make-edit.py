# Tal 2026-12-19: Dose of Society style (formats/street-qa-dose.md), clip IMG_5322 - the music producer (Infected Mushroom changed his life).
# Priorities in Tal's words: the person centred, the camera on him, clean audio. autoFrame centres the face; denoise auto.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from povlib import Pov
p = Pov("dose-2026-12-19"); p.dir = os.path.dirname(os.path.abspath(__file__))
B = p.B
beats = [
    B("5322", "What's the experience", "your life?", after=8, question=True),
    B("5322", "When I first heard", "my life."),
    B("5322", "I knew in my heart", "music producer."),
    B("5322", "And what's your favorite", "making music?", after=30.5),
    B("5322", "Is that I can see", "my sound."),
    B("5322", "And what inspires", "you?", after=40),
    B("5322", "The", "beach.", after=42.5),
    B("5322", "What makes you happy?", "happy?", after=45.5),
    B("5322", "To see", "people dance.", after=47),
]
# Dose cuts on every pause inside an answer: split a beat wherever the speaker stops for > 0.7 s
def split(b):
    W = [w for w in p.words("5322") if b[1] - 0.05 <= w["start"] and w["end"] <= b[2] + 0.05]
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
p.write(beats, "", "DOSE_5322_RAW.mp4", name="edit.json",
        _brief="Tal 2026-12-19: Dose of Society style. One person, centred, clean audio, tight jump cuts, no music.",
        autoFrame=True, denoise="auto", captionStyle="dose", capSize=84, capY=0.74, maxZoom=1.12,
        fix={'a radical fantasy': 'Radical Fantasy'})
# povlib.write carries the POV karaoke/pill defaults; this format uses none of them
import json
_p = os.path.join(p.dir, "edit.json"); _d = json.load(open(_p, encoding="utf-8"))
for _k in ["karaokeCase", "karaokeItalic", "karaokeOutline", "karaokeWords", "capColor", "titleStyle", "titleSize", "titleY", "titleHold"]:
    _d.pop(_k, None)
json.dump(_d, open(_p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
