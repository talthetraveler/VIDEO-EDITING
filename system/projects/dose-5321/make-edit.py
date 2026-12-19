# Tal 2026-12-19: Dose of Society style (formats/street-qa-dose.md), clip IMG_5321 - the American who moved to Israel at 23.
# Priorities in Tal's words: the person centred, the camera on him, clean audio. autoFrame centres the face; denoise auto.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from povlib import Pov
p = Pov("dose-2026-12-19"); p.dir = os.path.dirname(os.path.abspath(__file__))
B = p.B
beats = [
    # Tal 2026-12-19 notes on V1: open on "What's your favorite part of being a Jew?", then his answer, then straight into
    # "being open to speak with people from a variety of cultures ... it's the truth", end on "interact with people outside
    # of their group ... the better everything will be." Everything else is out.
    B("5321", "What's your favorite", "a Jew?", question=True),
    B("5321", "My favorite part", "United States."),
    B("5321", "Yeah, really just", "the community.", after=12),
    B("5321", "being open to", "the best way", after=103, a_out=110.08),   # he says "to ... to make": keep the clear first "to" (109.79-110.04), out in the silence (10 ms steps)
    B("5321", "make the world", "the truth.", after=111, a_in=111.39),    # the second "to" (111.28-111.38) is a faint mumble: in just before "make"
    B("5321", "But I think that the more", "will be.", after=123),
]
# Dose cuts on every pause inside an answer: split a beat wherever the speaker stops for > 0.7 s
def split(b):
    W = [w for w in p.words("5321") if b[1] - 0.05 <= w["start"] and w["end"] <= b[2] + 0.05]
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
beats[-1][2] = round(min(beats[-1][2] + 1.0, 131.6), 2)   # hold the smile, stop before her 'Thank you' (131.71)
beats[-1][6]["keepOut"] = True
p.write(beats, "", "DOSE_5321_RAW.mp4", name="edit.json",
        _brief="Tal 2026-12-19: Dose of Society style. One person, centred, clean audio, tight jump cuts, no music.",
        autoFrame=True, denoise="auto", captionStyle="dose", capSize=84, capY=0.62, maxZoom=1.12,
        fix={"don know": "don't know", "there no reward": "there's no reward", "where there is no risk": "where there's no risk", "where it easy": "where it's easy", "it not worth": "it's not worth", "where it difficult": "where it's difficult", "i've": "I've", "i think": "I think", "Make the world better": "make the world better"})
# povlib.write carries the POV karaoke/pill defaults; this format uses none of them
import json
_p = os.path.join(p.dir, "edit.json"); _d = json.load(open(_p, encoding="utf-8"))
for _k in ["karaokeCase", "karaokeItalic", "karaokeOutline", "karaokeWords", "capColor", "titleStyle", "titleSize", "titleY", "titleHold"]:
    _d.pop(_k, None)
json.dump(_d, open(_p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
