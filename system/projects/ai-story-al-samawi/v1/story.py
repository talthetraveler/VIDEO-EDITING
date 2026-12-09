# Mohammed Al Samawi: "I really believed it". V1, 2026-11-24. REAL-IMAGE STORY (format B), LOOK = "deploy".
# Narrator George + his own real bites. Script, fact ledger, sources: script.md. AI-SHOTS.md lists the two placeholder shots.
# His words, NOT cleared, credited on screen:
#   ICrgxSbe0xA  "Mohammed Al Samawi - The Fox Hunt", Humanity Rising Voices podcast (Zoom talk with Steve Sarowitz, early 2021)
#   OfQBEKgcWOg  "THE FOX HUNT by Mohammed Al Samawi", William Morrow (HarperCollins) book trailer, 2:46
# B-roll added 2026-11-24c (no repeated pictures, LESSONS 261), credited, NOT cleared:
#   OfQBEKgcWOg  trailer 8.7 s (book cover -> photos/foxhunt.jpg), 13.1-14.9 (b/w Yemen still, him with children), 16.6-18.9 (him teaching a class in Yemen),
#                134.0-136.5 (selfie: him with Justin Hefter, Megan Hallahan and a friend, from the trailer's "these people who helped me out")
#   PPMVDzevVK8  "Yemen fishermen face starvation at home or death at sea", AFP News Agency, 31.4-34.0 (fishing boats at Hodeidah harbour, NOT Aden, ~2018)
AFP = "A:/CLAUDE WORK/al-samawi/PPMVDzevVK8.mp4"
LOOK = "deploy"
HR = "A:/CLAUDE WORK/alsamawi/ICrgxSbe0xA.mp4"
WM = "A:/CLAUDE WORK/alsamawi/OfQBEKgcWOg.mp4"
HC = "crop=405:720:418:0"        # Zoom full frame 1280x720: face at ~48% of the width in every bite; name tag (bottom left, x<100) outside. Speaker-switch flicker to Steve at 549 and 857-860 s: bites avoid it
WC = "crop=344:612:468:0"        # trailer: man centred (~51%); burned subtitles sit at y>90% so only the top 85% is kept
VOICE = "JBFqnCBsd6RMkjVDRZzb"   # George
SPEED = 1.1
L = [("n1", "That's Mohammed Al Samawi, from Yemen. Years later, when war came, Jews helped save his life. This is his story."),
     ("n2", "At twenty-three he swapped gifts with a Christian teacher: a Quran for a Bible."),
     ("n3", "Then, in 2015, war reached Yemen. He was trapped in Aden."),
     ("n4", "He wrote to everyone he knew. Four people he barely knew answered: three Jewish, one Christian, from Tel Aviv, San Francisco, Oxford and New York. A fishing boat carried him out."),
     ("n6", "He rebuilt his life in America. He wrote The Fox Hunt, and founded the Abrahamic House, where young people of different faiths live together."),
     ("n7", "He was taught to fear them. They saved his life.")]
ON = {"b0": (HR, [(331.98, 336.30)], (331.90, 336.40), HC),      # hook: "I've been taught that Jews want to kill us. And I really believed on it."
      "b1": (HR, [(537.40, 547.60)], (537.40, 547.65), HC),      # "So I started reading the Torah, but I started reading the Torah mostly because I want to understand why there is such hate. And that's the moment that changed my life."
      "b2": (WM, [(42.38, 48.02)], (42.38, 48.05), WC),          # "Extreme groups surrounded my apartment and I didn't know what to do." (picture is a rubble cutaway with a NYT quote: covered by the placeholder shot)
      "b3": (WM, [(113.90, 119.30)], (113.90, 119.35), WC),      # "In a matter of two weeks, they were able to help me out, escape from them."
      "b5": (WM, [(142.22, 147.40)], (142.22, 147.45), WC)}      # "Small things, just by saying yes, maybe change the whole world."
CLIPS = {"r_class": (WM, 16.6, 18.9, 1.0, "crop=336:596:472:0"),     # cut by hand with prep.py's exact ffmpeg line (prep.py NOT re-run: it would re-cut vo/)
         "r_young": (WM, 13.1, 14.9, 1.0, "crop=336:596:0:0"),
         "r_saved": (WM, 134.0, 136.5, 1.0, "crop=1088:590:96:0"),      # shown "wide": all four faces
         "r_boat": (AFP, 31.4, 34.0, 1.0, "crop=996:560:0:0")}         # above AFP's burned subtitles; shown "wide"
SEQ = [("b0", .08), ("n1", .20), ("n2", .20), ("b1", .30), ("n3", .20), ("b2", .30), ("n4", .20), ("b3", .30), ("n6", .25), ("b5", .45), ("n7", .40)]
WHO = {"b0": "MOHAMMED AL SAMAWI &middot; AUTHOR, THE FOX HUNT"}
TEXT = {
    "b0": "I&rsquo;ve been taught | that *Jews | want to kill us. | And I really | *believed it.",
    "n1": "That&rsquo;s | *Mohammed Al Samawi, | from Yemen. | Years later, | when *war came, | Jews helped | save his *life. | !This is his story.",
    "n2": "At twenty-three | he swapped gifts | with a Christian | teacher: | a *Quran | for a *Bible.",
    "b1": "So I started | reading the *Torah, | mostly because | I wanted to | understand | why there is | such *hate. | And that&rsquo;s the moment | that *changed | my life.",
    "n3": "Then, in *2015, | war reached Yemen. | He was trapped | in *Aden.",
    "b2": "Extreme groups | *surrounded | my apartment | and I didn&rsquo;t know | what to do.",
    "n4": "He wrote | to *everyone | he knew. | Four people | he barely knew | *answered: | three Jewish, | one Christian, | from *Tel Aviv, | San Francisco, | Oxford | and New York. | A *fishing boat | carried him out.",
    "b3": "In a matter | of *two weeks, | they were able | to help me out, | *escape | from them.",
    "n6": "He rebuilt his life | in *America. | He wrote | *The Fox Hunt, | and founded | the *Abrahamic House, | where young people | of different faiths | *live together.",
    "b5": "Small things, | just by | saying *yes, | maybe change | the whole *world.",
    "n7": "!He was taught to fear them. | !They saved his life.",
}
HRCR = "HUMANITY RISING VOICES, 2021"
WMCR = "THE FOX HUNT BOOK TRAILER &middot; WILLIAM MORROW"
CREDIT = {"X": "", "V": ""}
BITECREDIT = {"b0": HRCR, "b1": HRCR, "b2": WMCR, "b3": WMCR, "b5": WMCR}
PC = {"yemen_young.jpg": "MOHAMMED AL SAMAWI IN YEMEN &middot; AISH.COM",
      "portrait.jpg": "MOHAMMED AL SAMAWI &middot; AISH.COM",
      "rescuers.jpg": "WITH HIS FOUR RESCUERS &middot; AISH.COM",
      "ajc_talk.jpg": "AJC SEATTLE, 24 MAY 2018 &middot; AJC.ORG",
      "liberty.jpg": "COURTESY MOHAMMED AL SAMAWI &middot; WTTW, 2018",
      "sanaa.jpg": "OLD CITY MARKET, SANA&rsquo;A &middot; ROD WADDINGTON, CC BY-SA 2.0",
      "aden_port.jpg": "ADEN PORT &middot; T3N60, CC BY-SA 3.0",
      "telaviv.jpg": "TEL AVIV &middot; YNHOCKEY, CC BY-SA 4.0",
      "capitol.jpg": "US CAPITOL, WASHINGTON D.C. &middot; MARTIN FALBISONER, CC BY-SA 3.0",
      "foxhunt.jpg": "THE FOX HUNT &middot; WILLIAM MORROW, 2018",
      "r_class.mp4@0": WMCR, "r_young.mp4@0.1": WMCR, "r_young.mp4@0": WMCR, "r_young.mp4@0.51": WMCR, "r_saved.mp4@0": WMCR,
      "r_boat.mp4@0": "YEMENI FISHING BOATS, HODEIDAH &middot; AFP", "r_boat.mp4@2.11": "YEMENI FISHING BOATS, HODEIDAH &middot; AFP",
      "g_hide.jpg": "ILLUSTRATION &middot; AI IMAGE", "g_boat.jpg": "ILLUSTRATION &middot; AI IMAGE"}
# placeholders g_hide.jpg / g_boat.jpg are STAND-INS until the OpenArt shots in AI-SHOTS.md are generated and dropped into photos/ with the same names
PLAN = [
    ("b0", [(1, "V", "b_b0_0.mp4@0", 50, "")]),
    ("n1", [(-2.1, "P", "yemen_young.jpg", 70, ""), (-2.4, "P", "sanaa.jpg", 50, "geo:YE"), (1, "P", "g_boat.jpg", 50, "")]),
    ("n2", [(1, "P", "portrait.jpg", 40, "")]),
    ("b1", [(-9.55, "V", "b_b1_0.mp4@0", 50, ""), (1, "V", "r_class.mp4@0", 50, "")]),          # the Zoom flips to the host at the very end of the bite: covered ("changed my life": him teaching in Yemen)
    ("n3", [(1, "P", "aden_port.jpg", 50, "geo:ADEN")]),
    ("b2", [(1, "P", "g_hide.jpg", 50, "")]),
    ("n4", [(-5.9, "P", "rescuers.jpg", 50, "flash"), (-3.66, "P", "telaviv.jpg", 50, "geo:IL"), (1, "V", "r_boat.mp4@0", "wide", "")]),          # real Yemeni fishing boats replace the g_boat AI placeholder
    ("b3", [(-0.46, "V", "r_boat.mp4@2.11", "wide", ""), (1, "V", "b_b3_0.mp4@0.46", 50, "")]),          # glitch fix 2026-11-25: the bite's first 0.45 s was another shot (a brick wall); the boat runs on
    ("n6", [(-2.05, "P", "capitol.jpg", 50, "geo:US flash"), (-1.85, "P", "foxhunt.jpg", 50, ""), (1, "P", "ajc_talk.jpg", 50, "")]),
    ("b5", [(-5.12, "V", "b_b5_0.mp4@0", 50, ""), (1, "V", "r_young.mp4@0", 50, "")]),          # glitch fix 2026-11-25: the source cut to a gold title card at 5.14 s; young him starts early instead
    ("n7", [(-1.29, "V", "r_young.mp4@0.51", 50, ""), (1, "V", "r_saved.mp4@0", "wide", "")]),          # "He was taught to fear them" = young him in Yemen; "They saved his life" = him with his rescuers
    ("end", [(1, "V", "r_saved.mp4@1.64", "wide", "")]),          # same selfie continuing (adjacent, not a repeat)
]
GEO = {"YE": {"box": (25, 65, -5, 35), "view0": (45, 15, 45), "view1": (47.5, 15.5, 12), "lines": [],
              "ring": [("countries.geojson", "NAME", "Yemen")], "labels": [("YEMEN", 47.5, 15.8, 84), ("SANA&rsquo;A", 44.2, 15.35, 40)]},
       "ADEN": {"box": (25, 65, -5, 35), "view0": (47, 15, 14), "view1": (45.0, 12.8, 3.2), "lines": [],
                "ring": [("countries.geojson", "NAME", "Yemen")], "labels": [("ADEN", 45.03, 12.78, 70)]},
       "IL": {"box": (20, 50, 20, 40), "view0": (38, 31, 22), "view1": (35.0, 31.5, 3.2), "lines": [],
              "hl": [("countries.geojson", "NAME", "Israel")], "labels": [("ISRAEL", 34.9, 31.0, 62), ("TEL AVIV", 34.78, 32.07, 34)]},
       "US": {"box": (-135, -55, 15, 55), "view0": (-98, 39, 60), "view1": (-77.0, 38.9, 7), "lines": ["us_states.geojson"],
              "hl": [("us_states.geojson", "name", "District of Columbia")], "labels": [("WASHINGTON, D.C.", -77.0, 38.3, 56)]}}
