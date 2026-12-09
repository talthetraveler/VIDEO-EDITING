# MD Motivator (Zachery Dereniowski) - AI creator explainer, V1, 2026-12-05. Tal: "a high quality AI explainer video ... about MD
# Motivator ... similar to ... all the AI explainer videos that you've studied" (look E, @theobsession person-explainer: his own
# clips + literal B-roll + proof screens + his real voice on the turns). Research + sources: A:/CLAUDE WORK/mdmotivator/RESEARCH.md,
# clips.md; fact ledger: script.md. Avoided (RESEARCH.md): the Tory Lanez call, the 2021 vaccination hug videos, his darkest Divot
# passage, the conflicting $5M/$10M money claims. Look: Tal's Arno captions (middle of frame), blurred strips over his own burned captions.
M = "A:/CLAUDE WORK/mdmotivator/"
CL, BI, LG = M + "clips/", M + "bites/", M + "long/"
MAURY_LO = LG + "1HTp8woprck.mp4"           # On Par with Maury Povich, 2025-08-25 (480p full)
_BLN = [0]
def BL(y0, h, extra=""):          # blur his own burned-in caption strip (y0, h as fractions of height) so only our caption reads
    _BLN[0] += 1; n = _BLN[0]          # unique pad labels, so two strips can chain in one filter
    s = f"split[a{n}][b{n}];[b{n}]crop=iw:ih*{h}:0:ih*{y0},gblur=sigma=22:steps=2[c{n}];[a{n}][c{n}]overlay=0:main_h*{y0}"
    return (extra + "," + s) if extra else s
MAURY_HI = "crop=608:1080:796:0"           # 1080p Maury sections: his face at ~57% of width
MAURY_BAND = "crop=640:480:167:0"          # 480p full episode, 4:3 around him (band mode)
LOOK = "deploy"
# V3 (Tal 2026-12-05: "start with the 30 seconds where he's speaking about that ... then that's MD Motivator ... then explain how
# he got millions of views ... like the other AI videos you've seen, especially Deploy"). Full recipe from formats/ai-explainer.md:
# cold open on his own voice, music silent until the name reveal (boom + drop-in), word-on-the-word captions with blur-in, red
# word cards on the turns, counters in the caption slot over the famous clips with a sub-drop each, a music cut before the ending.
NO_GLOW = True
# V4 (Tal on V3: "not like the Deploy. It's way too long. The Deploy only does 5 or 6 seconds [of him talking]. Like the captions
# ... the glitch at 2 s, 30 minutes gets cut out ... at 50 s, 20 million views - move that lower, maybe pop that in").
# Deploy look: a 4 s cold open of his line, two-tier captions (small line + CAPS key word 1.8x, dark box, y 0.47 / 0.69 on a
# talking face, blur-in), a counter that pops for 20 million, fast cuts, ~58 s.
CAPLOOK = "rolefont"          # V5, Tal: "you don't need to copy Deploy, copy Founded and all the other ones" - Founded's one-line two-font caption
CAPBLUR = True
# (V4 Deploy caption settings retired in V5)
WCARD_FS = 96
VOICE = "JBFqnCBsd6RMkjVDRZzb"      # George
SPEED = 1.1
L = [("n1", "That's Zach. A med student, crying in the rain in Sydney. Today, ten million people follow him as MD Motivator."),
     ("n2", "So how did he get here?"),
     ("n3", "That night, he posted a TikTok, hoping to find one friend."),
     ("n4", "A year later, he quit medical school and stood in a mall, blindfolded, with a sign: hug me."),
     ("n5", "Then a viewer handed him a hundred dollars. Give it to someone."),
     ("n6", "That became the formula. He plays the one in need, and pays back whoever helps."),
     ("n7", "A kid's chocolate box."),
     ("n8", "A thousand-dollar pizza."),
     ("n9", "A homeless man's bike."),
     ("n10", "But he never found the two women from that night."),
     ("n11", "They have no idea what they started.")]
MH = BI + "maury_140-210.mp4"
ON = {"c4": (MH, [(53.60, 58.00)], (53.60, 58.00), MAURY_HI),          # one camera shot: "and they sat on the wet cement and listened to a stranger for 30 minutes"
      "b1": (MAURY_LO, [(413.46, 415.62)], (413.46, 415.62), MAURY_BAND),   # "I had 20 million views the first video overnight"
      "m4": (CL + "STBoQf5kBEQ.mp4", [(19.68, 23.77)], (19.68, 23.77), BL(0.63, 0.10)),     # "So I took his hundred bucks and then I gave it away."
      "m5": (MAURY_LO, [(272.26, 275.40)], (272.26, 275.40), MAURY_BAND)}  # "I've never reconnected with those two women that night."
BITELANG = {}
CLIPS = {"aiden": (CL + "tB5oys5uHBA.mp4", 18.6, 23.4, 1.0, BL(0.50, 0.16)),
         "candle": (CL + "Phhr9k84ics.mp4", 0.4, 5.4, 1.0, BL(0.17, 0.10)),
         "hugme": (CL + "lyykM2U7kP0.mp4", 0.0, 1.95, 1.0),
         "rainsign": (CL + "Pflqj88BrzI.mp4", 0.5, 6.5, 1.0, BL(0.17, 0.13)),
         "pizza": (CL + "LFm6_cQ4j1E.mp4", 0.0, 3.4, 1.0, BL(0.58, 0.12)),
         "bike": (CL + "IsfcSvnjekc.mp4", 44.9, 48.4, 1.0, BL(0.58, 0.11)),
         "michael": (CL + "CcyT0e_lYrb.mp4", 38.2, 43.4, 1.0, BL(0.61, 0.12)),
         "dollar": (CL + "dk_2oZwEiSM.mp4", 2.0, 8.0, 1.0, BL(0.60, 0.13)),
         "taco": (CL + "6EFPKUENRMs.mp4", 30.0, 36.0, 1.0, BL(0.52, 0.12)),
         "brienna": (CL + "DOkA3FmgMQH.mp4", 96.0, 102.0, 1.0, BL(0.56, 0.10)),
         "kygo": (CL + "DdbdeE_KjQ2.mp4", 96.0, 101.0, 1.0, BL(0.53, 0.10)),
         "profile": ("md_profile.mp4", 0, 3.2, 1.0)}
SEQ = [("c4", .30), ("n1", .10), ("n2", .20), ("n3", .10), ("n4", .10), ("b1", .20), ("n5", .10), ("m4", .20), ("n6", .10),
       ("n7", .05), ("n8", .05), ("n9", .25), ("n10", .10), ("m5", .20), ("n11", .30)]
WHO = {"c4": "ZACH &middot; MD MOTIVATOR"}
TEXT = {
    "c4": "And they sat | on the wet *cement | and listened | to a *stranger | for *30 minutes.",
    "n1": "That&rsquo;s *Zach. | A med student, | crying | in the *rain | in Sydney. | Today, | *10 million | people follow him | as *MD Motivator.",
    "n2": "So how | did he get *here?",
    "n3": "That night, | he posted | a *TikTok, | hoping to find | *one friend.",
    "n4": "A year later, | he quit | *medical school | and stood | in a mall, | *blindfolded, | with a sign: | *hug me.",
    "b1": "~I had 20 million views | the first video overnight",
    "n5": "Then a viewer | handed him | a *hundred dollars. | Give it | to someone.",
    "m4": "So I took | his hundred bucks | and then | I *gave it away.",
    "n6": "That became | the *formula. | He plays | the one | in *need, | and pays back | whoever *helps.",
    "n7": "A kid&rsquo;s | chocolate box.",
    "n8": "A thousand-dollar | pizza.",
    "n9": "A homeless man&rsquo;s | bike.",
    "n10": "But he never found | the *two women | from that *night.",
    "m5": "And I&rsquo;ve never | *reconnected | with those *two women | that night.",
    "n11": "They have | no idea | what they *started.",
}
CREDIT = {"X": "", "V": ""}
MP = "ON PAR WITH MAURY POVICH"
BITECREDIT = {"c4": MP, "b1": MP, "m4": "1 BILLION FOLLOWERS SUMMIT", "m5": MP}
MD = "@MDMOTIVATOR"
PC = {"paper.jpg": "", "g_online.jpg": "AI IMAGE", "g_knee.jpg": "AI IMAGE", "g_rain.jpg": "AI IMAGE", "g_cement.jpg": "AI IMAGE"}
for c_, cr_ in [("aiden", MD + " &middot; 171M VIEWS"), ("candle", MD + ", 2021"), ("hugme", MD), ("rainsign", MD + ", 2021"), ("pizza", MD + " &middot; 140M VIEWS"),
                ("bike", MD + " &middot; 76M VIEWS"), ("michael", MD + " &middot; HARLEM, 2022"),
                ("dollar", MD + ", 2021"), ("taco", MD + " &middot; 96M VIEWS"), ("brienna", MD + ", 2025"), ("kygo", MD + ", 2026"), ("profile", "")]:
    PC[f"{c_}.mp4@0"] = cr_
PLAN = [
    ("c4", [(-2.5, "V", "b_c4_0.mp4@0", 50, ""), (-1.1, "P", "g_cement.jpg", 50, ""), (1, "V", "b_c4_0.mp4@3.6", 50, "")]),
    ("n1", [(-0.22, "V", "candle.mp4@1.0", 50, ""), (-0.22, "V", "b_c4_0.mp4@1.5", 50, ""), (-0.22, "V", "b_m4_0.mp4@0.5", 50, ""), (-0.22, "V", "hugme.mp4@0.3", 50, ""), (.35, "P", "g_rain.jpg", 50, ""), (.25, "P", "g_online.jpg", 50, ""), (.4, "V", "profile.mp4@0", 50, "nocap")]),          # Founded: 4 portraits of the subject, ~5 frames each, on the name
    ("n2", [(1, "P", "paper.jpg", 50, "wcard:#FACC27")]),          # Tal: "Deploy colours are orange, Social Accords is yellow"
    ("n3", [(-0.8, "P", "paper.jpg", 50, "wcard:#FACC27:That_night"), (.5, "P", "g_online.jpg", 50, ""), (.5, "V", "candle.mp4@0", 50, "")]),
    ("n4", [(-0.8, "P", "paper.jpg", 50, "wcard:#FACC27:A_year_later"), (.3, "P", "g_knee.jpg", 50, ""), (.3, "V", "rainsign.mp4@3.0", 50, ""), (.4, "V", "hugme.mp4@0", 50, "nocap")]),
    ("b1", [(1, "V", "b_b1_0.mp4@0", "band", "count:cap||0..20,000,000|_views")]),
    ("n5", [(-0.75, "P", "paper.jpg", 50, "wcard:#FACC27"), (.34, "V", "dollar.mp4@3.0", 50, ""), (.33, "V", "brienna.mp4@0", 50, ""), (.33, "V", "taco.mp4@3.0", 50, "")]),
    ("m4", [(-1.7, "V", "b_m4_0.mp4@0", 50, ""), (-1.0, "V", "pizza.mp4@1.5", 50, ""), (1, "V", "b_m4_0.mp4@2.7", 50, "")]),
    ("n6", [(.25, "V", "rainsign.mp4@0", 50, ""), (.25, "V", "dollar.mp4@0", 50, ""), (.25, "V", "taco.mp4@0", 50, ""), (.25, "V", "kygo.mp4@0", 50, "")]),
    ("n7", [(1, "V", "aiden.mp4@1.0", 50, "count:cap||0..171,000,000|_views")]),
    ("n8", [(1, "V", "pizza.mp4@0", 50, "count:cap||0..140,000,000|_views")]),
    ("n9", [(1, "V", "bike.mp4@0", 50, "count:cap||0..76,000,000|_views")]),
    ("n10", [(-0.8, "P", "paper.jpg", 50, "wcard:#FACC27"), (.34, "P", "g_rain.jpg", 50, ""), (.33, "V", "rainsign.mp4@1.0", 50, ""), (.33, "P", "g_cement.jpg", 50, "")]),
    ("m5", [(1, "V", "b_m5_0.mp4@0", "band", "")]),
    ("n11", [(.35, "V", "michael.mp4@1.5", 50, ""), (.3, "V", "kygo.mp4@2.0", 50, ""), (.35, "P", "g_rain.jpg", 50, "z1.5")]),
    ("end", [(1, "P", "g_rain.jpg", 50, "")]),
]
MUSIC_CUES = [("boom", "n1"), ("thin", "n3", "n4.end"), ("return", "b1", 0), ("level", "n6", -3), ("level", "n7", -2.5), ("drop", "n10", "m5.end"), ("return", "n11", 0), ("cut", "n11.end")]          # Founded: full under the hook, thin backstory, drop under the obstacle, return, dead stop on the last word
MUSIC_AUTO = True
GRADE = True
IMPACTS = True
SNAPCUTS = True
PACE = (45, 60)
GEO = {}
