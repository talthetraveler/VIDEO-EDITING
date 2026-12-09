# Hanukkah - why Muslims are lighting it too. AI explainer, V1, 2026-12-05 (Hanukkah 2026: sundown 4 Dec -> nightfall 12 Dec).
# Tal: "a high quality AI explainer video about Hanukkah ... how Muslims around the world are also lighting Hanukkah ... the darkness
# and spreading light and the story of Hanukkah". Research + sources: A:/CLAUDE WORK/hanukkah/RESEARCH.md, clips.md; facts: script.md.
# Flags on every country named (Tal's notes on Birhan, Nvidia, Flight 1073). Look: Tal's Arno captions (CAPLOOK arno, middle of frame), real news footage of each lighting, public-domain art for the history.
# Sensitivities (RESEARCH.md): no Bondi attack, no Ahmed al-Ahmed (pending charge), no politicians' signing footage, no Nasrallah
# shot (CBN 2017 1:44-1:50), never a political flag.
C = "A:/CLAUDE WORK/hanukkah/clips/"
BAH = C + "bahrain_jews_muslims__FNKF6nG1zvk.mp4"      # Bahrain palace, 24 Dec 2016 (re-upload; landscape 10-30 s)
BAHF = C + "bahrain_king_full__sDR8jDw0sc0.mp4"        # same night, vertical phone video pillarboxed in 16:9 (Gruntig.net mark bottom)
UAE = C + "uae_ambassador_citizens__rGv85t3Kc-g.mp4"   # ILTV: UAE Ambassador Yousef Al Otaiba lights, Dec 2020
KHI = C + "ammwec_2022__KIYf76pyTWM.mp4"               # Frere Hall, Karachi, 20 Dec 2022 (AMMWEC's own video)
BURJ = C + "burj_khalifa_2020__H_xG7XMaJQ4.mp4"        # menorah under the Burj Khalifa, Dec 2020
KOTG = C + "cbn_gulf_delegation_kotel__ScANDVT2HiA.mp4" # Emirati + Bahraini visitors light at the Western Wall, Dec 2020 (CBN)
JLM = C + "jlm_jewish_quarter__7aNAt2MnQPU.mp4"        # Jerusalem Old City: hanukkiot outside the doors, Dec 2020
KOT = C + "kotel_hanukkah__hOW9Tgr6_Yk.mp4"            # Western Wall menorah, Dec 2017
TLV = C + "telaviv_eighth__ZmZnjZj6VwA.mp4"            # Tel Aviv, 8th night 2021, close flames
def V9(x0, w=405, h=720, y=0): return f"crop={w}:{h}:{x0}:{y}"          # 9:16 out of a 1280x720 clip
LOOK = "deploy"
NO_GLOW = True
CAPLOOK = "rolefont"          # Tal 2026-12-05: explainers copy Founded's caption line
# GOLD removed 2026-12-05 (yellow cards)
VOICE = "JBFqnCBsd6RMkjVDRZzb"      # George
SPEED = 1.1
L = [("h1", "In Bahrain, Muslims and Hasidic Jews celebrated Hanukkah together."),          # V3, Tal: Bahrain + the Dubai menorah ("46 seconds ... the most interesting ... should be in the intro") + the ambassador + "a Muslim from Pakistan celebrated Hanukkah"
     ("h2", "In Dubai, a menorah stood under the tallest building in the world."),
     ("h3", "The Emirates' ambassador lit the candles."),          # V5 review 2026-12-06: he did NOT light the Burj menorah (Algemeiner 13 Dec 2020: candles at a virtual celebration)
     ("h4", "A Muslim from Pakistan celebrated it too."),
     ("h5", "So why are Muslims lighting Hanukkah candles?"),
     ("n1", "It starts over two thousand years ago, in a very dark time."),
     ("n2", "A Greek king, Antiochus, banned Jewish practice and defiled the Temple in Jerusalem."),
     ("n3", "A small family of priests, the Maccabees, fought back, and won the Temple back."),
     ("n4", "Tradition says they found one jar of pure oil, enough for one day. It burned for eight."),
     ("n5", "That's Hanukkah. Each night, one more light, in the window, so everyone outside can see it."),
     ("n6", "And now, people outside are lighting it too."),
     ("n9", "In London, imams lit the candles beside rabbis."),
     ("n10", "One more light, so everyone outside can see it.")]          # V5: the imam quote could not be verified (review) -> callback to n5
ON = {"ot": (UAE, [(11.1, 20.1)], (11.1, 20.1), "crop=586:440:347:20")}          # Otaiba: "This year, I'm lighting the Hanukkah candles with you at the same time the Jewish community and the UAE are lighting their Hanukkah candles. Now that is peace."
BITELANG = {}
CLIPS = {"dance": (BAH, 18.0, 23.6, 1.0, "crop=853:640:240:70"),               # Bahrainis in shemagh + Hasidim dancing, menorah on the table
         "dance2": (BAH, 24.0, 29.8, 1.0, "crop=853:640:280:70"),   # the same night, more of the circle dance
         "karachi": (KHI, 60.5, 64.6, 1.0, "crop=560:420:70:30"),   # Frere Hall steps, everyone holding candles, the cleric in the middle
         "kotg": (KOTG, 0.3, 6.0, 1.0, V9(600)),                     # Gulf visitors and rabbis, torch lit at the Western Wall
         "burj": (BURJ, 0.2, 5.0, 1.0, "crop=270:480:300:0"),         # menorah at the foot of the Burj Khalifa, tilt up
         "burj2": (BURJ, 16.0, 20.0, 1.0, "crop=640:480:107:0"),     # kippah and ghutra at one dinner table
         "alley": (JLM, 2.0, 9.0, 1.0, V9(440)),                     # hanukkiot in glass boxes outside the front doors, Old City
         "alley2": (JLM, 36.0, 42.0, 1.0, V9(440)),
         "kotel": (KOT, 2.0, 8.0, 1.0, "crop=270:480:185:0"),        # the big menorah at the Western Wall
         "flames": (TLV, 266.0, 271.0, 1.0, V9(440)),                # close menorah flames, 8th night
         "igmenorah": (C + "tal_ig_DgfpxGjsvzb.mp4", 19.0, 27.5, 1.0),          # Tal 2026-12-05: a man in thobe + ghutra lights a giant menorah from a ladder, crowd in kippahs (IG repost @saritatabatchnik; place/date not stated - never named on screen)
         "kotg2": (KOTG, 41.0, 46.0, 1.0, V9(560)),          # Gulf visitors at the Western Wall (CBN)
         "kotg3": (KOTG, 80.5, 85.5, 1.0, V9(600)),          # Gulf women and men smiling at the Kotel (CBN)
         "alley3": (JLM, 86.0, 92.0, 1.0, V9(440)),
         "kotel2": (KOT, 44.0, 50.0, 1.0, "crop=270:480:185:0"),
         "tlv2": (TLV, 304.0, 309.0, 1.0, V9(440)),
         "burj3": (BURJ, 21.0, 23.4, 1.0, "crop=270:480:300:0"),
         "candles_tl": (C + "candles_timelapse__mk8kLXFL1XA.mp4", 12.0, 18.0, 1.0, V9(440)),
         "otb": (UAE, 11.1, 20.1, 1.0, "crop=586:440:347:20")}       # Otaiba, the second half of his line in sync
SEQ = [("h1", .05), ("h2", .05), ("h3", .05), ("h4", .10), ("h5", .25), ("n1", .15), ("n2", .15), ("n3", .15), ("n4", .20), ("n5", .25),
       ("n6", .15), ("ot", .30), ("n9", .15), ("n10", .30)]
WHO = {"ot": "YOUSEF AL OTAIBA, UAE"}
HLCOL = "#FACC27"
TEXT = {
    "h1": "In *Bahrain, | Muslims | and Hasidic Jews | celebrated Hanukkah | together.",
    "h2": "In *Dubai, | a menorah stood | under the tallest | building | in the world.",
    "h3": "The *Emirates&rsquo; | ambassador | lit the candles.",
    "h4": "A Muslim | from *Pakistan | celebrated it too.",
    "h5": "So why are Muslims | lighting *Hanukkah candles?",
    "n1": "It starts | over *2,000 years ago, | in a very | dark time.",
    "n2": "A Greek king, | Antiochus, | banned | Jewish practice | and defiled | the *Temple | in Jerusalem.",
    "n3": "A small family | of priests, | the *Maccabees, | fought back, | and won | the Temple back.",
    "n4": "Tradition says | they found | one jar | of pure oil, | enough | for *one day. | It burned | for eight.",
    "n5": "That's Hanukkah. | Each night, | one more *light, | in the window, | so everyone outside | can see it.",
    "n6": "And now, | people outside | are *lighting it too.",
    "ot": "This year, | I&rsquo;m lighting | the Hanukkah candles | with you | at the same time | the Jewish community | in the UAE | are lighting | their Hanukkah candles. | Now that is *peace.",
    "n9": "In *London, | imams | lit the candles | beside rabbis.",
    "n10": "One more *light, | so everyone outside | can see it.",
}
ILTV = "ILTV &middot; DEC 2020"
CREDIT = {"X": "", "V": ""}
BITECREDIT = {"ot": ILTV}
PC = {"paper.jpg": "", "01b_antiochus4_tetradrachm_munich.jpg": "COIN OF ANTIOCHUS IV &middot; ARCHAIOPTIX, CC BY-SA 4.0",
      "02b_jerusalem_taken_by_antiochus_engraving.jpg": "ENGRAVING, 1690 &middot; RIJKSMUSEUM", "03c_dore_mattathias_appeals_to_refugees.jpg": "GUSTAVE DOR&Eacute;, 1866",
      "04c_dore_judas_pursues_timotheus.jpg": "GUSTAVE DOR&Eacute;, 1866", "07a_oil_lamps_hellenistic_herodian.jpg": "OIL LAMPS OF THE ERA &middot; GARY TODD, CC0",
      "05c_lilien_chanuka_candles_1903.jpg": "E. M. LILIEN, 1903", "02a_antiochus_plunders_temple_engraving.jpg": "ENGRAVING, 1572", "04b_stattler_the_maccabees_1842.jpg": "WOJCIECH STATTLER, 1842"}
for c_, cr_ in [("dance", "BAHRAIN, 2016"), ("dance2", "BAHRAIN, 2016"), ("karachi", "KARACHI, 2022 &middot; AMMWEC"),
                ("kotg", "WESTERN WALL, 2020 &middot; CBN NEWS"), ("burj", "DUBAI, 2020 &middot; LRYTAS.TV"), ("burj2", "DUBAI, 2020 &middot; LRYTAS.TV"),
                ("alley", "JERUSALEM OLD CITY"), ("alley2", "JERUSALEM OLD CITY"), ("kotel", "WESTERN WALL NEWS"),
                ("flames", "TEL AVIV, 2021"), ("otb", ILTV), ("igmenorah", "VIA @SARITATABATCHNIK"), ("kotg2", "WESTERN WALL, 2020 &middot; CBN NEWS"), ("kotg3", "WESTERN WALL, 2020 &middot; CBN NEWS"), ("alley3", "JERUSALEM OLD CITY"), ("kotel2", "WESTERN WALL NEWS"), ("tlv2", "TEL AVIV, 2021"), ("burj3", "DUBAI, 2020 &middot; LRYTAS.TV"), ("candles_tl", "")]:
    PC[f"{c_}.mp4@0"] = cr_
# The history chapter uses public-domain art (A:/CLAUDE WORK/hanukkah/art/, ART.md) - filled in below once chosen.
ART = {}
PLAN = [          # V4 (2026-12-05 full pass: ~39 shots, the review + Tal's level target)
    ("h1", [(.35, "V", "dance.mp4@0", "band", "cuts:cut_bh"), (.35, "V", "dance2.mp4@0", "band", ""), (.30, "V", "dance.mp4@3.2", "band", "")]),
    ("h2", [(.45, "V", "burj.mp4@0", 50, "cuts:cut_ae"), (.30, "V", "burj3.mp4@0", 50, ""), (.25, "V", "burj.mp4@3.0", 50, "")]),
    ("h3", [(.5, "V", "burj2.mp4@0.5", "band", ""), (.5, "V", "burj2.mp4@2.5", "band", "")]),          # V5b: no stranger standing in for the ambassador          # no lip-flap under the narrator (review)
    ("h4", [(.42, "V", "karachi.mp4@0.8", "band", ""), (.58, "V", "karachi.mp4@2.0", "band", "cuts:cut_pk")]),          # @0 had a text dissolve; logo cropped off the local clip (src/_orig/)          # flag on "Pakistan", not "A Muslim"
    ("h5", [(1, "V", "igmenorah.mp4@0", 50, "")]),          # Tal 2026-12-06 "at 16 seconds it like starts again": one continuous take, no cuts back into the same clip
    ("n1", [(-0.9, "P", "paper.jpg", 50, "wcard:#FACC27"), (.6, "P", "paper.jpg", 50, "geo:JERUSALEM"), (.4, "V", "alley3.mp4@2.0", 50, "")]),          # kotel2 is a shaky source with jump frames (frame scan 2026-12-06)
    ("n2", [(.25, "P", "01b_antiochus4_tetradrachm_munich.jpg", 50, ""), (.25, "P", "02b_jerusalem_taken_by_antiochus_engraving.jpg", "band", ""), (.25, "P", "02a_antiochus_plunders_temple_engraving.jpg", "band", ""), (.25, "P", "02a_antiochus_plunders_temple_engraving.jpg", 50, "z1.5")]),
    ("n3", [(.25, "P", "03c_dore_mattathias_appeals_to_refugees.jpg", 50, ""), (.25, "P", "04c_dore_judas_pursues_timotheus.jpg", 50, ""), (.25, "P", "04c_dore_judas_pursues_timotheus.jpg", 30, "z1.5"), (.25, "P", "04b_stattler_the_maccabees_1842.jpg", 50, "")]),
    ("n4", [(-0.8, "P", "paper.jpg", 50, "wcard:#FACC27"), (.4, "P", "07a_oil_lamps_hellenistic_herodian.jpg", 50, ""), (.3, "P", "05c_lilien_chanuka_candles_1903.jpg", "band", ""), (.3, "V", "candles_tl.mp4@0", 50, "")]),
    ("n5", [(.25, "V", "flames.mp4@0", 50, ""), (.25, "V", "alley.mp4@0", 50, ""), (.25, "V", "alley.mp4@4.0", 50, ""), (.25, "V", "alley3.mp4@0", 50, "")]),          # lights in the window boxes on "in the window" (alley2 was a bare wall)
    ("n6", [(-0.6, "P", "paper.jpg", 50, "wcard:#FACC27"), (.34, "V", "kotg.mp4@0", 50, "caplow"), (.33, "V", "kotg.mp4@3.0", 50, "caplow"), (.33, "V", "kotg.mp4@1.5", 50, "caplow")]),          # kotg3 has a source cut at 0.733: its last frame flashed the next scene (inpoints.py)          # kotg2 had CBN's burned subtitle (review)
    ("ot", [(-3.0, "V", "b_ot_0.mp4@0.04", "band", ""), (-1.1, "V", "burj.mp4@1.0", 50, ""), (-1.1, "V", "burj3.mp4@0.5", 50, ""), (-3.80, "V", "b_ot_0.mp4@5.2", "band", ""), (1, "V", "burj2.mp4@3.0", "band", "")]),          # the bite file ends 0.27 s before the segment: a cutaway, not a freeze (overrun check 2026-12-06)
    ("n9", [(-0.7, "P", "paper.jpg", 50, "wcard:#FACC27"), (.5, "P", "paper.jpg", 50, "geo:LONDON cuts:cut_gb"), (.25, "V", "candles_tl.mp4@2.0", 50, ""), (.25, "V", "alley.mp4@2.0", 50, "")]),          # no Tel Aviv sign under London (review)
    ("n10", [(.3, "V", "flames.mp4@2.0", 50, ""), (.35, "V", "igmenorah.mp4@2.0", 50, ""), (.35, "V", "burj.mp4@0", 50, "")]),          # the ending reuses the hook's pictures (Founded)
    ("end", [(1, "V", "igmenorah.mp4@5.0", 50, "")]),
]
GRADE = True
IMPACTS = True
SNAPCUTS = True
PACE = (45, 60)
CAPBOX = True
MUSIC_CUES = [("thin", "n1", "n1.end"), ("drop", "n2", "n2.end"), ("thin", "n3", "n5.end"), ("return", "n6", 0), ("boom", "n6"), ("gap", "ot", 0.4), ("level", "n9", -2.5), ("cut", "n10.end")]          # V5: Founded - thin backstory, drop under the obstacle, full on the turn, dead stop on the last word
MUSIC_AUTO = True
GEO = {"JERUSALEM": {"box": (25, 50, 22, 42), "view0": (38, 32, 22), "view1": (35.2, 31.8, 5.0), "lines": [],
                     "hl": [], "labels": [("JERUSALEM", 35.23, 31.78, 66)]},
       "LONDON": {"box": (-14, 12, 44, 62), "view0": (-2, 53, 26), "view1": (-0.6, 51.6, 9.0), "lines": [],
                  "hl": [("countries.geojson", "NAME", "United Kingdom")], "labels": [("LONDON", -0.12, 51.5, 66), ("UNITED KINGDOM", -2.5, 54.6, 52)]}}
