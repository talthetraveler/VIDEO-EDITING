# Zar the Star & Chef Tova: "I'm a Muslim." "I'm a Jew." V1, 2026-11-24 (AGENT-TASK-2026-11-24b). REAL-IMAGE STORY (format B),
# LOOK = "deploy". Their own voices carry the key lines, George (narrator) joins them up. Script + fact ledger: script.md.
# Their words and pictures are third-party social video, CREDITED ON SCREEN, NOT CLEARED:
#   TT87  TikTok @cheftova 7587110056303299871, 23 Dec 2025 (Zar + Tova together)                 -> b0 (hook) + callback
#   TT65  TikTok @cheftova 7565220754615225630, 25 Oct 2025 ("Us", the two on a couch; silent)
#   TV41  TikTok @cheftova 7641287996209335583, 18 May 2026 (Tova baking; silent)
#   TT18  TikTok @zarthestarcomedy 7618653512250969364, 18 Mar 2026 (Zar on stage)                -> b1
#   TT01  TikTok @zarthestarcomedy 7701741592658464020, 28 Oct 2026 ("Asking girls in Afghanistan their dream day";
#         the speaking voice is an unnamed girl in Afghanistan, Zar listens on screen)            -> b3
#   HS    "Zar The Star | NexusTalk with Nila (Season 2, EP13)", HerStory, YouTube Wu3ePvsoe6k, 22 Aug 2026; downloaded sections
#         hs_1310 = source 21:50-24:10, hs_1620 = 27:00-27:40                                     -> b2, b4
# TikToks are native 1080x1920: no crop where faces move; their burned-in captions are removed with delogo (a soft smear shows
# where they were; LOOK AT IT on the render). HerStory: 9:16 crop, her face at 43-46% of the width on every sampled frame.
LOOK = "deploy"
W = "A:/CLAUDE WORK/zar-tova/"
TT87, TT65, TV41 = W + "7587110056303299871.mp4", W + "7565220754615225630.mp4", W + "tova/7641287996209335583.mp4"
TT18, TT01 = W + "7618653512250969364.mp4", W + "7701741592658464020.mp4"
HS1, HS2 = W + "hs_1310.mp4", W + "hs_1620.mp4"
CHS = "crop=608:1080:556:0"                                   # HerStory medium shot: face x 830-880 of 1920 (fr/hs.jpg)
D87 = "split[a1][b1];[b1]gblur=sigma=40,crop=960:210:60:955,format=yuva420p,geq=lum='p(X,Y)':cb='cb(X,Y)':cr='cr(X,Y)':a='255*min(1,min(min(X,W-X),min(Y,H-Y))/45)'[bl1];[a1][bl1]overlay=60:955"   # feathered soft blur over the TikTok captions (y 1000-1110); delogo streaked and a tight crop put faces under our captions (2026-11-24)
D18 = "delogo=x=40:y=1088:w=1000:h=124"                        # karaoke captions at y 1108-1190; her face moves x 420-720, so no crop
D65 = "delogo=x=200:y=470:w=680:h=190,delogo=x=40:y=1265:w=1000:h=240"   # title 485-650 + subtitles 1285-1485
D41 = "delogo=x=150:y=1220:w=780:h=110"
D01 = "delogo=x=40:y=1430:w=1000:h=140"                        # subtitles ~1450-1540 (first seconds, before the photo overlays start)
F65 = "split[a1][b1];[b1]gblur=sigma=40,crop=780:270:150:430,format=yuva420p,geq=lum='p(X,Y)':cb='cb(X,Y)':cr='cr(X,Y)':a='255*min(1,min(min(X,W-X),min(Y,H-Y))/45)'[bl1];[a1][bl1]overlay=150:430,split[a2][b2];[b2]gblur=sigma=40,crop=1080:320:0:1225,format=yuva420p,geq=lum='p(X,Y)':cb='cb(X,Y)':cr='cr(X,Y)':a='255*min(1,min(min(X,W-X),min(Y,H-Y))/45)'[bl2];[a2][bl2]overlay=0:1225"   # couch clip: both caption bands softened (v1b)
TV85 = W + "tova/7685818888327548191.mp4"
FT = "split[a1][b1];[b1]gblur=sigma=40,crop=1000:170:40:1450,format=yuva420p,geq=lum='p(X,Y)':cb='cb(X,Y)':cr='cr(X,Y)':a='255*min(1,min(min(X,W-X),min(Y,H-Y))/45)'[bl1];[a1][bl1]overlay=40:1450"   # Tova talking: her caption sits on the table
C01 = "crop=682:1213:90:0"                                    # Zar listening, cropped above the news/photo overlays (they start at y 1213)
VOICE = "JBFqnCBsd6RMkjVDRZzb"      # George
SPEED = 1.1
L = [("n1", "That's Zar the Star and Chef Tova, comedians in New York. Together, they're helping girls in Afghanistan get an education."),
     ("n2", "Zar was born in Tajikistan, to an Afghan father."),
     ("n3", "Since 2021, girls in Afghanistan have been banned from secondary school. UNESCO counts two point four million shut out."),
     ("n4", "So in February 2026, she started raising money for the girls. Then she co-founded the Haq Foundation. Haq means a right."),
     ("n5", "Chef Tova became its spokesperson. She met the girls and made videos with them."),
     ("n6", "Zar asked one of the girls about her dream day."),
     ("n7", "This year, ten girls were accepted to schools abroad. Five of them, at a university in Hungary."),
     ("n8", "A Muslim. A Jew. And ten girls on their way to school.")]
# Sound ranges: Groq whisper-large-v3 word timings + a 20 ms RMS read at every edge (script.md). TikTok audio has a constant floor,
# so b0's tail and b3's join are word-timing cuts, not silence cuts: LISTEN to them.
ON = {"b0": (TT87, [(1.78, 4.50)], (1.78, 10.40), D87),                                    # Zar: "I'm a Muslim." Tova: "I'm a Jew." Zar: "We make content together."
      "b1": (TT18, [(0.15, 4.75)], (0.15, 4.95), D18),                                    # "Afghanistan is the only country in the world where women can't get an education."
      "b2": (HS1, [(94.11, 95.39), (97.68, 98.86), (106.84, 108.68)], (94.11, 95.47), CHS),   # "I could never really do anything." + "I didn't have a platform." + "I'm like, you know what? I can do something."
      "b3": (TT01, [(31.40, 35.54), (47.90, 50.36)], (31.40, 35.54)),          # full frame (Tal 2026-11-24: "just use that full frame")                # girl: "I just want to feel the breeze while riding my bicycle early in the morning" + "and go to college and study."
      "b4": (HS2, [(26.50, 27.78)], (26.50, 28.00), CHS)}                                 # "We got this, girls."
CLIPS = {"b2_2": (HS1, 97.68, 98.95, 1.0, CHS),          # second range of b2, played at the offset it is heard (lip sync kept)
         "b2_3": (HS1, 106.84, 108.80, 1.0, CHS),        # third range: the first 0.41 s is the source's own cut to the host (Nila) listening
         "us": (TT65, 0.10, 6.00, 1.0, F65),          # the two of them at the table, later in the same video (the couch clip TT65 had two caption bands, smeared badly)
         "cook": (TV41, 18.00, 21.60, 1.0, D41),        # Tova pouring batter (silent)
         "hs_x": (HS1, 119.40, 124.60, 1.0, CHS),       # Zar talking about the schools (silent cutaway)
         "hs_y": (HS1, 125.50, 130.00, 1.0, CHS),       # Zar, a later moment of the same talk (silent)
         "tova": (TV85, 2.00, 5.00, 1.0, FT),           # Tova talking to camera (silent here)
         "zar_t": (TT87, 1.78, 5.00, 1.0, D87 + ",crop=540:960:67:300"),     # tight single on Zar (cut by hand, prep settings)
         "tova_t": (TT87, 1.78, 5.00, 1.0, D87 + ",crop=540:960:480:300"),   # tight single on Tova
         "ask": (TT01, 0.20, 3.20, 1.0, D01)}           # Zar's own title "Asking girls in Afghanistan their dream day"
SEQ = [("b0", .25), ("n1", .20), ("n2", .15), ("b1", .25), ("n3", .25), ("b2", .30), ("n4", .20), ("n5", .30), ("n6", .10),
       ("b3", .35), ("n7", .25), ("b4", .30), ("n8", .40)]
TEXT = {
    "b0": "!I&rsquo;m a Muslim. | !I&rsquo;m a Jew. | We make content | *together.",
    "n1": "That&rsquo;s | *Zar the Star | and Chef Tova, | comedians | in New York. | Together, | they&rsquo;re helping girls | in Afghanistan | get an *education.",
    "n2": "Zar was born | in *Tajikistan, | to an Afghan | father.",
    "b1": "Afghanistan is | the *only country | in the world | where women | can&rsquo;t get | an *education.",
    "n3": "Since 2021, | girls in Afghanistan | have been banned | from secondary | school. | UNESCO counts | *2.4 million | shut out.",
    "b2": "I could never | really do | *anything. | I didn&rsquo;t have | a *platform. | I&rsquo;m like, | you know what? | I can do | *something.",
    "n4": "So in | February 2026, | she started | raising money | for the girls. | Then she co-founded | the Haq Foundation. | Haq means | a *right.",
    "n5": "Chef Tova | became its | *spokesperson. | She met the girls | and made videos | with them.",
    "n6": "Zar asked | one of the girls | about her | *dream day.",
    "b3": "I just want | to feel | the *breeze | while riding | my bicycle | early in | the morning, | and go to | *college | and study.",
    "n7": "This year, | *ten girls | were accepted | to schools | abroad. | Five of them, | at a university | in *Hungary.",
    "b4": "We got this, | *girls.",
    "n8": "!A Muslim. | !A Jew. | And ten girls | on their way | to *school.",
}
TOVATT = "TIKTOK @CHEFTOVA"
ZARTT = "TIKTOK @ZARTHESTARCOMEDY"
HER = "NEXUSTALK WITH NILA &middot; HERSTORY, 22 AUG 2026"
HAQ = "SOURCE: HAQFOUNDATION.CO"
CREDIT = {"X": ""}
CREDIT.update({"V": ""})
BITECREDIT = {"b0": "ZAR THE STAR &amp; CHEF TOVA &middot; " + TOVATT + ", 23 DEC 2025",
              "b1": "ZAR THE STAR &middot; " + ZARTT + ", 18 MAR 2026",
              "b2": "ZAR THE STAR &middot; " + HER,
              "b3": "A GIRL IN AFGHANISTAN &middot; " + ZARTT + ", 28 OCT 2026",
              "b4": "ZAR THE STAR &middot; " + HER}
PC = {"zar-topsecret-comedy-club.jpg": "ZAR THE STAR &middot; PHOTO: TOP SECRET COMEDY CLUB",
      "zar-haq-team.jpg": "MAP: NATURAL EARTH",
      "girls-classroom-2002.jpg": "ARCHIVE PHOTO, 2002 &middot; ALEJANDRO CHICHERI / WFP, PUBLIC DOMAIN",
      "haq-hyde-park-protest.jpg": "MAP: NATURAL EARTH",
      "haq_def.jpg": HAQ,
      "haq_team_tova.jpg": HAQ + "/TEAM",
      "haq_10girls.jpg": HAQ + "/TRANSPARENCY, 23 OCT 2026",
      "haq_hungary.jpg": HAQ + "/TRANSPARENCY, 23 OCT 2026",
      "us.mp4@0": "ZAR &amp; TOVA &middot; " + TOVATT + ", 25 OCT 2025",
            "cook.mp4@0.75": "CHEF TOVA &middot; " + TOVATT + ", 18 MAY 2026",
      "hs_x.mp4@0": "ZAR THE STAR &middot; " + HER,
      "b2_2.mp4@0": "ZAR THE STAR &middot; " + HER,
      "b2_3.mp4@0": "ZAR THE STAR &middot; " + HER,
      "b2_3.mp4@0.45": "ZAR THE STAR &middot; " + HER, "hs_y.mp4@0": "ZAR THE STAR &middot; " + HER, "tova.mp4@0": "CHEF TOVA &middot; TIKTOK @CHEFTOVA",
      "zar_t.mp4@0": "ZAR THE STAR &middot; " + TOVATT + ", 23 DEC 2025", "zar_t.mp4@0.04": "ZAR THE STAR &middot; " + TOVATT + ", 23 DEC 2025", "tova_t.mp4@0.75": "CHEF TOVA &middot; " + TOVATT + ", 23 DEC 2025", "tova_t.mp4@0.8": "CHEF TOVA &middot; " + TOVATT + ", 23 DEC 2025",
      "duo.jpg": "ZAR THE STAR &amp; CHEF TOVA &middot; HAQ FOUNDATION TEAM PAGE",
      "b_b0_0.mp4@0.75": "ZAR THE STAR &amp; CHEF TOVA &middot; " + TOVATT + ", 23 DEC 2025", "b_b0_0.mp4@0.8": "ZAR THE STAR &amp; CHEF TOVA &middot; " + TOVATT + ", 23 DEC 2025", "b_b0_0.mp4@1.6": "ZAR THE STAR &amp; CHEF TOVA &middot; " + TOVATT + ", 23 DEC 2025",
      "ask.mp4@0": "ZAR THE STAR &middot; " + ZARTT + ", 28 OCT 2026",
      "b_b0_0.mp4@0.04": "ZAR THE STAR &amp; CHEF TOVA &middot; " + TOVATT + ", 23 DEC 2025",
      "b_b0_0.mp4@4.6": "ZAR THE STAR &amp; CHEF TOVA &middot; " + TOVATT + ", 23 DEC 2025",
      "b_b0_0.mp4@6.05": "ZAR THE STAR &amp; CHEF TOVA &middot; " + TOVATT + ", 23 DEC 2025",
      "b_b0_0.mp4@3.9": "ZAR THE STAR &amp; CHEF TOVA &middot; " + TOVATT + ", 23 DEC 2025"}
# Picture plan. Hard cuts only. Every V is full-bleed (numeric x). Shares: negative = fixed seconds, positive = share of the rest.
# Cut points are set on words.json (script.md has the word each cut lands on).
PLAN = [
    ("b0", [(-0.75, "V", "zar_t.mp4@0", 50, ""), (-0.85, "V", "tova_t.mp4@0.75", 50, "pan"), (1, "V", "b_b0_0.mp4@1.6", 50, "tag:ZAR THE STAR &amp; CHEF TOVA")]),          # Tal's Sheikh Musa reel: tight on each speaker, whip pan between them
    ("n1", [(-1.30, "P", "zar-topsecret-comedy-club.jpg", 50, "flash"), (-0.95, "V", "cook.mp4@0.75", 50, ""), (1, "P", "duo.jpg", 50, "")]),          # v1b: the couch clip's burned-in captions could not be hidden cleanly; the two of them, stacked          # cuts before "Chef" (1.34) and "New" (2.22)
    ("n2", [(1, "P", "zar-haq-team.jpg", 50, "geo:TJ")]),
    ("b1", [(1, "V", "b_b1_0.mp4@0", 50, "")]),
    ("n3", [(-2.85, "P", "haq-hyde-park-protest.jpg", 50, "geo:AF"), (-2.05, "P", "girls-classroom-2002.jpg", 40, ""), (1, "P", "g_shut.jpg", 50, "")]),          # v1b: no repeated picture; 2.4 million is the big caption word, not a top number (Tal)
    ("b2", [(-1.28, "V", "b_b2_0.mp4@0", 50, ""), (-1.63, "V", "hs_x.mp4@0", 50, ""), (1, "V", "b2_3.mp4@0.45", 50, "")]),          # v1b: range 1 ends in the 60 ms silence after "anything" (95.36-95.42; was cut mid-word); the joins and the host flash sit under a cutaway
    ("n4", [(-3.30, "V", "hs_y.mp4@0", 50, ""), (1, "P", "haq_def.jpg", 50, "")]),
    ("n5", [(.55, "V", "tova.mp4@0", 50, ""), (.45, "P", "g_call.jpg", 50, "")]),
    ("n6", [(1, "V", "ask.mp4@0", 50, "")]),
    ("b3", [(-1.30, "V", "b_b3_0.mp4@0", 50, ""), (-2.66, "V", "g_bike.mp4@0", 50, ""), (1, "P", "g_college.jpg", 50, "")]),          # the girl's own words, each on its picture
    ("n7", [(-2.80, "P", "g_ten.jpg", 50, ""), (1, "P", "haq-hyde-park-protest.jpg", 50, "geo:HU")]),
    ("b4", [(1, "V", "b_b4_0.mp4@0", 50, "")]),
    ("n8", [(-0.66, "V", "zar_t.mp4@0.04", 50, ""), (-0.78, "V", "tova_t.mp4@0.8", 50, "pan"), (1, "V", "b_b0_0.mp4@1.6", 50, "")]),          # Tal: zoom in on each of them for "A Muslim. A Jew."
    ("end", [(1, "P", "duo.jpg", 50, "z1.5")]),          # 2026-11-25: the end now holds 1.8 s; their talking clip moved its lips with no sound, so the two of them, punched in
]

GEO = {"TJ": {"box": (52, 84, 26, 46), "view0": (68, 36, 40), "view1": (68.5, 36.5, 15),
              "ring": [("countries.geojson", "NAME", "Afghanistan")], "hl": [("countries.geojson", "NAME", "Tajikistan")],
              "labels": [("TAJIKISTAN", 71.0, 39.2, 66), ("AFGHANISTAN", 66.0, 33.2, 56)]},
       "AF": {"box": (50, 80, 22, 42), "view0": (66, 33, 40), "view1": (67.5, 33.8, 12),
              "ring": [("countries.geojson", "NAME", "Afghanistan")], "hl": [("countries.geojson", "NAME", "Afghanistan")],
              "labels": [("AFGHANISTAN", 66.0, 33.0, 72)]},
       "HU": {"box": (2, 38, 38, 56), "view0": (19, 47, 40), "view1": (19.4, 47.2, 9),
              "hl": [("countries.geojson", "NAME", "Hungary")],
              "labels": [("HUNGARY", 19.4, 47.1, 72)]}}
