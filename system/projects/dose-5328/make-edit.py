# Tal 2026-12-19: Dose of Society style (formats/street-qa-dose.md), clip IMG_5328 - the Russian musician, 3 days in Israel.
# Priorities in Tal's words: the person centred, the camera on him, clean audio. autoFrame centres the face; denoise auto.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from povlib import Pov
p = Pov("dose-2026-12-19"); p.dir = os.path.dirname(os.path.abspath(__file__))
B = p.B
beats = [
    B("5328", "What's the experience", "your life?", question=True),
    # Tal 2026-12-19 notes on V1: cut after "...in Moscow for my family", drop the father / creator / big-labels part
    # (film 6.6-28.5 s), resume on the stepfather line
    B("5328", "I was born in Moscow", "live in Moscow"),   # Tal 2026-12-19 V2 notes: cut after "...all my life I live in Moscow"
    B("5328", "two months ago", "out of the house.", after=34),
    B("5328", "He told me", "go to bad job.", after=37),
    B("5328", "And I fight with", "my stepfather."),
    B("5328", "I live outside", "streets in Moscow."),
    B("5328", "And one day", "in Israel", after=56),
    B("5328", "And right now", "Adash.", after=95),
    B("5328", "I don't have a job", "from zero.", after=99, a_out=109.68),   # the real "zero" sounds 109.06-109.56 (whisper put it at 108.6): 109.20 cut it off
    B("5328", "Started from", "we're here."),
]
# Dose cuts on every pause inside an answer: split a beat wherever the speaker stops for > 0.7 s
def split(b):
    W = [w for w in p.words("5328") if b[1] - 0.05 <= w["start"] and w["end"] <= b[2] + 0.05]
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
    return [[b[0], round(g[0]["start"], 2), b[2] if (k == len(out) - 1 and b[6].get("keepOut")) else round(g[-1]["end"], 2), b[3],
             " ".join(w["word"] for w in g), None, dict(b[6], keepOut=(k == len(out) - 1 and b[6].get("keepOut", False)))] for k, g in enumerate(out)]
beats = [x for b in beats[:-1] for x in split(b)] + beats[-1:]
beats[-1][2] = round(min(beats[-1][2] + 1.0, 111.95), 2)   # ends on "now we're here."; his "Yeah." starts 112.00          # hold the smile ~1 s after the last word (the reference ends this way)
beats[-1][6]["keepOut"] = True
p.write(beats, "", "DOSE_5328_RAW.mp4", name="edit.json",
        _brief="Tal 2026-12-19: Dose of Society style. One person, centred, clean audio, tight jump cuts, no music.",
        autoFrame=True, denoise="auto", captionStyle="dose", capSize=84, capY=0.62, maxZoom=1.12,
        fix={"I'm Israel.": "I'm in Israel.", "Alekh Adash": "Oleh Hadash", "alekh adash": "Oleh Hadash",
             # Tal 2026-12-19: "for my family"; "go to do job, not bad job"; repatriation explained in brackets
             "from family.": "for my family.", "bad job": "do job",
             "repatriation system": "repatriation (aliyah).",
             "I I in Israel": "I'm in Israel",
             # captions map 1:1 onto spoken words, so the bracket takes the place of "system" (he pauses there; it shows on the next caption)
             "two months ago": "Two months ago"})
# povlib.write carries the POV karaoke/pill defaults; this format uses none of them
import json
_p = os.path.join(p.dir, "edit.json"); _d = json.load(open(_p, encoding="utf-8"))
for _k in ["karaokeCase", "karaokeItalic", "karaokeOutline", "karaokeWords", "capColor", "titleStyle", "titleSize", "titleY", "titleHold"]:
    _d.pop(_k, None)
json.dump(_d, open(_p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
