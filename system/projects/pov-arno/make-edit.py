# Arno Michaelis - "POV: Meeting a former neo-Nazi in Israel". iCloud IMG_1875/1876/1881/1883, 19 Nov 2026.
#   python projects/pov-arno/make-edit.py      -> edit.json (beats nocap) ; then build-edit + phrase-captions
# Look: formats/pov-walk-up.md section 0 - default look C (teachers reel: boxed CAPS title, lowercase italic karaoke,
# pure-yellow spoken word) + the hook of the pastor reel (his own "Wait, you're a ___?" line, then the walk-up) +
# the 123K reel's alternating ~1.17x punch on jump cuts inside one take.
# LEFT OUT ON PURPOSE: the staged setup lines (1875 26.6-33.7, 1876 41-57), "it blew through all my bullshit" (profanity),
# 1876 "I tried to kill myself twice" (nothing negative), the Parents-for-Peace hotline detail (length),
# 1881 "miserable and angry and hateful and violent" (negative), 1883's social-media middle (length).
# Cut to ~75 s 2026-11-26 after the 505K / 123K reels (55 / 78 s): also out - "what is life like being a neo-Nazi"
# (the hate described), 1881 (friends Jewish/Black/gay; followed the Jewish example), 1883 first time in Israel.
# No Arabic line: he speaks English and the story is not about Arabs/Muslims (look C's Arabic is "sometimes").
import json, os, re, sys
os.chdir(os.path.dirname(os.path.abspath(__file__)))
T = "../_frameio/cache/transcripts/"
ID = {"1875": "local-f8012e15fb6948af", "1876": "local-bb6f2ed616f1caa2",
      "1881": "local-7c7807ecb356d2ab", "1883": "local-61e40cc5063d1809"}
norm = lambda s: re.sub(r"[^a-z0-9']", "", s.lower())
_W = {}
def words(c):
    if c not in _W:
        d = json.load(open(T + ID[c] + ".json", encoding="utf-8"))
        assert d.get("aligned"), f"{c} not WhisperX-aligned"
        _W[c] = [w for w in d["words"] if norm(w["word"])]
    return _W[c]
def find(W, phrase, after):
    p = [norm(x) for x in phrase.split()]
    for i in range(len(W) - len(p) + 1):
        if W[i]["start"] >= after - 0.05 and all(norm(W[i + k]["word"]) == p[k] for k in range(len(p))):
            return i
    raise SystemExit(f"not found after {after}: {phrase!r}")
# Tal 2026-11-26 on this edit: "When Arno is speaking, then the camera needs to move to him ... or zoom in on him."
# So the framing follows the SPEAKER: Tal's lines stay wide (the POV), Arno's answers push in on HIS FACE - measured
# per beat with face-eyes.py (cached in faces.json), never a guessed centre. A long answer pushes slowly
# (1.15 -> 1.30), a short one is a static 1.22 punch; the emotional reveal goes deeper.
import subprocess
FACES = json.load(open("faces.json", encoding="utf-8")) if os.path.exists("faces.json") else {}
SRCF = json.load(open("../_frameio/cache/local-sources.json", encoding="utf-8"))
def face(cid, a, z):
    k = f"{cid}:{a:.2f}-{z:.2f}"
    if k not in FACES:
        src = SRCF[cid]["path"] if isinstance(SRCF[cid], dict) else SRCF[cid]
        r = subprocess.run(["python", "../../scripts/face-eyes.py", src, str(a), str(z), "5"], capture_output=True, text=True)
        try:
            FACES[k] = json.loads(r.stdout.strip().splitlines()[-1])
        except Exception:
            FACES[k] = {"found": 0}
        json.dump(FACES, open("faces.json", "w", encoding="utf-8"), indent=1)
    return FACES[k]
def B(c, first, last, after=0.0, on=None, **opt):
    """on="him": Arno speaks -> push in on his face. on=None: Tal speaks -> the wide POV."""
    W = words(c); i = find(W, first, after); j = find(W, last, W[i]["start"]) + len(last.split()) - 1
    a, z = round(W[i]["start"], 2), round(W[j]["end"], 2)
    o = {"nocap": True, **opt}
    if on:
        f = face(ID[c], a, z)
        if f.get("found", 0) >= 2:
            zz = {"deep": [1.22, 1.38], "slow": [1.15, 1.30]}.get(on, [1.22, 1.22]) if on != "him" else (
                [1.15, 1.30] if z - a > 5 else [1.22, 1.22])
            if on == "deep": zz = [1.22, 1.38]
            o.update({"z": zz, "manual": True, "x": round(f["cx"], 3), "y": round(min(0.8, f["eyeY"] + 0.12), 3)})
        else:
            print(f"  !! no face found for {c} {a}-{z}: left wide")
    return [ID[c], a, z, 0.5, " ".join(w["word"] for w in W[i:j + 1]), None, o]

beats = [   # ~75 s; every Tal line wide, every Arno line on his face. Parents for Peace is NOT in it (Tal 2026-11-26).
    B("1875", "Hey, man, excuse", "Milwaukee, Wisconsin."),                           # the walk-up (answer < 1.2 s: one wide shot)
    B("1875", "so what are you doing in israel", "israel", after=31),                 # the turn
    B("1875", "i'm actually a former", "neo-nazi", after=34, on="him"),
    B("1875", "you're a former", "neo-nazi", after=36.5),
    B("1875", "do you mind if i walk", "yeah absolutely", after=52),
    # the 360 export looks at TAL until ~63.5 s, then swings to Arno: wide while it shows Tal, push once it is on Arno
    B("1875", "when i was 16 years old i was", "people yeah", after=56),
    B("1875", "and nothing shocks", "like a swastika", after=64, on="him"),
    B("1875", "Wait, so you hated", "Absolutely."),                                   # (answer < 1.2 s: one wide shot)
    B("1875", "it was the light", "neo-nazi movement", after=99, on="him"),
    B("1875", "Tell me how did", "man?"),
    B("1875", "I had a boss", "swastika to work", on="him"),
    B("1875", "He was a Jewish", "blew my mind.", on="deep"),                       # the reveal: deeper
    B("1875", "Man, kindness is", "than hate."),                                      # Tal
    B("1875", "His kindness changed", "neo-Nazi groups.", on="him"),
    B("1883", "i'm madly in love", "come back", after=19, on="him"),
    B("1883", "yo welcome home", "man", after=23.5),
    B("1883", "hate is addictive", "much stronger"),          # the export shows TAL for the whole line: no push on his face
    B("1883", "i love that man", "let's go", after=54),
]
# VERSION (Tal 2026-11-26: "make both versions: one with the hook, one with just the approach"):
#   python make-edit.py hook      -> his hook reference (assets/references/pov-hook-ref-2026-11-26): Tal's own question,
#                                   UNANSWERED, over the stranger's face, ~5-7 s, title on screen for the hook only,
#                                   then a hard cut to the walk-up from behind
#   python make-edit.py approach  -> straight on the walk-up
VERSION = sys.argv[1] if len(sys.argv) > 1 else "hook"
if VERSION == "hook":
    # starts on "you used to be..." - "Wait, so" was followed by ~1 s of nothing (Tal 2026-11-26: "it starts on 2 seconds")
    beats.insert(0, B("1881", "you used to be", "are gay?", on="him"))   # the question only - the answer is the video
cfg = {"_brief": "Tal 2026-11-26: edit his iCloud POV walk-ups in exactly the style of his three reference reels; title 'Meeting a ___ in Israel'.",
       "layout": "vertical", "snap": False, "autoFrame": False, "grade": False, "denoise": 10,
       "captionStyle": "karaoke", "karaokeCase": "spoken", "karaokeItalic": True, "karaokeOutline": True,
       "karaokeWords": 3, "capSize": 74, "capColor": [252, 254, 0], "capY": 0.623,
       "luts": {v: "../../assets-luts/iphone-hlg-hable-to-apple.cube" for v in ID.values()},   # the parent session's single table (fitted on 3.5M pixel pairs, 15 clips): beat my per-clip ones on all 4 clips tested
       "captionFix": {"helped get other kids": "help get other kids", "neo-nazi": "neo-Nazi", "israel": "Israel",
                      "milwaukee": "Milwaukee", "wisconsin": "Wisconsin",
                      "jews": "Jews", "jewish": "Jewish"},
       "title": "POV: MEETING A FORMER\nNEO-NAZI IN ISRAEL \U0001F1EE\U0001F1F1", "titleStyle": "pill", "titleSize": 46,
       "titleY": 260, "titleHold": 3.0,
       "_version": VERSION,
       "out": f"POV_ARNO_{VERSION.upper()}_RAW.mp4", "beats": beats}
sys.path.insert(0, "../../scripts"); from tidy_beats import tidy
cfg["beats"] = tidy(beats)
if VERSION == "hook":     # the title stays up for the hook only, like his reference
    cfg["titleHold"] = round(cfg["beats"][0][2] - cfg["beats"][0][1], 2)
json.dump(cfg, open("edit.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
tot = sum(b[2] - b[1] for b in cfg["beats"])
for b in cfg["beats"]:
    print(f"{b[0][-6:]} {b[1]:7.2f}-{b[2]:7.2f} {b[2]-b[1]:5.1f}s {('P%.2f' % b[6]['z'][1]) if b[6].get('z') else '     '} {b[4][:80]}")
print(f"{len(beats)} beats, {tot:.1f} s")
