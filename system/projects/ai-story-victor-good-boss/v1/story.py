# Victor Oliveira, "Victor the Good Boss" (@victorthegoodboss) - AI creator explainer, V1, 2026-12-05.
# Tal's creator-explainer shape (his MD Motivator note): a ~5.8 s cold open in HIS OWN VOICE on the moment it started (the dash-cam
# job offer to a homeless kid, "What's up, boss? You looking for a job?") -> reveal + boom + music drops in -> how he got there,
# told the Deploy/@founded way (prison and the turn in his own words, the landscaping crew, the tips with counters on real view
# counts read 2026-12-05, the street offer in the real audio) -> callback ending (the man who never called: he found him).
# Research + every source: A:/CLAUDE WORK/victor/RESEARCH.md + clips.md; fact ledger: script.md (this folder).
# Left out on purpose (RESEARCH.md "Controversy"): the 2023 blogger allegations; Fresh Start / The Good Project are not named;
# "obviously he got high" (about Kevin) is cut from the cold open (nothing negative about the people he helps).
# Build: BUILD-BRIEF-2026-12-05.md (+ UPDATE + UPDATE 2): full-bleed 9:16 on every shot (no band, no blur bars), Social Accords
# YELLOW word cards (#FACC27) on the turns, Founded's rolefont caption line, one warm grade,
# impacts on the person intro and the end, music thin under the backstory / near drop-out under the obstacle / back on the turn /
# dead stop on the last word, the ending reuses the hook's pictures.
V = "A:/CLAUDE WORK/victor/"
CL, BI = V + "clips/", V + "bites/"
RECO = BI + "recovery_1210-1315.mp4"          # Recoverycast (recovery.com), 2026-07-22, 1080p section 1210-1315 s (subtract 1210)
_N = [0]


def BOX(x, y, w, h, sigma=16):          # blur ONE small rectangle (the podcast's mic-flag logo), never a bar across the frame
    _N[0] += 1; n = _N[0]
    return f"split[a{n}][b{n}];[b{n}]crop={w}:{h}:{x}:{y},gblur=sigma={sigma}:steps=2[c{n}];[a{n}][c{n}]overlay={x}:{y}"


def RC():          # Recoverycast close-up: 9:16 crop with his face high (chin ~0.47), the recovery.com mic flag blurred
    return "crop=551:980:540:100," + BOX(145, 640, 260, 340)


BLC = "crop=400:711:860:110"                  # Dropping Bombs (Brad Lea) close-up, face high, the mic flag left out
XC2 = "crop=467:830:0:450,delogo=x=6:y=128:w=218:h=128"          # xG7 0-3 s: face high, under the burned title; the left TikTok watermark delogo'd
LOOK = "deploy"
NO_GLOW = True
CAPLOOK = "rolefont"          # UPDATE 2 (Tal, evening 2026-12-05): Founded's one-line two-font caption, each word hard on its onset (Founded: no blur)
CAPBLUR = False
VOICE = "JBFqnCBsd6RMkjVDRZzb"      # George
SPEED = 1.1
END_HOLD = 0.6                      # ends on his own voice + the hook's picture; the outro is joined on after the render
PACE = (45, 60)
GRADE = True          # Founded: one warm grade over every source
IMPACTS = True        # Founded: impacts on person intros ("hit"), dates and the last word
SNAPCUTS = True
WCARD_FS = 96
L = [("n1", "That's Victor Oliveira. On TikTok, 4.9 million people follow him as the Good Boss."),
     ("n2", "He grew up outside Boston, sold OxyContin, he says, and went to prison."),
     ("n3", "He came out sober, and started a landscaping company."),          # FIX 2026-12-06: "went back to" was unsupported (CBS: his own company after prison)
     ("n4", "Then he downloaded TikTok, and filmed himself treating his crew."),
     ("n5", "Then he started tipping strangers."),
     ("n6", "Three hundred dollars for a cup of iced tea."),
     ("n7", "Five hundred for a lemonade."),
     ("n8", "Six hundred at a drive-through."),
     ("n9", "But on the street, he makes a different offer."),
     ("n10", "More than a hundred people off the streets so far, he says."),
     ("n11", "As for the man who never called, Victor kept looking,")]
ON = {"c2": (CL + "xG7RQMrXxdw.mp4", [(0.16, 2.85)], (0.16, 2.85), XC2),          # 2022, the real dash-cam video: "What's up, boss? You looking for a job?"
      "c3b": (RECO, [(91.00, 92.70)], (91.00, 92.70), RC()),         # "(and) his video went super viral." (the "and" is glued to "his": no clean cut)
      "c3c": (RECO, [(93.74, 95.05)], (93.74, 95.05), RC()),         # "He never called me." (the host is on camera: picture not used)
      "b2": (BI + "bradlea_740-760.mp4", [(13.36, 17.93)], (13.36, 17.93), BLC),          # "I had to detox in prison. I didn't sleep for at least four nights."
      "b3": (BI + "recovery_1115-1130.mp4", [(7.88, 9.88)], (7.88, 9.88), RC()),       # "I think I got my fresh start in prison."
      "b4": (RECO, [(35.36, 39.32)], (35.36, 39.32), RC()),          # "Someone said it somewhere in a comment or something, like you're a good boss." (wide shot to 1.11 s: picture from 1.01 only)
      "m1": (CL + "LoT3HbTVPE4.mp4", [(16.30, 18.70)], (16.30, 18.70), "crop=357:635:212:600"),          # FIX: no black rows (src re-cropped locally, src/_orig); ends after "Yeah, I will." (vo trimmed to 2.40 s)          # "If I'm honest, will you help me out still?" "Yeah, I will." "I need to get high, bro."
      "m2": (CL + "LoT3HbTVPE4.mp4", [(25.04, 26.47)], (25.04, 26.47), "crop=506:900:0:380"),            # "I got 11 years clean."
      "m3": (CL + "LoT3HbTVPE4.mp4", [(30.92, 33.62)], (30.92, 33.62), "crop=506:900:0:380"),            # "What if I give you a job and get you clean?" (his own edit cuts to the young man at 32.20)
      "e2": (BI + "recovery_1965-1980.mp4", [(7.04, 11.18)], (7.04, 11.18), RC()),       # "I'm addicted to helping people. This is my, my new high, my new drug."
      "e1": (RECO, [(100.22, 101.89)], (100.22, 101.89), RC())}      # "and then I ended up finding him."
BITELANG = {}
CLIPS = {"dash": (CL + "xG7RQMrXxdw.mp4", 7.0, 24.5, 1.0, "crop=467:830:0:450"),          # 2022 dash-cam: him at the wheel (no watermark, no title)
         "dashnum": (CL + "xG7RQMrXxdw.mp4", 25.0, 36.0, 1.0, "crop=467:830:0:450"),     # writing his number for Kevin
         "kevin": (CL + "xG7RQMrXxdw.mp4", 50.0, 55.3, 1.0, "crop=467:830:0:450"),       # Kevin at the window, behind him (53.5-55 s)
         "looking": (CL + "TP77uT3dSUc.mp4", 7.8, 13.8, 1.0, "crop=500:889:0:380"),       # 2022 "Part 2": driving, looking for Kevin (quiet moments 7.85-9.1, 12.4-13.7)
         "pavers": (CL + "cj5IDnaVa18.mp4", 0.0, 12.5, 1.0),                              # 2021 his crew laying pavers in the rain
         "boston": (CL + "cj5IDnaVa18.mp4", 26.6, 29.9, 1.0),                             # Bunker Hill Monument + the Zakim area, Boston
         "rainboss": (CL + "cj5IDnaVa18.mp4", 44.0, 50.9, 1.0),                           # the job site in the rain
         "walmart": (CL + "56yV9LNzHOA.mp4", 0.3, 15.0, 1.0),                             # "five minutes ... Go!" (2022)
         "coffee": (CL + "rTRF8Y8Di8A.mp4", 0.0, 27.6, 1.0),                              # COFFEE FOR MY EMPLOYEES, 11.0M views
         "boss": (CL + "rTRF8Y8Di8A.mp4", 0.0, 27.6, 1.0, "crop=652:1160:68:60"),        # his selfie, face high (the big smile at 23.8 s)
         "lunch0": (CL + "ZMyI9y9wj_g.mp4", 4.2, 16.0, 1.0),                              # lunch for his crew, from the truck
         "lunch": (CL + "ZMyI9y9wj_g.mp4", 17.9, 26.5, 1.0),
         "icedtea": (CL + "5FO9rtWUQFA.mp4", 34.0, 62.9, 1.0, "crop=532:946:94:334"),    # $300 for an iced tea, 43,759,207 views (label cropped off)
         "lemon": (CL + "ylglG5pt2ms.mp4", 44.0, 58.0, 1.0, "crop=446:794:150:0"),       # $500 lemonade, 35,099,228 views (captions cropped off)
         "drive": (CL + "nmAYikxPy7I.mp4", 33.0, 48.0, 1.0, "crop=432:768:110:0"),       # $600 drive-through, 26,263,434 views (captions cropped off)
         "youngman": (CL + "LoT3HbTVPE4.mp4", 9.0, 15.0, 1.0, "crop=357:635:212:600"),    # the young man at the drive-through, 2023
         "tayhug": (CL + "v6iMahhHPPY.mp4", 50.0, 57.0, 1.0, "crop=454:806:0:0"),        # Tay, five years on the street, runs in at the recovery centre
         "tayclean": (CL + "v6iMahhHPPY.mp4", 62.0, 70.0, 1.0, "crop=506:900:135:0")}   # Tay, clean
GENSTYLE = "A still frame from real filmed 35mm documentary footage, Kodak film grain, natural light, realistic, not CGI, not illustration, vertical 9:16 frame, no text, no signs with words, no logos, no visible faces, no people. "
GEN = {"pills": "A small orange prescription pill bottle lying on its side on a bare dark kitchen counter at night, a few white pills spilled beside it, cold dim light from a window, quiet and bleak, no label text",
       "corridor": "A long empty corridor inside an old American state prison, steel-barred cell doors on both sides, worn concrete floor, harsh fluorescent light, cold and quiet",
       "cell": "An empty small American state prison cell at night: a thin mattress on a steel bunk, painted cinder-block walls, a narrow barred window with cold blue moonlight, nobody in it",
       "bunk": "Close-up of a thin grey blanket twisted on a steel prison bunk at night, cold blue light from a barred window falling across it, sleepless and empty"}
# GLITCH 2026-12-06: b2 .10->.03, m2 .10->.04, m3 .12->0: each bite FILE ended before its slot (last frames froze); voice.wav rebuilt by hand, words.json kept
SEQ = [("c2", .12), ("c3b", .06), ("c3c", .40),
       ("n1", .10), ("n2", .10), ("b2", .03), ("b3", .30), ("n3", .08), ("n4", .10), ("b4", .12),
       ("n5", .06), ("n6", .06), ("n7", .06), ("n8", .10), ("n9", .10), ("m1", .10), ("m2", .04), ("m3", .0),
       ("n10", .12), ("e2", .30), ("n11", .04), ("e1", .05)]
TEXT = {
    "c2": "What&rsquo;s up, boss? | You looking | for a *job?",
    "c3b": "and his video | went *super viral.",
    "c3c": "He never | *called me.",
    "n1": "That&rsquo;s *Victor Oliveira. | On TikTok, | 4.9 million people | follow him | as the Good Boss.",
    "n2": "He grew up | outside *Boston, | sold *OxyContin, | he says, | and went | to *prison.",
    "b2": "I had to *detox | in prison. | I didn&rsquo;t sleep | for at least | *four nights.",
    "b3": "I think I got | my *fresh start | in prison.",
    "n3": "He came out *sober, | and started | a *landscaping company.",
    "n4": "Then he downloaded *TikTok, | and filmed himself | treating his *crew.",
    "b4": "Someone said it | somewhere | in a *comment | or something, | like, you&rsquo;re a good boss.",
    "n5": "Then he started | tipping *strangers.",
    "n6": "*$300 | for a cup | of iced tea.",
    "n7": "*$500 | for a lemonade.",
    "n8": "*$600 | at a drive-through.",
    "n9": "But on the *street, | he makes | a different *offer.",
    "m1": "If I&rsquo;m *honest, | will you help me | out still? | Yeah, I will.",          # FIX 2026-12-06: ends before "I need to get high, bro" (vo/m1.wav trimmed to 2.40 s; original in vo/_orig)
    "m2": "I got | *11 years clean.",
    "m3": "What if | I give you a job | and get you *clean?",
    "n10": "More than | a hundred people | off the streets | so far, he says.",
    "e2": "I&rsquo;m addicted | to *helping people. | This is | my new high, | my new *drug.",
    "n11": "As for the man | who never called, | Victor kept *looking,",
    "e1": "and then | I ended up | *finding him.",
}
RCC, DB, VG = "RECOVERYCAST", "DROPPING BOMBS", "@VICTORTHEGOODBOSS"
BITECREDIT = {"c3b": RCC, "b3": RCC, "b4": RCC, "e2": RCC, "e1": RCC, "b2": DB,
              "c2": VG + ", 2022", "m1": VG + " &middot; 17.5M VIEWS", "m2": VG + " &middot; 17.5M VIEWS", "m3": VG + " &middot; 17.5M VIEWS"}
CREDIT = {"X": "", "V": ""}
WHO = {}
_CR = {"dash": VG + ", 2022", "dashnum": VG + ", 2022", "kevin": VG + ", 2022", "looking": VG + ", 2022", "pavers": VG + ", 2021",
       "boston": VG + ", 2021", "rainboss": VG + ", 2021", "walmart": VG + ", 2022", "coffee": VG + " &middot; 11M VIEWS", "boss": VG,
       "lunch0": VG, "lunch": VG, "icedtea": VG + " &middot; 43.8M VIEWS", "lemon": VG + " &middot; 35.1M VIEWS", "drive": VG + " &middot; 26.3M VIEWS", "youngman": VG + ", 2023", "tayhug": VG + ", 2025",
       "tayclean": VG + ", 2025"}
PLAN = [
    # COLD OPEN (~5.8 s, Tal's MD V4 rule: the subject speaks 5-6 s, then the reveal) - the real 2022 dash-cam clip in sync, then his
    # Recoverycast line. Music thin and low, then dead.
    ("c2", [(-1.35, "V", "kevin.mp4@1.8", 50, ""), (1, "V", "dash.mp4@1.0", 50, "z1.25")]),          # FIX 2026-12-06: b_c2_0 has the TikTok delogo smear on his face; the same 2022 scene without it, Kevin at the window
    ("c3b", [(-0.8, "V", "b_c3b_0.mp4@0", 50, ""), (1, "V", "dash.mp4@13.0", 50, "z1.2")]),
    ("c3c", [(1, "V", "dashnum.mp4@5.0", 50, "")]),
    # REVEAL - boom on the name, music drops in
    ("n1", [(-0.22, "V", "boss.mp4@23.8", 50, "hit caplow"), (-0.22, "V", "b_b2_0.mp4@1.0", 50, ""), (-0.22, "V", "b_c3b_0.mp4@0.4", 50, ""), (-0.22, "V", "looking.mp4@0.1", 50, ""),          # Founded: 4 portraits of him on the name          # FIX: @22.8 was the employee in red on "Victor"; dash@9.3 hid his face
            (.40, "V", "coffee.mp4@13.0", 50, "count:cap||0..4.9|_million_followers"), (.14, "V", "walmart.mp4@0.1", 50, ""), (.26, "P", "paper.jpg", 50, "wcard:#FACC27:as_the_Good_Boss.")]),          # GLITCH 2026-12-06: the card starts on "as" (10.64), not 11.02: "as the Good Boss." no longer pops whole on the walmart shot and then restarts on the card
    # BACKSTORY + OBSTACLE (music thin, then nearly out)
    ("n2", [(.24, "V", "boston.mp4@0.3", 50, ""), (.20, "P", "g_pills.jpg", 50, ""), (.18, "P", "paper.jpg", 50, "wcard:#FACC27"), (.19, "P", "g_corridor.jpg", 50, ""), (.19, "P", "g_corridor.jpg", 50, "z1.35")]),
    ("b2", [(-1.2, "V", "b_b2_0.mp4@0", 50, ""), (-1.25, "P", "g_cell.jpg", 50, ""), (-1.23, "P", "g_bunk.jpg", 50, ""), (1, "V", "b_b2_0.mp4@3.68", 50, "")]),
    ("b3", [(-1.0, "V", "b_b3_0.mp4@0", 50, ""), (1, "V", "b_b3_0.mp4@1.0", 50, "z1.25"), (-0.31, "V", "boss.mp4@24.6", 50, "caplow")]),          # main 2026-12-06: the 0.31 s blank card sat EMPTY (no words can reach it) -> a real shot of him          # GLITCH 2026-12-06: the bite file is 2.03 s, the slot 2.30: 8 frozen frames -> the turn's yellow card starts in the pause
    # THE TURN (music back, +3)
    ("n3", [(-1.05, "P", "paper.jpg", 50, "wcard:#FACC27"), (.5, "V", "pavers.mp4@6.0", 50, ""), (.5, "V", "rainboss.mp4@4.6", 50, "")]),
    ("n4", [(.25, "V", "looking.mp4@0.05", 50, "caplow"), (.25, "V", "lunch0.mp4@6.5", 50, ""), (.25, "V", "coffee.mp4@3.0", 50, "caplow"), (.25, "V", "pavers.mp4@9.0", 50, "")]),
    ("b4", [(-0.62, "V", "walmart.mp4@6.08", 50, ""), (-1.18, "V", "lunch.mp4@2.5", 50, ""), (-0.95, "V", "b_b4_0.mp4@1.8", 50, ""), (1, "P", "paper.jpg", 50, "wcard:#FACC27:You're_a_good_boss.")]),
    # THE TIPS - counters on the real (YouTube) view counts, read 2026-12-05
    ("n5", [(-0.6, "P", "paper.jpg", 50, "wcard:#FACC27"), (.5, "V", "lemon.mp4@2.0", 50, ""), (.5, "V", "drive.mp4@4.0", 50, "")]),
    ("n6", [(.45, "V", "icedtea.mp4@3.7", 50, "count:cap||$0..$300|_for_a_cup"), (.55, "V", "icedtea.mp4@11.4", 50, "")]),          # FIX: count what he SAYS; the view count is in the credit
    ("n7", [(.45, "V", "lemon.mp4@5.8", 50, "count:cap||$0..$500|_lemonade"), (.55, "V", "lemon.mp4@9.3", 50, "")]),
    ("n8", [(.45, "V", "drive.mp4@1.0", 50, "count:cap||$0..$600|_drive-thru"), (.55, "V", "drive.mp4@10.6", 50, "")]),
    # THE STREET OFFER - the real audio is the proof
    ("n9", [(.34, "P", "paper.jpg", 50, "wcard:#FACC27"), (.33, "V", "youngman.mp4@1.5", 50, "caplow"), (.33, "V", "youngman.mp4@4.88", 50, "caplow")]),
    ("m1", [(-1.1, "V", "b_m1_0.mp4@0", 50, ""), (1, "V", "b_m1_0.mp4@1.1", 50, "z1.25")]),
    ("m2", [(1, "V", "b_m2_0.mp4@0", 50, "")]),
    ("m3", [(1, "V", "b_m3_0.mp4@0", 50, "")]),
    ("n10", [(.27, "V", "tayhug.mp4@5.2", 50, "hit count:cap||0..100|+_people"), (.30, "V", "tayclean.mp4@2.0", 50, "caplow"), (.23, "V", "tayhug.mp4@6.0", 50, ""), (.20, "V", "tayclean.mp4@5.0", 50, "caplow")]),          # FIX: no picture-in-picture, no cut face; counter first so "off the streets, so far, he says" is captioned
    ("e2", [(-1.1, "V", "b_e2_0.mp4@0", 50, ""), (-1.5, "V", "icedtea.mp4@27.2", 50, ""), (1, "V", "b_e2_0.mp4@2.36", 50, ""), (-0.31, "V", "coffee.mp4@3.4", 50, "caplow")]),          # main: was an EMPTY 0.31 s card          # GLITCH 2026-12-06: lemon@9.9 (0.42 s of blurred pan) dropped for PACE; bite file 4.17 s ran 0.27 s past its end (frozen) -> the callback card starts in the pause
    # CALLBACK ENDING - the man who never called; the hook's own pictures; music stops dead on the last word
    ("n11", [(.40, "P", "paper.jpg", 50, "wcard:#FACC27:The_man_who_never_called,"), (.30, "V", "looking.mp4@4.6", 50, "caplow"), (.30, "V", "dashnum.mp4@0.5", 50, "")]),
    ("e1", [(-0.85, "V", "b_e1_0.mp4@0", 50, ""), (1, "V", "kevin.mp4@3.7", 50, "")]),
    ("end", [(1, "V", "kevin.mp4@4.55", 50, "")]),
]
PC = {"paper.jpg": ""}
for _seg, _parts in PLAN:          # a credit on every shot of his clips (the engine matches the exact "clip.mp4@offset" string)
    for _p in _parts:
        _c = _p[2].split(".mp4")[0]
        if _p[1] == "V" and _c in _CR:
            PC[_p[2]] = _CR[_c]
MUSIC_CUES = [("level", 0.0, -9), ("thin", 0.0, "c3c.end"), ("cut", "c3c.end"),          # cold open: thin and low, then dead
              ("return", "n1", 0),          # FIX: no musicshape boom (IMPACTS already hits the name at 6.28)                                  # the reveal: boom, the music drops in
              ("thin", "n2", "b2.end"), ("level", "n2", -3), ("level", "b2", -14),          # backstory thin, nearly out under the detox
              ("cut", "b3"), ("return", "n3", 0), ("boom", "n3"),                          # "fresh start in prison" in silence, back on the turn
              ("level", "m1", -6), ("level", "n10", 0), ("level", "e2", -4),               # under the real street audio and his last lines
              ("gap", "n11", 0.35), ("cut", "e1.end")]          # FIX: no extra sub (IMPACTS hits the last word)              # a breath before the callback, dead stop on "him"
MUSIC_AUTO = True
GEO = {}

SNAPSYNC = False          # in-points hand-synced by _syncfix.py: the engine must not shift them again (review 2026-12-06)
