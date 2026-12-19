# Tal 2026-12-19: Dose of Society style (formats/street-qa-dose.md), clip IMG_5320 - the man who moved to Dublin; ends on the circumcision joke.
# Priorities in Tal's words: the person centred, the camera on him, clean audio. autoFrame centres the face; denoise auto.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from povlib import Pov
p = Pov("dose-2026-12-19"); p.dir = os.path.dirname(os.path.abspath(__file__))
B = p.B
beats = [
    B("5320", "What is the story", "your life?", question=True),
    B("5320", "Wow,", "meaningful one."),
    B("5320", "I think relocating", "changed my life."),
    B("5320", "I started a new career", "on life."),
    B("5320", "And what was the hardest", "over it?", after=32),
    B("5320", "Probably getting used", "one here."),
    B("5320", "But it was quite", "bubble here."),
    # Tal asked these three himself (110-130 Hz, not her ~235): picture = the guest listening, sound = room tone, words = a card
    ["local-c34284b396b15e13", 64.3, 66.6, None, "", None, {"audio": {"id": "local-c34284b396b15e13", "at": 2.8}, "card": "The hardest thing you've been through?"}],
    B("5320", "the fact that my dog", "previous dog."),
    ["local-c34284b396b15e13", 92.8, 94.6, None, "", None, {"audio": {"id": "local-c34284b396b15e13", "at": 43.85}, "card": "Your message to anyone going through a hard time?"}],
    B("5320", "Adopt a dog", "maybe,"),
    B("5320", "but seriously", "over time", after=98),
    B("5320", "the instinct of", "than everything", after=123),
    B("5320", "it helps you realize", "be better."),
    ["local-c34284b396b15e13", 145.3, 147.0, None, "", None, {"audio": {"id": "local-c34284b396b15e13", "at": 6.9}, "card": "Favorite part of being a Jew?"}],
    B("5320", "The circumcision", "obviously."),
]
# Dose cuts on every pause inside an answer: split a beat wherever the speaker stops for > 0.7 s
def split(b):
    W = [w for w in p.words("5320") if b[1] - 0.05 <= w["start"] and w["end"] <= b[2] + 0.05]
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
p.write(beats, "", "DOSE_5320_RAW.mp4", name="edit.json",
        _brief="Tal 2026-12-19: Dose of Society style. One person, centred, clean audio, tight jump cuts, no music.",
        autoFrame=True, denoise="auto", captionStyle="dose", capSize=84, capY=0.842, maxZoom=1.12,
        fix={})
# povlib.write carries the POV karaoke/pill defaults; this format uses none of them
import json
_p = os.path.join(p.dir, "edit.json"); _d = json.load(open(_p, encoding="utf-8"))
for _k in ["karaokeCase", "karaokeItalic", "karaokeOutline", "karaokeWords", "capColor", "titleStyle", "titleSize", "titleY", "titleHold"]:
    _d.pop(_k, None)
json.dump(_d, open(_p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
