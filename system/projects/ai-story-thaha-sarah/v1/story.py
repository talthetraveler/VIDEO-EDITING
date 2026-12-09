# Thaha Ibrahim and Sarah Cohen, Kochi: a Muslim man who keeps a Jewish woman's Shabbat. V1, 2026-12-05.
# Tal: "find a story similar ... kindness or hopeful moments ... find the footage" after two references (@bolt.motivation DgLqSBnuVA5,
# @nobilmotivique DS-Viv5jv9Z): an AI narrator over the REAL footage of the story, the real people say the turn and the ending.
# Built like Yossi Uzan (format B), every speaker ON CAMERA in sync (Tal's rule from Flight 1073). Facts: script.md. NOT cleared, credited.
#   S1 = _Rb4EQGgHlw  101India, "The Last Jews of Cochin: Sarah Cohen" (2017, 1080p) with official English subtitles (s101.en.srt)
#   AP = 4jzvJeV4rOU  AP Archive, Kochi, 20-21 May 2026 (360p): Thaha on camera, Malayalam, AP's own English translation
#   EJ = alanxIRdMt0  DejaVue Film Productions, "Echoes of Jew Town" trailer: Thaha and the embroidery today
W = "A:/CLAUDE WORK/thaha/"
S1, AP, EJ = W + "_Rb4EQGgHlw.mp4", W + "4jzvJeV4rOU.mp4", W + "alanxIRdMt0.mp4"
LOGO = "delogo=x=1700:y=15:w=180:h=190"          # 101India's corner logo, softened
def S9(x0): return f"crop=506:900:{x0}:180"          # 9:16 below the 101India logo
TWO = LOGO + ",crop=1382:1036:538:44"          # the two-shot (Sarah left, Thaha right) for band mode
TWO_LABEL = LOGO + ",delogo=x=1395:y=528:w=520:h=112:enable='lt(t,4.45)',crop=1382:1036:538:44"          # + the burned 'Thaha Ibrahim' label (54-59 s)
APB = "crop=420:315:165:40"          # AP 640x360: Thaha, clear of the AP bug top right
GOLD = "#E0B056"          # Tal 2026-12-05: "look at the captions on the top [of my Arno video] ... copy that kind of captions color" (sampled rgb 224,176,86)
NO_GLOW = True
CAPLOOK = "arno"          # Tal 2026-12-05: "look at the captions he did on the top. Let's copy the same color, same everything" (Arno & Mubin title block)
LOOK = "deploy"
VOICE = "JBFqnCBsd6RMkjVDRZzb"      # George
SPEED = 1.1
L = [("h1", "This Muslim man"),
     ("h2", "and this Jewish woman"),
     ("h3", "from India were family for thirty-seven years."),
     ("h4", "She died years ago. But every week, he still lights her Shabbat candles. This is their story."),
     ("n1", "Sarah Cohen was one of the last Jews of Kochi, in southern India."),
     ("n2", "In 1982, Thaha Ibrahim, a young Muslim man, started working in her embroidery shop."),
     ("n3", "Before her husband died, he asked Thaha to take care of her. They had no children. So he did."),
     ("n4", "He made sure she could keep Shabbat and eat kosher, the way she always had."),
     ("n5", "Sarah died in 2019. Today, Thaha runs her shop."),
     ("n6", "Thaha is Muslim. And when people ask him why,")]
# Bites, every one ON CAMERA in sync. Edges on 100 ms RMS reads (silence -40 dB and below).
ON = {"d1": (S1, [(54.55, 59.80), (78.85, 83.30)], (54.55, 59.80), TWO_LABEL),     # Malayalam (101India subs): "A goyim (non-Jew) is not supposed to recite the Torah. But I can find the page for you." + "Ok, then recite. But don't forget, I'm the goyim who found the page for you"
      "t3": (AP, [(248.85, 260.98)], (248.85, 260.98), APB),                         # Malayalam (AP translation): "I make an effort not to break the customs she maintained. So, I light the candles on Shabbat and close the shop on Saturday. I do that today just as it happened when Sarah aunty was alive."
      "t4": (AP, [(279.15, 282.65), (285.80, 294.40)], (279.15, 282.65), APB)}       # "I follow Islam." + (the line about fighting between Jews and Muslims is cut) "Then, why do I do this, some may ask. But this is not about religion. This is about human connection; this is about the lives of two humans."
BITELANG = {"d1": "ml", "t3": "ml", "t4": "ml"}
CLIPS = {"pop_th": ("pop_th.mp4", 0, 2.13, 1.0),          # V2 hook: Thaha cut out, pops onto his Jew Town street (_pop/make_pop.sh, Tal's Arno & Mubin pop-in)
         "pop_sa": ("pop_sa.mp4", 0, 2.13, 1.0),          # V2 hook: Sarah cut out (laughing, 101India 59.4 s), pops in under the Shalom sign
         "candles": (S1, 257.90, 260.50, 1.0, S9(1380)),          # Sabbath candles burning in Sarah's home (source cuts 257.79 / 260.62)
         "couple": (S1, 25.05, 28.25, 1.0, S9(900)),             # an old photo of Sarah and her husband Jacob
         "young": (S1, 31.25, 33.15, 1.0, S9(1250)),             # Sarah young
         "sarah": (S1, 83.95, 88.40, 1.0, "crop=607:1080:640:0"),             # Sarah today, close (2017)
         "sign": (S1, 106.45, 110.55, 1.0, "crop=607:1080:1085:0"),             # the Shalom sign over the shop
         "thaha": (S1, 123.05, 128.65, 1.0, S9(700)),            # Thaha, 2017
         "hands": (S1, 211.30, 216.95, 1.0, LOGO + ",crop=1382:1036:538:44"),   # Thaha holding Sarah's hand on her bed
         "visit": (S1, 141.75, 146.00, 1.0, S9(1200)),           # a visitor with Sarah
         "glasses": (S1, 319.80, 322.65, 1.0, LOGO + ",crop=1382:1036:0:44"),         # Thaha fixing Sarah's glasses
         "d1b": (S1, 78.85, 83.30, 1.0, TWO),                    # the second half of the prayer exchange, in sync
         "embroid": (EJ, 47.25, 49.50, 1.0, "crop=506:900:700:150"),   # embroidery today (trailer; source cuts 47.17 / 49.57)
         "photo": (EJ, 66.85, 72.60, 1.0, "crop=506:900:700:150"),     # Sarah's photo on the embroidery table today
         "thaha2": (EJ, 58.50, 63.90, 1.0, "crop=506:900:800:150"),   # Thaha today (trailer; source cuts 58.40 / 63.97)
         "shutter": (S1, 288.45, 291.45, 1.0, S9(700)),          # Jew Town alley and shop shutters (source cuts 288.33 / 291.54)
         "bed": (S1, 260.70, 264.10, 1.0, LOGO + ",crop=1382:1036:400:44"),   # Thaha and Sarah side by side on her bed
         "emb2": (EJ, 7.40, 8.70, 1.0, "crop=506:900:700:150"),   # drawing the embroidery pattern (trailer)
         "emb3": (EJ, 79.10, 80.45, 1.0, "crop=506:900:700:150"),   # a woman at the embroidery table today (trailer; source cuts 79.03 / 80.53)
         "photo2": (EJ, 72.75, 75.40, 1.0, "crop=506:900:1100:120"),  # Sarah's photo on the embroidery table (trailer; source cuts 72.67 / 75.50)
         "bed2": (S1, 60.10, 63.10, 1.0, TWO),   # Thaha and Sarah laughing together (same two-shot as the prayer, after the name label is gone at 59 s)
         "t4b": (AP, 285.80, 294.38, 1.0, APB)}                  # his second line, in sync
SEQ = [("h1", .05), ("h2", .15), ("h3", .15), ("h4", .25), ("n1", .15), ("n2", .15), ("n3", .20), ("d1", .25), ("n4", .15), ("n5", .15), ("t3", .25), ("n6", .10), ("t4", .30)]
WHO = {"d1": "THAHA IBRAHIM &amp; SARAH COHEN &middot; KOCHI, 2017", "t3": "THAHA IBRAHIM &middot; KOCHI, 2026"}
TEXT = {
    "h1": "This *Muslim man",
    "h2": "and this *Jewish woman",
    "h3": "from India | were family | for *37 years.",
    "h4": "She died | years ago. | But every week, | he still lights | her *Shabbat candles. | This is *their story.",
    "n1": "Sarah Cohen | was one of | the last Jews | of *Kochi, | in southern India.",
    "n2": "In 1982, | Thaha Ibrahim, | a young Muslim man, | started working | in her | *embroidery shop.",
    "n3": "Before her husband died, | he asked Thaha | to take care of her. | They had | no children. | So he *did.",
    "d1": "A non-Jew | is not supposed | to recite | the *Torah. | But I can | find the page | for you. | Okay, | then recite. | But don&rsquo;t forget, | I&rsquo;m the non-Jew | who *found the page | for you.",
    "n4": "He made sure | she could keep | *Shabbat | and eat kosher, | the way | she always had.",
    "n5": "Sarah died | in 2019. | Today, | Thaha runs | her *shop.",
    "t3": "I make an effort | not to break | the customs | she kept. | So I light | the candles | on *Shabbat, | and close the shop | on Saturday, | just as | when Sarah aunty | was *alive.",
    "n6": "Thaha is Muslim. | And when people | ask him *why,",
    "t4": "I follow Islam. | Why do I do this, | some may ask. | But this is not | about *religion. | This is about | human connection, | the lives | of *two humans.",
}
O1 = "101INDIA, 2017"
APC = "AP ARCHIVE, MAY 2026"
EJC = "ECHOES OF JEW TOWN &middot; DEJAVUE FILMS"
CREDIT = {"X": "", "V": ""}
BITECREDIT = {"d1": O1, "t3": APC, "t4": APC}
PC = {"paper.jpg": ""}
for c_, cr_ in [("pop_th", "THAHA IBRAHIM &middot; " + EJC), ("pop_sa", "SARAH COHEN &middot; " + O1), ("candles", O1), ("couple", "SARAH AND JACOB COHEN &middot; " + O1), ("young", O1), ("sarah", "SARAH COHEN &middot; " + O1), ("sign", "JEW TOWN, KOCHI &middot; " + O1),
                ("thaha", "THAHA IBRAHIM &middot; " + O1), ("hands", O1), ("visit", O1), ("glasses", O1), ("d1b", O1), ("embroid", EJC), ("photo", EJC), ("t4b", APC), ("thaha2", "THAHA IBRAHIM &middot; " + EJC), ("shutter", "JEW TOWN, KOCHI &middot; " + O1), ("bed", O1), ("emb2", EJC), ("emb3", EJC), ("photo2", "SARAH COHEN &middot; " + EJC), ("bed2", O1)]:
    PC[f"{c_}.mp4@0"] = cr_
PLAN = [
    ("h1", [(1, "V", "pop_th.mp4@0", 50, "captop")]),
    ("h2", [(1, "V", "pop_sa.mp4@0", 50, "pop1 captop")]),
    ("h3", [(1, "V", "hands.mp4@0", "band", "")]),
    ("h4", [(.30, "V", "sarah.mp4@0", 50, ""), (.35, "V", "candles.mp4@0", 50, ""), (.35, "V", "glasses.mp4@0", "band", "")]),
    ("n1", [(.40, "V", "young.mp4@0", 50, "caplow"), (.60, "P", "paper.jpg", 50, "geo:KOCHI cuts:cut_in captop")]),
    ("n2", [(.45, "V", "thaha.mp4@0", 50, "caplow"), (.55, "V", "sign.mp4@0", 50, "")]),
    ("n3", [(.55, "V", "couple.mp4@0", 50, "caplow"), (.45, "V", "bed.mp4@0", "band", "")]),
    ("d1", [(-5.25, "V", "b_d1_0.mp4@0", "band", ""), (1, "V", "d1b.mp4@0", "band", "")]),
    ("n4", [(-1.25, "V", "emb2.mp4@0", 50, ""), (-2.20, "V", "embroid.mp4@0", 50, ""), (1, "V", "emb3.mp4@0", 50, "")]),
    ("n5", [(.5, "V", "photo2.mp4@0", 50, ""), (.5, "V", "photo.mp4@0", 50, "caplow")]),
    ("t3", [(-4.0, "V", "b_t3_0.mp4@0", "band", ""), (-2.9, "V", "shutter.mp4@0", 50, ""), (1, "V", "b_t3_0.mp4@6.9", "band", "")]),
    ("n6", [(1, "V", "thaha2.mp4@0", 50, "caplow")]),
    ("t4", [(-3.50, "V", "b_t4_0.mp4@0", "band", ""), (-3.4, "V", "t4b.mp4@0", "band", ""), (-2.6, "V", "bed2.mp4@0", "band", ""), (1, "V", "t4b.mp4@6.0", "band", "")]),
    ("end", [(1, "V", "candles.mp4@0.6", 50, "z1.5")]),
]
GEO = {"KOCHI": {"box": (62, 92, 2, 30), "view0": (79, 16, 34), "view1": (76.4, 10.6, 14.0), "lines": [],
                 "hl": [("countries.geojson", "NAME", "India")], "labels": [("KOCHI", 76.27, 9.93, 66), ("INDIA", 78.6, 12.3, 58)]}}
