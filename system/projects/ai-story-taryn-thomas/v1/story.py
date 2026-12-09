# Taryn Thomas - AI explainer (person journey), V1, 2026-12-05. Tal: "please Taryn Thomas ... explain ... maybe a good hook: this
# woman used to be at Free Palestine protests, and now advocates for the Jewish people" + "she used to be a pro-Palestine activist and
# now went to be a Black-Jewish activist at Stanford University". Sources: Fox News video 6409287659112 (America Reports, 2026-12-04),
# CBN News YouTube -Eze-K7DT0o (2026-07-15). Research + fact ledger: A:/CLAUDE WORK/taryn/RESEARCH.md, script.md here.
# Her own words carry her story (tal-scriptwriting rule 17): the narrator only bridges; every quote is her real on-camera audio.
# Avoided on purpose (Tal's tone rules): Palestinian flags (CBN + Fox B-roll is full of them - never used), Oct 7 attack footage and
# body bags (CBN 0:50-0:54, 2:56-3:08), the graffiti quotes, the Fox lines about "tropes"/"future soldiers", the "cult" framing,
# the Mamdani / Bowen Yang posts. No source says she is Jewish (the Nova invitation was for "non-Jewish students") - so the hook says
# she speaks up FOR the Jewish people, not that she is Jewish.
T = "A:/CLAUDE WORK/taryn/"
CBN = T + "src/yt_-Eze-K7DT0o.mp4"              # CBN News, Julie Stahl, Jerusalem Dateline, 2026-07-15 (1080p)
FOX = T + "ig/Dgij0_nyfD_.mp4"                   # Fox News America Reports, 2026-12-04 (98 s cut from @americarpts, 720p)
LOUIS = T + "ig/DgI3yjBub9Q.mp4"                 # Maccabee Task Force reel, Taryn on Louis Armstrong (1080x1920)
MTF = T + "ig/Df-a5ostdqE.mp4"                   # Maccabee Task Force reel, her face shots only (its words are not used)
_BLN = [0]
def BL(y0, h, extra=""):          # blur a burned-in caption strip (y0, h as fractions of height)
    _BLN[0] += 1; n = _BLN[0]
    s = f"split[a{n}][b{n}];[b{n}]crop=iw:ih*{h}:0:ih*{y0},gblur=sigma=22:steps=2[c{n}];[a{n}][c{n}]overlay=0:main_h*{y0}"
    return (extra + "," + s) if extra else s
PREP_VF = "scale='if(gt(iw,ih),-2,1080)':'if(gt(iw,ih),1080,-2)',setsar=1"          # landscape -> 1080 tall, portrait -> 1080 wide
LOOK = "deploy"
NO_GLOW = True
CAPLOOK = "rolefont"          # UPDATE 2 (Tal, 2026-12-05 evening): FOUNDED's caption line, words hard on their onset
CAPBLUR = False
GRADE = True
IMPACTS = True
# GOLD removed 2026-12-05 (yellow cards)
VOICE = "JBFqnCBsd6RMkjVDRZzb"      # George
SPEED = 1.1
PACE = (45, 60)
SNAPCUTS = True
L = [("h1", "This Stanford student used to be a pro-Palestine activist."),
     ("h2", "Now she speaks up for the Jewish people."),
     ("n1", "Meet Taryn Thomas. At sixteen, she saw Palestinian flags at Black Lives Matter protests, and joined the cause."),
     ("n2", "After October seventh, she joined the sit-in at Stanford."),
     ("n4", "In October 2024, an email invited her to an exhibit about the Nova music festival, in Los Angeles."),
     ("n5", "Then she spent ten days in Israel."),
     ("n6", "A Druze family in the Golan hosted her group for lunch. At a Shabbat dinner, she sat by an empty chair for the hostages."),
     ("n7", "Today, she's a Stanford senior, and an ambassador for the Maccabee Task Force.")]          # FIX 2026-12-06: her ToI/JPost bios say "ambassador" (spokesperson was MTF IG only); n8 (Louis Armstrong) cut
ON = {"q1": (CBN, [(210.28, 213.60)], (210.28, 213.60)),          # "Over the two years I was protesting, I never spoken to an Israeli." (picture = CBN B-roll, unused: her photos go over it)
      "q3": (CBN, [(145.00, 149.30)], (145.00, 149.30)),          # "I'm still very pro-Palestine, I rolled my eyes and I almost deleted the email."
      "q4": (CBN, [(159.85, 164.80)], (159.85, 164.80)),          # "And I mainly wanted to go see like the Zionist propaganda." (wide)
      "q4b": (CBN, [(165.25, 168.05)], (165.25, 168.05)),         # "And so I went" (wide; the 0.9 s pause after it is cut, picture stays in sync)
      "q4c": (CBN, [(168.71, 173.90)], (168.71, 173.90)),         # "and I didn't find any. I found phones and half-written messages." (close-up from 168.70)
      "q5": (LOUIS, [(62.12, 65.86)], (62.12, 65.86), BL(0.62, 0.12)),          # "Imagine what we could build if Black and Jewish communities invested in each other like that again." (next word "The" at 65.90)
      "q6": (CBN, [(268.58, 274.45)], (268.58, 274.45))}          # "It wasn't a debate. It wasn't an argument. It was instead listening to people's perspectives and their stories."
BITELANG = {}
CLIPS = {"aerial": (CBN, 42.95, 46.5, 1.0),                 # Stanford campus aerial (CBN B-roll)
         "phone": (CBN, 29.7, 32.1, 1.0),                  # phone, Instagram feed (CBN B-roll)
         "jlmst": (CBN, 247.45, 249.9, 1.0),                # Jerusalem street (CBN B-roll)
         "cbncu": (CBN, 115.0, 119.0, 1.0),                # Taryn close-up (CBN)
         "cbnwide": (CBN, 0.2, 4.6, 1.0),                  # Taryn + Julie Stahl, wide (CBN)
         "foxlive": (FOX, 18.0, 30.0, 1.0, "crop=940:466:30:64"),           # Fox split screen: her live + her Jerusalem selfie
         "foxnova": (FOX, 80.0, 90.0, 1.0, "crop=845:406:395:64"),          # her photo at the Nova memorial site, Re'im (shown by Fox)
         "louisboy": (LOUIS, 6.75, 14.6, 1.0, BL(0.62, 0.12)),             # MTF reel: illustration, a boy in New Orleans, 1907
         "louisfeed": (LOUIS, 22.4, 25.9, 1.0, BL(0.62, 0.12)),           # MTF reel: illustration, Mrs. Karnofsky feeds him dinner
         "louisstar": (LOUIS, 44.55, 49.45, 1.0, BL(0.62, 0.12)),           # MTF reel: illustration, Louis with a Star of David
         "louisarch": (LOUIS, 53.2, 57.7, 1.0, BL(0.62, 0.12)),           # MTF reel: archive, Louis on the trumpet
         "mtfface": (MTF, 54.0, 57.8, 1.0, BL(0.57, 0.12))}               # MTF reel: Taryn to camera (silent B-roll)
GENSTYLE = "Cinematic documentary photograph, 35mm film, natural light, shallow depth of field, realistic, vertical frame, no text, no logos, no flags. "
GEN = {"jar": "a clear donation jar full of dollar bills on a folding table at an outdoor university booth, sunny day, shallow depth of field, no people, no text, no flags",
       "email": "close-up of a laptop screen at night in a college dorm room, an email inbox glowing, all text blurred and unreadable, a hand resting on the trackpad, warm desk lamp light",
       "tents": "small camping tents on a green university lawn at dusk, palm trees and sandstone arches in the background, no people, no flags, no signs",
       "phones": "dozens of cracked and scratched mobile phones laid out in rows on a dark museum display table under a soft spotlight, memorial exhibit, no people, no text"}

# GLITCH FIX 2026-12-06: q3/q4/q6 pictures are exactly as long as their sound, so the gap after each bite froze her face 3-4 frames
# (A: is unplugged, they can't be re-cut longer) -> gaps q3 .10->.00, q4 .12->.01, q6 .15->.04 (.04 not .03: the n7 card cut then fell exactly on a frame). src/b_q3_0.mp4 frame 57 (CBN's own cut
# to the close-up, src 1.90) showed 1 frame before our snapped cut at the wide framing -> frame 57 replaced by 56 (original src/_orig/).
# Phrases that started on a mid picture and ran onto her face (q4 "the Zionist propaganda", q6 "to people's perspectives") or jumped
# mid->low on one picture: caplow on the h1/n1/q4/q4c/q6/n7 pictures. n7: the yellow card now holds "Today, she's" and ends before
# "a Stanford senior" (it started on the card and ran dark over the quad).
# n3 ("Then a protest got out of hand, and she started asking questions.") was cut for length and tone: the story turns on the
# exhibit and the people she met, not on what protesters did (Tal: never a gotcha against protesters).
# FIX 2026-12-06 (review): q4b cut (a 1.4 s hesitation "And so... I... went"), n8 + q5 cut (Louis Armstrong detour: AI likenesses, blur bars,
# a jump back in time); q6 now follows the trip it describes, n7 ("Today ...") closes on the hook's pictures.
SEQ = [("h1", .05), ("h2", .15), ("q1", .20), ("n1", .10), ("n2", .10), ("n4", .15), ("q3", .00), ("q4", .01), ("q4c", .20),
       ("n5", .10), ("n6", .15), ("q6", .04), ("n7", .10)]
WHO = {"q3": "TARYN THOMAS &middot; STANFORD"}
TEXT = {
    "h1": "This *Stanford student | used to be | a pro-Palestine *activist.",
    "h2": "Now she *speaks up | for the Jewish people.",
    "q1": "Over the *two years | I was protesting, | I&rsquo;d never spoken | to an *Israeli.",
    "n1": "Meet *Taryn Thomas. | At 16, | she saw Palestinian flags | at Black Lives Matter protests, | and *joined the cause.",
    "n2": "After October 7th, | she joined | the *sit-in at Stanford.",
    "n4": "In October 2024, | an *email invited her | to an exhibit | about the *Nova music festival, | in Los Angeles.",
    "q3": "I&rsquo;m still very | pro-Palestine, | I rolled my eyes | and I almost | *deleted the email.",
    "q4": "And I mainly | wanted to go see | the Zionist *propaganda.",
    "q4b": "And so | I *went",
    "q4c": "and I didn&rsquo;t | find any. | I found *phones | and half-written | messages.",
    "n5": "Then she spent | *10 days | in Israel.",
    "n6": "A Druze family | in the *Golan | hosted her group | for lunch. | At a Shabbat dinner, | she sat by | an *empty chair | for the hostages.",
    "n7": "Today, she&rsquo;s | a Stanford *senior, | and an *ambassador | for the Maccabee Task Force.",
    "n8": "In one video, | she tells how | a Jewish family | fed a young | *Louis Armstrong. | He wore | a Star of David | for *decades.",
    "q5": "Imagine | what we could *build | if Black and Jewish communities | invested in each other | like that again.",
    "q6": "It wasn&rsquo;t a *debate. | It wasn&rsquo;t an *argument. | It was instead | *listening | to people&rsquo;s perspectives | and their *stories.",
}
CREDIT = {"X": "", "V": ""}
BITECREDIT = {"q1": "CBN NEWS", "q3": "CBN NEWS", "q4": "CBN NEWS", "q4b": "CBN NEWS", "q4c": "CBN NEWS", "q5": "@MACTASKFORCE", "q6": "CBN NEWS"}
CQ = 63          # CBN close-up: her face at ~59 % of the width; the CBN bug (x > 86 %) stays out of frame
CW = 78          # CBN wide two-shot: Taryn on the right (~75 %)
PLAN = [
    # FIX 2026-12-06: no MTF-reel shots (their blur bars), no phone B-roll (a Russian ad), no foxlive (lip-flap + letterbox), no cbnwide
    # (her head cut off), no protest signs with profanity/politics (blm1, blm4), no fundraiser slides/counter, no keffiyeh slide at the end.
    ("h1", [(-0.55, "V", "cbncu.mp4@1.0", CQ, "caplow"), (-0.5, "P", "hoover1.jpg", 50, "caplow"), (-0.55, "V", "aerial.mp4@0.4", 50, "caplow"),
            (-0.5, "P", "g_tents.jpg", 50, "caplow"), (1, "P", "keff.jpg", 50, "z1.2 caplow")]),          # FIX: no punch (its whoosh is not Founded)
    ("h2", [(-0.9, "P", "fau3.jpg", 60, "caplow"), (1, "P", "fau2.jpg", 50, "caplow")]),
    ("q1", [(-0.8, "P", "hoover1.jpg", 50, "z1.3"), (-0.9, "P", "quad1.jpg", 50, ""), (1, "V", "aerial.mp4@2.0", 50, "")]),
    ("n1", [(-0.24, "V", "cbncu.mp4@2.2", CQ, "hit caplow"), (-0.24, "V", "b_q3_0.mp4@2.3", CQ, ""), (-0.24, "P", "fau0.jpg", 50, ""), (-0.26, "V", "b_q6_0.mp4@0.3", CQ, ""),
            (-1.25, "P", "paper.jpg", 50, "wcard:#FACC27:At_16"), (-1.0, "P", "blm3.jpg", 50, "caplow"), (-0.8, "P", "blm0.jpg", 50, "caplow"), (-0.7, "P", "blm3.jpg", 50, "z1.5 caplow"), (1, "P", "keff.jpg", 50, "z1.15 caplow")]),
    ("n2", [(-1.1, "P", "paper.jpg", 50, "wcard:#FACC27:After_October_7th"), (-0.9, "P", "g_tents.jpg", 50, "z1.2"), (1, "P", "quad3.jpg", 50, "")]),
    ("n4", [(-1.2, "P", "paper.jpg", 50, "wcard:#FACC27:In_October_2024"), (-0.9, "P", "g_email.jpg", 50, ""),
            (-0.8, "P", "nova0.jpg", 50, ""), (-0.8, "P", "nova1.jpg", 50, ""), (-0.7, "P", "nova2.jpg", 50, ""), (1, "P", "la.jpg", 50, "")]),
    ("q3", [(-1.9, "V", "b_q3_0.mp4@0", CW, ""), (1, "V", "b_q3_0.mp4@1.90", CQ, "")]),
    ("q4", [(-1.7, "V", "b_q4_0.mp4@0", CW, ""), (-1.2, "P", "nova2.jpg", 50, "z1.3 caplow"), (1, "V", "b_q4_0.mp4@2.9", CW, "")]),
    ("q4c", [(-1.6, "V", "b_q4c_0.mp4@0", CQ, ""), (-1.0, "P", "nova0.jpg", 50, "z1.3 caplow"), (-1.4, "P", "g_phones.jpg", 50, "caplow"), (1, "P", "g_phones.jpg", 50, "z1.5 caplow")]),
    ("n5", [(-0.55, "V", "jlmst.mp4@0.6", 50, ""), (-0.75, "P", "paper.jpg", 50, "wcard:#FACC27:10_days"), (1, "P", "jlm2.jpg", 50, "flag:il@Israel")]),
    ("n6", [(-0.8, "P", "majdal.jpg", 50, ""), (-0.7, "P", "golan2.jpg", 50, ""), (-1.1, "P", "druzefood.jpg", 50, ""), (-1.0, "P", "shabbat.jpg", 50, ""),
            (-0.9, "P", "chair1.jpg", 50, ""), (-0.9, "P", "chair0.jpg", 50, ""), (1, "P", "chair3.jpg", 50, "z1.2")]),
    ("q6", [(-1.9, "V", "b_q6_0.mp4@0", CQ, ""), (-0.7, "P", "druzefood.jpg", 50, "z1.3 caplow"), (-0.7, "V", "jlmst.mp4@0.1", 50, "caplow"), (-0.8, "P", "majdal.jpg", 50, "z1.3 caplow"), (1, "V", "b_q6_0.mp4@4.1", CQ, "")]),
    ("n7", [(-0.47, "P", "paper.jpg", 50, "wcard:#FACC27"), (-1.40, "P", "quad1.jpg", 50, "z1.3 caplow"), (-0.78, "P", "fau4.jpg", 50, "caplow"), (1, "P", "fau3.jpg", 60, "caplow")]),
    ("end", [(1, "P", "fau2.jpg", 50, "caplow")]),
]
END_HOLD = 0.5          # FIX 2026-12-06: was 1.6 s of silence on the keffiyeh slide
_PCF = {"keff": "HER SLIDE &middot; PHOTO @SSIATFAU", "fundraiser": "HER SLIDE &middot; PHOTO @SSIATFAU", "raised": "HER SLIDE &middot; PHOTO @SSIATFAU",
        "talk_slide": "PHOTO @SSIATFAU", "fau0": "@SSIATFAU", "fau2": "@SSIATFAU", "fau3": "@SSIATFAU", "fau4": "@SSIATFAU",
        "hoover1": "KING OF HEARTS, CC BY-SA 3.0", "quad1": "KING OF HEARTS, CC BY-SA 3.0", "quad3": "KING OF HEARTS, CC BY-SA 3.0",
        "blm0": "BLM 2020 &middot; MANFRED WERNER, CC BY-SA 4.0", "blm1": "BLM 2020 &middot; MANFRED WERNER, CC BY-SA 4.0",
        "blm3": "BLM 2020 &middot; RHODODENDRITES, CC BY-SA 4.0", "blm4": "BLM 2020 &middot; ANYADILLARD, CC BY-SA 4.0",
        "nova0": "NOVA EXHIBITION &middot; TED EYTAN, CC BY-SA 2.0", "nova1": "NOVA EXHIBITION &middot; TED EYTAN, CC BY-SA 2.0",
        "nova2": "NOVA EXHIBITION &middot; TED EYTAN, CC BY-SA 2.0", "la": "BDS2006, CC BY-SA 3.0",
        "jlm2": "PUDELEK, CC BY-SA 4.0", "majdal": "MAJDAL SHAMS &middot; PUBLIC DOMAIN", "golan2": "GOLAN &middot; ADAM JONES, CC BY-SA 2.0",
        "druzefood": "DRUZE FOOD &middot; EVIATAR BACH, CC BY-SA 3.0", "shabbat": "CRZRUSSIAN, CC BY-SA 3.0",
        "chair0": "HOSTAGES SQUARE &middot; CHENSPEC, CC BY-SA 4.0", "chair1": "HOSTAGES SQUARE &middot; CHENSPEC, CC BY-SA 4.0",
        "chair3": "HOSTAGES SQUARE &middot; CHENSPEC, CC BY-SA 4.0", "louis0": "LOUIS ARMSTRONG &middot; PUBLIC DOMAIN",
        "g_tents": "AI IMAGE", "g_jar": "AI IMAGE", "g_email": "AI IMAGE", "g_phones": "AI IMAGE", "paper": "",
        "aerial": "CBN NEWS", "phone": "CBN NEWS", "jlmst": "CBN NEWS", "cbncu": "CBN NEWS", "cbnwide": "CBN NEWS",
        "foxlive": "FOX NEWS &middot; AMERICA REPORTS", "foxnova": "HER PHOTO &middot; FOX NEWS",
        "louisboy": "@MACTASKFORCE &middot; ILLUSTRATION", "louisfeed": "@MACTASKFORCE &middot; ILLUSTRATION",
        "louisstar": "@MACTASKFORCE &middot; ILLUSTRATION", "louisarch": "@MACTASKFORCE &middot; ARCHIVE", "mtfface": "@MACTASKFORCE", "louis1": "LOUIS ARMSTRONG &middot; PUBLIC DOMAIN"}
PC = {}
for _seg, _parts in PLAN:
    for _p in _parts:
        _base = _p[2].split("@")[0].rsplit(".", 1)[0]
        if _base in _PCF:
            PC[_p[2]] = _PCF[_base]
MUSIC_CUES = [("thin", "n1@At", "n2.end"), ("sub", "n2@October"), ("level", "n4", -1.5), ("sub", "n4@October"),
              ("drop", "q3", "n5", 1), ("level", "n5", -3), ("sub", "n5@10"), ("level", "q6", -4), ("level", "n7", -2), ("sub", "n7@Today"), ("cut", "n7.end")]
MUSIC_AUTO = True
GEO = {}
