# V3 2026-12-15 (Montana's Frame.io notes on V5): narration re-voiced in TAL'S VOICE "A" (1:14 "voice is too AI"; his bites untouched),
# every fixed cut re-timed onto the new words (_retime.py). 0:36 "better photos": the two AI placeholders are gone - g_hide (b2) ->
# real stills from his own book trailer (the Yemen rubble shot, 35.0-36.2 s, then the photo of him in Yemen in traditional dress, 26 s);
# g_boat (n1, "Jews helped save his life") -> the trailer's photo of him with his rescuers (132.4 s). Subtitle rows cropped off.
# 0:53/1:06 "music is random": the V2 fix (the trailer's own music bed removed from vo/b2, b3, b5; originals kept as *.trailer-music.wav) is in place.
# V2 2026-12-15 (glitch-gate rebuild, REBUILD-BRIEF-2026-12-15.md; Frame.io had this cut as "Al Samawi V5"): portrait.jpg re-framed on his face
# (Montana 0:16 "his face is cut off"); the book-trailer music under b2/b3/b5 removed from vo/ (DPDFNet 18 dB, words re-checked;
# Montana 0:54 + 1:06 "music is random" = the trailer's own bed playing over ours); b3 bite kept off its source cuts (vo/b3.wav
# tail silence trimmed 5.40 -> 5.00, gap .30 -> .15); b5 bite fills its slot and ends before its cut (vo/b5.wav tail trimmed);
# n7 over liberty.jpg, the end hold is the rescuers selfie (no freeze); r_young dropped; r_boat full-frame and one continuous range.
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
VOICE = "3s5Mlp2AkrifV1ZooVYY"      # TAL VOICE "A" (Tal 2026-12-15: "For now, you can do voice A"; Montana: the voice is too AI)
SPEED = 1.0
STABILITY = 0.55
SIMILARITY = 0.95
STYLE = 0.0          # voice A: no tighten.py, his natural pauses stay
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
         "r_boat": (AFP, 31.4, 34.0, 1.0, "crop=996:560:0:0"),
         "r_rubble": (WM, 35.0, 36.2, 1.0, "crop=332:590:474:0")}          # V3: cut by hand with prep.py's ffmpeg line (prep.py NOT re-run)         # above AFP's burned subtitles; shown "wide"
SEQ = [("b0", .08), ("n1", .20), ("n2", .20), ("b1", .30), ("n3", .20), ("b2", .30), ("n4", .20), ("b3", .15), ("n6", .25), ("b5", .15), ("n7", .40)]
WHO = {"b3": "MOHAMMED AL SAMAWI &middot; AUTHOR, THE FOX HUNT"}          # V2 face gate (12-15b): on the b0 Zoom close-up the label sat under his chin where the captions must go; now on the Fox Hunt trailer bite (b3), just before n6 names the book
TEXT = {
    "b0": "And I&rsquo;ve been told | that Jews | want to kill us. | And I really | believed on it.",          # V3: his exact words (was "taught" / "believed it")          # V2 face gate: no big key words on his talking-head bites (b0, b1, b5) - a big Anton word needs ~340 px under the chin and these close-ups leave ~100; the small line sits under his chin instead
    "n1": "That&rsquo;s | *Mohammed Al Samawi, | from Yemen. | Years later, | when *war came, | Jews helped | save his *life. | !This is his story.",
    "n2": "At twenty-three | he swapped gifts | with a Christian | teacher: | a *Quran | for a *Bible.",
    "b1": "So I started | reading the Torah, | but I started | reading the Torah | mostly because | I want to | understand | why there is | such hate. | And that&rsquo;s the moment | that changed | my life.",          # V3: his exact words, the restart kept (dropping it threw the word-position timing off by 6 words; was "I wanted to")
    "n3": "Then, in *2015, | war reached Yemen. | He was trapped | in *Aden.",
    "b2": "Extreme groups | *surrounded | my apartment | and I didn&rsquo;t know | what to do.",
    "n4": "He wrote | to *everyone | he knew. | Four people | he barely knew | *answered: | three Jewish, | one Christian, | from *Tel Aviv, | San Francisco, | Oxford | and New York. | A *fishing boat | carried him out.",
    "b3": "In a matter | of *two weeks, | they were able | to help me out | to *escape | from them.",          # V3: his exact words (the trailer's own subtitle: "to help me out to escape from them")
    "n6": "He rebuilt his life | in *America. | He wrote | *The Fox Hunt, | and founded | the *Abrahamic House, | where young people | of different faiths | *live together.",
    "b5": "Small things, | just by | saying yes, | maybe change | the whole world.",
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
      "r_boat.mp4@0": "YEMENI FISHING BOATS, HODEIDAH &middot; AFP", "r_boat.mp4@1.85": "YEMENI FISHING BOATS, HODEIDAH &middot; AFP",
      "g_hide.jpg": "ILLUSTRATION &middot; AI IMAGE",
      "r_rubble.mp4@0": WMCR, "aden_mo.jpg": "MOHAMMED AL SAMAWI IN YEMEN &middot; THE FOX HUNT BOOK TRAILER",
      "rescuers_train.jpg": "WITH HIS RESCUERS &middot; THE FOX HUNT BOOK TRAILER &middot; WILLIAM MORROW", "g_boat.jpg": "ILLUSTRATION &middot; AI IMAGE"}
# placeholders g_hide.jpg / g_boat.jpg are STAND-INS until the OpenArt shots in AI-SHOTS.md are generated and dropped into photos/ with the same names
PLAN = [
    ("b0", [(1, "V", "b_b0_0.mp4@0", "tall50", "z0.62")]),          # V3: engine 12-15c safe chin - the Zoom close-up leaves no caption room under his chin: the tall picture-in-blur window (Tal 12-15: "Window is fine")
    ("n1", [(-2.1, "P", "yemen_young.jpg", 100, ""), (-2.4, "P", "sanaa.jpg", 50, "geo:YE"), (1, "P", "rescuers_train.jpg", 70, "")]),          # V3: real photo (him with his rescuers, book trailer), was the AI g_boat          # V2: x 70 -> 100, his face is at 0.67-1.0 of the photo (at 70 it was cut by the right edge, like portrait.jpg)
    ("n2", [(-2.80, "P", "portrait.jpg", 74, ""), (1, "P", "paper.jpg", 50, "wcard:#FACC27:A_Quran|for_a_Bible.")]),          # V2 face gate (12-15b): "wide" is a VIDEO-only band (video.footage.wide); on this PHOTO it rendered full-frame at 50% (his face cut off by the right edge, Montana 0:16) while the gate measured a band. Full-frame at x 74 (face 0.48-0.78 of the photo, all on screen); the gate places the captions under his chin.          # V2 (Montana 0:16 "his face is cut off"): at x 40 half his face was off the right edge. Full-frame on his face (x 74) puts the deploy caption line (y 1150) on his mouth - the 720x563 photo is a close-up - so it is the 16:9 band over its own blur: whole face at y 605-1068, captions under the chin
    ("b1", [(-9.55, "V", "b_b1_0.mp4@0", "tall50", "z0.62"), (1, "V", "r_class.mp4@0", 50, "")]),          # V3: tall window too (12-15c chin: full-frame left only the hair above his head for the captions)          # the Zoom flips to the host at the very end of the bite: covered ("changed my life": him teaching in Yemen)
    ("n3", [(1, "P", "aden_port.jpg", 50, "geo:ADEN")]),
    ("b2", [(-1.2, "V", "r_rubble.mp4@0", 50, ""), (1, "P", "aden_mo.jpg", 47, "")]),          # V3: real stills from his book trailer, was the AI g_hide
    ("n4", [(-5.9, "P", "rescuers.jpg", 50, "flash"), (-4.20, "P", "telaviv.jpg", 50, "geo:IL"), (1, "V", "r_boat.mp4@0", 30, "")]),          # V2: the boat lands on "boat" and leaves 0.70 s of the 2.6 s clip for b3; full-frame (no band)          # real Yemeni fishing boats replace the g_boat AI placeholder
    ("b3", [(-0.70, "V", "r_boat.mp4@1.85", 30, ""), (1, "V", "b_b3_0.mp4@0.70", 50, "")]),          # V2: the boat carries on in real time (@1.85-2.55, was a 0.28 s replay); the bite plays file 0.70-5.15, clear of its source cuts at 0.43 and 5.27 (was 0.46-5.70: a flash + 0.23 s freeze)          # glitch fix 2026-11-25: the bite's first 0.45 s was another shot (a brick wall); the boat runs on
    ("n6", [(-2.05, "P", "capitol.jpg", 50, "geo:US flash"), (-1.85, "P", "foxhunt.jpg", 50, ""), (1, "P", "ajc_talk.jpg", 50, "")]),
    ("b5", [(1, "P", "rescuers.jpg", 50, "z1.35")]),          # V4: his face sat cut off at the window edge (the source crop clips his head; the wide original is on the unplugged A: drive): the line plays over the rescuers who said yes          # V3: tall window, as b0          # V2: the bite fills b5 (vo/b5.wav trimmed 5.18 -> 4.90, 0.34 s after "world"; gap .45 -> .15) and ends at file 5.05, clear of the source cut at 5.133. r_young is gone (it stuttered, and its face sat under the caption)
    ("n7", [(1, "P", "liberty.jpg", 60, "")]),          # V2: the callback lines are big words at y 1170-1300: over r_saved (wide) they sat on all four chins and over r_young on his forehead. Him free in New York (faces y 191-949, x 60 = both faces + the statue)
    ("end", [(1, "P", "liberty.jpg", 60, "")]),          # 12-15b NO BANDS (Tal 12-13): the rescuers selfie (r_saved) was a "wide" band; its four faces span the whole frame, and a 9:16 crop holds one face with his chin on the bottom edge. The end hold carries on n7's picture (him free in New York with a rescuer), its push-in continuing
]
GEO = {"YE": {"box": (25, 65, -5, 35), "view0": (45, 15, 45), "view1": (47.5, 15.5, 12), "lines": [],
              "ring": [("countries.geojson", "NAME", "Yemen")], "labels": [("YEMEN", 47.5, 15.8, 84), ("SANA&rsquo;A", 44.2, 15.35, 40)]},
       "ADEN": {"box": (25, 65, -5, 35), "view0": (47, 15, 14), "view1": (45.0, 12.8, 3.2), "lines": [],
                "ring": [("countries.geojson", "NAME", "Yemen")], "labels": [("ADEN", 45.03, 12.78, 70)]},
       "IL": {"box": (20, 50, 20, 40), "view0": (38, 31, 22), "view1": (35.0, 31.5, 3.2), "lines": [],
              "hl": [("countries.geojson", "NAME", "Israel")], "labels": [("ISRAEL", 34.9, 31.0, 62), ("TEL AVIV", 34.78, 32.07, 34)]},
       "US": {"box": (-135, -55, 15, 55), "view0": (-98, 39, 60), "view1": (-77.0, 38.9, 7), "lines": ["us_states.geojson"],
              "hl": [("us_states.geojson", "name", "District of Columbia")], "labels": [("WASHINGTON, D.C.", -77.0, 38.3, 56)]}}
# V3 2026-12-15 voice A: every fixed shot length above was cut on George's words; _retime.py moves each cut onto the same word
# of the new narration (words.george.json = George's words + segment lengths). Bites keep their numbers.
from _retime import retime as _rt
PLAN = _rt(PLAN)
