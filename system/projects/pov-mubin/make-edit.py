# Mubin Shaikh - "POV: Meeting a former jihadi in Israel". iCloud IMG_1884/1885, 19 Nov 2026.
#   python projects/pov-mubin/make-edit.py     -> edit.json (beats nocap) ; then build-edit + phrase-captions
# Look: formats/pov-walk-up.md section 0, look C (teachers reel) + the pastor reel's hook (the contradiction said first,
# then the walk-up) + the 123K reel's alternating ~1.17x punch on jump cuts.
# LEFT OUT ON PURPOSE: 1885 92-157 (who Muslims are killed by, 7 October, Hamas "not going to get victory" - political),
# 1885 161.9-199.4 (the grocery-store story quotes a slur), 1885 215-244 (Islam and minorities - long, preachy),
# 1885 272-292 ("if it bleeds it leads", "people who promote evil" - negative), Tal's staged setup lines (1884 16.9-29).
import json, os, sys
os.chdir(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ".."); from _pov_common import Spec, report, resolve_pops
S = Spec({"1884": "local-12e9452396c86ce3", "1885": "local-47f01c831bd67688"}); B = S.B
# framing follows the speaker (_pov_common.py): Tal wide, Mubin's lines pushed in on his face.
beats = [   # ~85 s
    B("1884", "Hi, Salamu", "From Canada."),                                                # the walk-up
    B("1885", "Wait, so what brought", "man?"),                                             # the turn
    B("1885", "It's a complicated", "supporter.", on="him"),
    B("1885", "I was a supporter", "enamored by them.", on="him"),                         # Pakistan, the Taliban
    B("1885", "Then 9-11 happened.", "Islamic studies", on="him"),
    # Tal 2026-11-26: "people don't know what the Sufis are, so take that one out" - keep the turn, drop the Jedi/Sith line
    B("1885", "So I spent two", "back to Canada."),                                         # walking: wide
    B("1884", "was recruited by", "look me up.", after=71, on="him"),                     # "came back to Canada" is just above
    B("1884", "You worked as an", "undercover operator.", after=77),
    B("1885", "And, you know, when you look", "good and bad everywhere.", after=82),   # the export shows TAL here: wide
    B("1885", "muslims and jews are", "my brother", after=157),                        # TAL on screen: wide
    B("1885", "And Jews, Christians,", "social media.", after=265, on="him"),
    B("1885", "Send a message to any", "watching this.", after=293),
    B("1885", "Shema Yisrael,", "Habibi.", after=296, on="him"),
    B("1885", "Assalamu alaikum.", "Habibi.", after=300),
]
# VERSION (Tal 2026-11-26: "one with the hook, one with just the approach"; his hook reference ends on HIS OWN
# question, unanswered, then hard-cuts to the walk-up - assets/references/pov-hook-ref-2026-11-26):
VERSION = sys.argv[1] if len(sys.argv) > 1 else "hook"      # hook | approach | pops (= hook + pictures and symbols)
POPS = VERSION == "pops"
if POPS:
    VERSION = "hook"
if VERSION == "hook":   # an earlier take of the same exchange, so the turn below is not a repeat
    beats[0:0] = [B("1884", "it starts with me", "support terrorism?", after=39, on="him")]   # held on his face, like the reference
cfg = {"_brief": "Tal 2026-11-26: edit his iCloud POV walk-ups in exactly the style of his three reference reels; title 'Meeting a ___ in Israel'.",
       "layout": "vertical", "snap": False, "autoFrame": False, "grade": False, "denoise": 10,
       "captionStyle": "karaoke", "karaokeCase": "spoken", "karaokeItalic": True, "karaokeOutline": True,
       "karaokeWords": 3, "capSize": 74, "capColor": [252, 254, 0], "capY": 0.623,
       "luts": {"local-12e9452396c86ce3": "../../assets-luts/iphone-hlg-hable-to-apple.cube", "local-47f01c831bd67688": "../../assets-luts/iphone-hlg-hable-to-apple.cube"},   # the parent session's single table (fitted on 3.5M pixel pairs, 15 clips): beat my per-clip ones on all 4 clips tested
       "captionFix": {"Mubeen": "Mubin", "Ikhar": "Echad", "Yaffa": "Jaffa", "canada": "Canada", "pakistan": "Pakistan", "india": "India", "taliban": "Taliban", "9-11": "9/11", "israel": "Israel", "jews": "Jews", "christians": "Christians",
                      "muslims": "Muslims", "haifa": "Haifa", "jerusalem": "Jerusalem"},
       "pops": [{"beat": "And, you know", "word": "media", "pill": "It's not what you see", "hold": 2.2, "replace": True}],
       "title": "POV: MEETING A FORMER\nJIHADI IN ISRAEL \U0001F1EE\U0001F1F1", "titleStyle": "pill", "titleSize": 46,
       "titleY": 260, "titleHold": 3.0,
       "out": f"POV_MUBIN_{VERSION.upper()}_RAW.mp4", "beats": beats}
sys.path.insert(0, "../../scripts"); from tidy_beats import tidy
cfg["beats"] = tidy(beats)
if POPS:   # Tal 2026-11-26: India / Pakistan flags, a picture of the Taliban, 9/11, undercover, Jewish star / cross / crescent
    A = "../_pov_assets/"
    cfg["pops"] = cfg.get("pops", []) + [
        {"beat": "I was a supporter", "word": "India", "icon": A + "flags-india-pakistan.png", "size": 640, "hold": 1.5},
        {"beat": "I was a supporter", "word": "Taliban.", "photo": A + "taliban-2021.png", "bw": False, "label": "THE TALIBAN",
         "credit": "Photo: VOA (public domain)", "hold": 2.4},
        {"beat": "Then 9-11 happened.", "word": "happened.", "photo": A + "wtc-911-b.jpg", "bw": False, "label": "SEPTEMBER 11, 2001",
         "credit": "Photo: Michael Foran / Wikimedia Commons (CC BY 2.0)", "hold": 2.4},
        {"beat": "was recruited by", "word": "undercover,", "lead": "he worked", "big": "UNDERCOVER", "size": 62, "hold": 1.8},
        {"beat": "And Jews, Christians,", "word": "Jews,", "icon": "✡️", "hold": 0.4},
        {"beat": "And Jews, Christians,", "word": "Christians,", "icon": "✝️", "hold": 0.5},
        {"beat": "And Jews, Christians,", "word": "Muslims,", "icon": "☪️", "hold": 1.2},
    ]
    cfg["out"] = "POV_MUBIN_POPS_RAW.mp4"
resolve_pops(cfg)
if VERSION == "hook":
    cfg["titleHold"] = round(cfg["beats"][0][2] - cfg["beats"][0][1], 2)
json.dump(cfg, open("edit.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
report(cfg)
