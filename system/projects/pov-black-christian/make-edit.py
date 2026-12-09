# Antonio, a Black Christian basketball player - "POV: Meeting a Black Christian in Israel". iCloud IMG_1207-1216, 31 Oct.
#   python projects/pov-black-christian/make-edit.py   -> edit.json (beats nocap) ; then build-edit + phrase-captions
# Look: formats/pov-walk-up.md section 0 look C + section 0b (his 505K reel): the identity question inside the walk-up
# in the first seconds, ONE yellow myth card on the media line, 55-80 s, end warm.
# Takes: 1211 is the clean walk-up (1207/1209 are earlier tries of the same opening).
# LEFT OUT: 1211 38-43 "I'm not recording right now, so be natural" (setup), 1211 147-163 + 1214 0-14 (he doesn't know
# the word antisemitism - funny but reads as a gotcha), 1214 14-51 (the message answer wanders), Sweden/Europe comparison.
import json, os, sys
os.chdir(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ".."); from _pov_common import Spec, report, resolve_pops
S = Spec({"1207": "local-532c51c8e1bf618e", "1209": "local-7e5672eee2bd2f2b", "1211": "local-9f59cdd6f4699e82",
          "1214": "local-bd836dc28f82296e", "1216": "local-a526bce4331f7993"}); B = S.B
# framing follows the speaker (_pov_common.py): Tal wide, Antonio pushed in on his face.
beats = [   # ~73 s
    B("1211", "Hey, excuse me.", "in Israel?"),                                          # walk-up + identity, 0-4 s
    B("1211", "Yeah, bro, I am.", "asking that?", on="him"),
    B("1211", "Because on the media,", "in Israel.", after=6),                          # the myth -> yellow card
    B("1211", "Well, I play", "no bad remarks.", on="him"),
    B("1211", "Wow, bro. Nice", "Yeah, yeah."),
    B("1211", "what really surprised you", "the most", after=55),
    B("1211", "tell me how nice", "very welcoming", after=58, on="him"),
    B("1211", "you gotta come put foot", "own perspective", after=88, on="him"),
    B("1216", "I had my family", "bit of that.", on="deep"),                             # the twist
    B("1216", "Wait, so you grew", "a Jewish?"),
    B("1216", "Not adopted,", "their home.", on="him"),
    B("1211", "Yeah, when you actually go", "you're from.", after=133),
    B("1211", "You just got to", "back to you.", after=140, on="him"),
    B("1214", "dude i'm so happy", "good time", after=61),
    B("1214", "no i appreciate", "here too", after=64),   # 1214 is stored sideways: rotated below, so no measured push
]
cfg = {"_brief": "Tal 2026-11-26: edit his iCloud POV walk-ups in exactly the style of his reference reels; title 'Meeting a ___ in Israel'.",
       "layout": "vertical", "snap": False, "autoFrame": False, "grade": False, "denoise": 10,
       "captionStyle": "karaoke", "karaokeCase": "spoken", "karaokeItalic": True, "karaokeOutline": True,
       "karaokeWords": 3, "capSize": 74, "capColor": [252, 254, 0], "capY": 0.623,
       "luts": {v: "../../assets-luts/iphone-hlg-hable-to-apple.cube" for v in S.ID.values()},   # the parent session's single table (fitted on 3.5M pixel pairs, 15 clips): beat my per-clip ones on all 4 clips tested
       "captionFix": {"israel": "Israel", "jewish": "Jewish", "florida": "Florida"},
       "pops": [   # Tal 2026-11-27: the card only pops in - and the things he names get their symbol
           {"beat": "Because on the media", "word": "media", "pill": "It's not what you see", "hold": 1.4, "replace": True},
           {"beat": "Hey, excuse me.", "word": "cross", "icon": "✝️", "hold": 1.2},
           {"beat": "I had my family", "word": "Jewish.", "icon": "✡️", "hold": 1.2}],
       "title": "POV: MEETING A BLACK CHRISTIAN ✝️\nIN ISRAEL \U0001F1EE\U0001F1F1", "titleStyle": "pill", "titleSize": 46,
       "titleY": 260, "titleHold": 3.0,
       "out": "POV_BLACK_CHRISTIAN_V1_RAW.mp4", "beats": beats}
sys.path.insert(0, "../../scripts"); from tidy_beats import tidy
cfg["beats"] = tidy(beats)
for b in cfg["beats"]:          # IMG_1214 is stored 1920x1080 with his head pointing RIGHT: 90 deg counter-clockwise
    if b[0] == S.ID["1214"]:
        b[5] = 2
resolve_pops(cfg)
json.dump(cfg, open("edit.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
report(cfg)
