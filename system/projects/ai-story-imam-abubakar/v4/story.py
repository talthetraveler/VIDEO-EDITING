# V4 2026-12-15 (glitch-gate rebuild, REBUILD-BRIEF-2026-12-15.md; Frame.io SCHEDULED had V3, 62.87 s). Scan of the V3 render:
# the gate refused b1 (source cut at file 6.367 inside the played 0-6.45) -> gap after b1 .25 -> .08 so the bite ends 0.09 s
# before the cut; cnn_award.jpg -> cnn_award_c.jpg (captions + credit were white text on the article's own text); the end hold played b_b0_0 across its own angle change (file 3.97) for 0.2 s right before the outro -> the
# end is now his smile (imam_smile.jpg, tighter than in n1) held 1.0 s. vo/*.wav copied unchanged from v3 (same voice).
# V3 2026-11-23 night, Tal on v2: 7-8 s and 31 s 'not on his face' (photo x fixed: smile 36, 852 43, think 36, listen 50,
# measured on the 1920 frames), the CNN 262 line 'needs to highlight that and be in the middle' (cnn_262c.jpg), 'Plateau State,
# Nigeria needs to be a map' (geo:NG), captions centred and popping word by word, his gold outro after the render.
# Imam Abubakar Abdullahi: "I did not allow them to harm my guests". V2, 2026-11-23, in the corrected DeployTLV look (LOOK = "deploy";
# AGENT-BRIEF-2026-11-23.md, ai-story-reel.md 0c + RE-STUDIED box). Why v2: v1 had AI paper collage, a windowed A-roll under a dark band,
# whips on most cuts, 52 SFX, narrator over half of it, 73 s and a moral end card.
# v2: his own bites full-bleed (9:16 crops cut in prep, x = 50), real pictures only, hard cuts, every fact with its outlet on screen
# (a CNN headline photo, highlighted, or a credit naming the outlet), hook on his own line, callback over the FIRST picture.
# Script + fact ledger: script.md.
# E = "Chatting with a Hero - Imam Abdulahi", U.S. Embassy Nigeria (YouTube aHvr8BFHVA4). End slate: "COPYRIGHT (c) THE UNITED STATES
#     EMBASSY, ABUJA, NIGERIA". The English voice is the Embassy's as published; his own voice or an interpreter's is NOT established.
# T = Trust TV, 24 Oct 2022 (YouTube 5RAeOP3cV-w). Village pictures only, no speech. Third-party news footage, NOT cleared;
#     a faint centred TRUST TV watermark stays in both T shots.
LOOK = "deploy"
END_HOLD = 1.0          # V4 (12-15c): a 1 s hold on his smile after the last line, then the gold SA outro
E = "A:/CLAUDE WORK/imam/aHvr8BFHVA4.mp4"
T = "A:/CLAUDE WORK/imam/5RAeOP3cV-w.mp4"
CE9 = "crop=608:1080:460:0"         # 9:16 out of the Embassy medium shot; his face moves between 32% and 48% of the width (x 610-920), checked on 2 fps strips of every bite
VOICE = "JBFqnCBsd6RMkjVDRZzb"      # George
SPEED = 1.1
L = [("n1", "That's Imam Abubakar Abdullahi. His guests that day? 262 people, most of them Christian."),
     ("n2", "June 2018, Plateau State, Nigeria. Gunmen attacked the villages around his, and people ran for their lives."),
     ("n3", "He hid them in his mosque and in his own home. When the gunmen came asking for them, he refused to give them up."),
     ("n5", "In 2019, America gave him its International Religious Freedom Award. He died in January 2026."),
     ("n6", "He called them his guests. All 262 of them survived.")]
ON = {"b0": (E, [(253.55, 259.30)], (253.55, 259.95), CE9),          # cold open: "It was a tense moment. But I did not give up, or allow them to harm my guests."
      "b1": (E, [(216.55, 222.75)], (216.55, 223.30), CE9),          # "I beckoned everyone fleeing, both Muslims and Christians, to come in there for protection."
      "b2": (E, [(306.68, 318.05)], (306.68, 318.60), CE9),          # "I prostrated in front of the armed men ... I even began to cry ... asking them to leave. And after a while, they left."
      "b5": (E, [(766.95, 769.85)], (766.95, 770.40), CE9)}          # "God wants us to live together in peace."
CLIPS = {"v_hills": (T, 226.5, 231.5, 1.0, "crop=608:1080:656:0"),     # Plateau hills, Trust TV (no lower third in this span)
         "v_walk": (T, 140.45, 143.8, 1.0, "crop=608:1080:330:0"),      # Nghar village houses, a woman walks past (Trust TV)
         "v_vil": (T, 136.95, 139.45, 1.0, "crop=608:1080:700:0"),       # Nghar village, mud houses and people in the distance (Trust TV; the shot before v_walk)
         "v_imam_c": (E, 240.5, 246.0, 1.0, CE9),                      # the imam talking with his hands (under narration, not a bite we use)
         "v_hero": (E, 72.0, 74.6, 1.0, "crop=608:1080:214:0")}        # the Embassy's own "Chatting with a HERO" title card, the imam on the left
SEQ = [("b0", .25), ("n1", .20), ("n2", .20), ("b1", .08), ("n3", .20), ("b2", .30), ("n5", .25), ("b5", .35), ("n6", .30)]
TEXT = {
    "b0": "It was | a tense *moment. | But I did not | *give up, | or allow them | to harm | my *guests.",
    "n1": "That&rsquo;s Imam | Abubakar Abdullahi. | His guests | that day? | *262 people, | most of them | *Christian.",
    "n2": "June 2018, | Plateau State, | Nigeria. | Gunmen attacked | the villages | around his, | and people ran | for their *lives.",
    "b1": "I beckoned | everyone fleeing, | both *Muslims | and *Christians, | to come in there | for *protection.",
    "n3": "He hid them | in his *mosque | and in his | own *home. | When the gunmen | came asking | for them, | he *refused | to give them up.",
    "b2": "I prostrated | in front of | the armed men, | pleading | for the *lives | of those | being sheltered. | I even began | to *cry, | wailing | and rolling | on the ground, | asking them | to leave. | And after a while, | they *left.",
    "n5": "In 2019, | America gave him | its International | Religious | *Freedom Award. | He died | in January 2026.",
    "b5": "God wants us | to live *together | in *peace.",
    "n6": "He called them | his *guests. | All *262 of them | survived.",
}
EMB = "U.S. EMBASSY NIGERIA"
TTV = "TRUST TV, 2022"
CNN = "SOURCE: CNN, 18 JULY 2019"
CREDIT = {"X": EMB}
BITECREDIT = {"b0": EMB, "b1": EMB, "b2": EMB, "b5": EMB}
PC = {"imam_smile.jpg": "IMAM ABUBAKAR ABDULLAHI &middot; " + EMB,
      "cnn_262.jpg": CNN,
      "cnn_262c.jpg": CNN,
      "jos_hills.jpg": "MAP: NATURAL EARTH &middot; GEOBOUNDARIES (CC BY 4.0)",
      "v_hills.mp4@0": "23 JUNE 2018: CNN &middot; PLATEAU STATE, " + TTV,
      "v_walk.mp4@0": "NGHAR VILLAGE &middot; " + TTV,
      "v_vil.mp4@0": "NGHAR VILLAGE &middot; " + TTV,
      "imam_852.jpg": "IMAM ABUBAKAR ABDULLAHI &middot; " + EMB,
      "v_imam_c.mp4@0": CNN,
      "imam_think.jpg": "SOURCE: CNN, QUOTING AMB. SAM BROWNBACK",
      "v_hero.mp4@0": "&ldquo;CHATTING WITH A HERO&rdquo; &middot; " + EMB,
      "cnn_award.jpg": CNN,
      "cnn_award_c.jpg": CNN,          # V4: the article card on its own blurred page (like cnn_262c) - the captions sat on the article text
      "imam_listen.jpg": "DIED JANUARY 2026 &middot; SOURCE: THEPOINTNG, 16 JAN 2026",
      "b_b0_0.mp4@0.04": "262 SAVED &middot; SOURCE: CNN, 2019 &middot; WIKIPEDIA"}
# Shares: a negative number is a fixed length in seconds, a positive one shares what is left. x = object-position % (numeric = full-bleed).
# imam_*.jpg are 1920x1080 Embassy frames: x puts his face mid-frame (smile 12, think 9, listen 19; face measured on the frames).
PLAN = [
    ("b0", [(1, "V", "b_b0_0.mp4@0", "tall50", "z0.7 tag:IMAM ABUBAKAR ABDULLAHI")]),          # 12-16 face gate: full frame his head (hair to y ~170) sat under the name chip (y 240-316); the 9:16 clip has no room to slide sideways -> the approved picture-in-blur window for this bite only, z0.7, so his head starts below y 460
    ("n1", [(-2.05, "P", "imam_smile.jpg", 36, ""), (-1.10, "P", "imam_852.jpg", 43, ""), (1, "P", "cnn_262c.jpg", 50, "")]),          # cuts land before "His" (2.14) and "262" (3.22)
    ("n2", [(-2.62, "P", "jos_hills.jpg", 50, "geo:NG"), (-2.50, "V", "v_walk.mp4@0", 50, ""), (1, "V", "v_vil.mp4@0", 50, "")]),          # cuts before "Gunmen" (2.70) and "people" (5.24)
    ("b1", [(1, "V", "b_b1_0.mp4@0", 50, "")]),
    ("n3", [(-2.50, "V", "v_imam_c.mp4@0", 50, ""), (1, "P", "imam_think.jpg", 36, "")]),          # cut before "When" (2.58)
    ("b2", [(1, "V", "b_b2_0.mp4@0", 50, "")]),
    ("n5", [(-1.9, "V", "v_hero.mp4@0", 50, ""), (-2.1, "P", "cnn_award_c.jpg", 50, ""), (1, "P", "imam_listen.jpg", 50, "")]),
    ("b5", [(1, "V", "b_b5_0.mp4@0", 50, "")]),
    ("n6", [(1, "V", "b_b0_0.mp4@0.04", 50, "")]),
    ("end", [(1, "P", "imam_smile.jpg", 34, "z1.25")]),          # V4: was b_b0_0@3.76, which crossed the source angle change at file 3.97
]

GEO = {"NG": {"box": (-20, 42, -12, 32), "view0": (14, 8, 62), "view1": (8.8, 9.4, 12.5), "lines": ["nga_adm1.geojson"],
              "ring": [("countries.geojson", "NAME", "Nigeria")], "hl": [("nga_adm1.geojson", "shapeName", "Plateau")],
              "labels": [("PLATEAU STATE", 9.4, 7.95, 62), ("NIGERIA", 7.6, 11.9, 84)]}}
