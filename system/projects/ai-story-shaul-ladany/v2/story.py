# V2 2026-12-15 (glitch-gate rebuild, REBUILD-BRIEF-2026-12-15.md; Frame.io had this cut as "Shaul Ladany V1", Montana: "good as long as
# we clean up some of the glitches"). Freezes gone: b0_2 (0.20 s), b1_3 (0.09 s), b_b3_0 (0.24 s), end hold b_b4_0 (1.17 s); the
# burned-in text frame at b_b4_0 file 0.033 is covered by 0.14 s more of v_walk2. vo/: h2.wav tail click faded (audit 6.23 drop-out),
# 30 ms fades on the bite edges, b3 tail trimmed 6.27 -> 5.76 (after "was."), b4's doc music fades out over its last 0.4 s.
# Gaps b0 .25 -> .02, b1 .30 -> .18, b3 .30 -> .40 so each lip-synced bite ends inside its file. END_HOLD 0.55 (he ends the film).
# Shaul Ladany: "I am an optimistic person, and I continue to live my life." V1, 2026-11-24. REAL-IMAGE STORY (format B):
# his own English bites + the George narrator + real photos, archive and maps. Series HUMANITY WITHOUT BORDERS / resilience.
# LOOK = "deploy". Script + fact ledger + sources: script.md. The one AI placeholder (g_tomato.jpg): AI-SHOTS.md.
# His words, NOT cleared, credited on screen:
#   DW = "Shaul Ladany - Running for his life", DW Documentary, YouTube wnPHvm5u334 (14 Aug 2017), the Nijmegen Four Days March
#   AFP = "The long march of Israel's champion walker", AFP News Agency, YouTube 5BbTg4uY3qo (16 Jun 2012)
#   WJC = "Shaul Ladany: Double survivor", World Jewish Congress, YouTube Vqff5Gt1Qcw (2 Feb 2018). Burned-in English subtitles
#         sit below y 960 of the 1080 square: every WJC crop is 540x960 from y 0, so they stay out.
# Every bite/clip is pre-cropped to 9:16 (full-bleed, x = 50); crops checked on stills (DW logo top-left stays outside).
# Sound edges: Groq whisper-large-v3 word timings, each cut re-transcribed on its own (script.md).
LOOK = "deploy"
DW = "A:/CLAUDE WORK/ladany/wnPHvm5u334.mp4"
AFP = "A:/CLAUDE WORK/ladany/5BbTg4uY3qo.mp4"
WJC = "A:/CLAUDE WORK/ladany/Vqff5Gt1Qcw.mp4"
VOICE = "JBFqnCBsd6RMkjVDRZzb"      # George
SPEED = 1.1
L = [("h1", "He survived a Nazi camp at eight."),
     ("h2", "And the Munich massacre at thirty-six. This is his story."),
     ("n1", "Shaul Ladany was eight when the Nazis sent his family to Bergen-Belsen."),
     ("n2", "A ransom deal freed them. At twelve, he reached Israel, and became a race walker."),
     ("n3", "In 1972, he walked for Israel at the Munich Olympics. Before dawn, his roommate woke him. Gunmen had taken his teammates hostage."),
     ("n4", "He slipped out the back and raised the alarm. Eleven of his teammates never came home. Some papers listed him among the dead."),
     ("n5", "His fifty-mile world record still stands. He became a professor. And every birthday, he walks his age in kilometres.")]
ON = {"b0": (DW, [(4.78, 6.40), (7.95, 12.70)], (4.78, 6.45), "crop=608:1080:776:0"),                     # "I love to walk." + "Why I am walking, really I don't know." (1.5 s pause cut)
      "b1": (DW, [(350.10, 355.80), (376.18, 380.40)], (350.10, 355.85), "crop=608:1080:766:0"),           # "a tomato plant growing, and then getting on it a small green tomato." + "I was unable to get it. I was awfully hungry." ("Between the two fences ..." 343.15-346.95 dropped for length)
      "b3": (AFP, [(56.78, 63.05)], (56.78, 63.10), "crop=366:650:462:70"),                                 # (y 70: clear of the AFP corner bug) "I was in my pajamas. I put my shoes on. I didn't understand how serious the situation was."
      "b4": (WJC, [(112.88, 121.00)], (112.88, 122.00), "crop=540:960:205:0")}                              # "I am an optimistic person, and I continue to live my life." ("and I was lucky" 99.30-102.38 dropped for length)
CLIPS = {"b0_2": (DW, 7.95, 12.75, 1.0, "crop=608:1080:776:0"),       # second range of b0, his face in sync
         "b1_3": (DW, 376.18, 380.55, 1.0, "crop=608:1080:766:0"),      # third range of b1, played at the offset it is heard (lip sync kept)
         "v_walk": (DW, 589.00, 593.40, 1.0, "crop=608:1080:600:0"),     # race-walking toward camera, Nijmegen 2017
         "v_walk2": (DW, 20.95, 24.30, 1.0, "crop=608:1080:296:0"),      # walking, Nijmegen 2017
         "v_munich72": (DW, 396.60, 401.45, 1.0, "crop=608:1080:656:0"),  # archive: a team marching at the 1972 Munich Games (DW uses it under "the Israeli team ... Munich 1972")
         "v_belsen_stone": (DW, 314.15, 318.85, 1.0, "crop=608:1080:1060:0"),  # 2026-11-24c: him (hat) at the BERGEN-BELSEN 1940-1945 memorial stone, DW 314.04-319.00 (scene cuts measured); replaces the repeat of the childhood photo in n1
         "v_afp_israel": (AFP, 91.45, 95.15, 1.0, "crop=406:720:607:0"),  # 2026-11-24c: archive photo, him race-walking in an ISRAEL shirt, AFP 91.36-95.28; replaces the repeat of the 1968 photo in n4
         "v_building72": (DW, 401.65, 404.10, 1.0, "crop=608:1080:1290:0")}  # 2026-11-24c: the team's building on 5 Sept 1972 (DW 401.52-406.52, under "he left the building just in time"), cropped to the balconies on the RIGHT: the hooded man stands at x 1140-1230 and stays out of frame (checked at 1.2 fps). Stand-in for Commons MunichIsraeliOlympicRear.jpg (429-blocked)
SEQ = [("h1", .05), ("h2", .25), ("b0", .02), ("n1", .20), ("b1", .18), ("n2", .25), ("n3", .25), ("b3", .40), ("n4", .30), ("n5", .30), ("b4", .40)]
END_HOLD = 0.55          # V2: the hold stays on him (b_b4_0 carries on to file 9.07 of 9.13); 1.8 s ran 1.17 s past the end of the clip (frozen)
WHO = {"b0": "SHAUL LADANY"}
TEXT = {
    "h1": "He survived | !a Nazi camp | at eight.",
    "h2": "And the | !Munich massacre | at thirty-six. | This is his *story.",
    "b0": "I love | to *walk. | Why I am walking, | really | I don&rsquo;t *know.",
    "n1": "Shaul Ladany | was *eight | when the Nazis | sent his family | to *Bergen-Belsen.",
    "b1": "A tomato plant | growing, | and then | getting on it | a small | green *tomato. | I was unable | to get it. | I was awfully | *hungry.",
    "n2": "A ransom deal | *freed them. | At twelve, | he reached | *Israel, | and became | a race *walker.",
    "n3": "In 1972, | he walked | for Israel | at the *Munich | Olympics. | Before *dawn, | his roommate | woke him. | Gunmen had taken | his teammates | *hostage.",
    "b3": "I was in my | *pajamas. | I put | my shoes on. | I didn&rsquo;t | understand | how *serious | the situation was.",
    "n4": "He slipped out | the back | and raised | the *alarm. | *Eleven | of his teammates | never came home. | Some papers | listed him | among the *dead.",
    "n5": "His fifty-mile | world record | still *stands. | He became | a *professor. | And every birthday, | he walks his age | in *kilometres.",
    "b4": "I am an | *optimistic person, | and I continue | to live | my *life.",
}
DWCR = "DW DOCUMENTARY, 2017"
AFPCR = "AFP, 2012"
WJCCR = "WORLD JEWISH CONGRESS, 2018"
CREDIT = {"X": "", "V": ""}
BITECREDIT = {"b0": DWCR, "b1": DWCR, "b3": AFPCR, "b4": WJCCR}
PC = {"jn-belsen-childphoto.jpg": "HIS CHILDHOOD PHOTO, BERGEN-BELSEN MEMORIAL &middot; JEWISH NEWS",
      "jn-1968-mexico.jpg": "SHAUL LADANY AT THE 1968 OLYMPICS, MEXICO CITY &middot; JEWISH NEWS",
      "nbc-ap-2022-belsen.jpg": "BERGEN-BELSEN, 2022 &middot; MARKUS SCHREIBER / AP",
      "gpo_podium.jpg": "MACCABIAH GAMES, 1969 &middot; FRITZ COHEN / GPO, CC BY-SA 3.0",
      "connolly_front.jpg": "THE ISRAELI TEAM&rsquo;S BUILDING, CONNOLLYSTRASSE 31, MUNICH &middot; PROHIBITONIONS, CC BY-SA 3.0",
      "connolly_plaque.jpg": "THE ELEVEN, CONNOLLYSTRASSE 31 &middot; HIGH CONTRAST, CC BY 3.0 DE",
      "toi-ap-2020-shoes.jpg": "HIS 1972 OLYMPIC SHOES, PHOTOGRAPHED 2020 &middot; ARIEL SCHALIT / AP",
      "afp_record_poster.jpg": "50-MILE WALK WORLD RECORD, 1972 &middot; WIKIPEDIA &middot; AFP, 2012",
      "bgu_campus.jpg": "BEN-GURION UNIVERSITY OF THE NEGEV &middot; OMER BERNER, CC BY-SA 4.0",
      "ladany_2019.jpg": "SHAUL LADANY, APRIL 2019 &middot; EHUD AMIR, CC BY-SA 4.0",
      "v_walk.mp4@0": "NIJMEGEN FOUR DAYS MARCH &middot; " + DWCR,
      "v_walk2.mp4@0": "NIJMEGEN FOUR DAYS MARCH &middot; " + DWCR,
      "v_munich72.mp4@0": "MUNICH OLYMPICS, 1972 &middot; ARCHIVE VIA " + DWCR,
      "v_belsen_stone.mp4@0": "AT THE BERGEN-BELSEN MEMORIAL &middot; PHOTO VIA " + DWCR,
      "v_afp_israel.mp4@0": "SHAUL LADANY, ARCHIVE PHOTO &middot; VIA " + AFPCR,
      "connolly_rear.jpg": "BEHIND THE ISRAELI TEAM&rsquo;S BUILDING, CONNOLLYSTRASSE 31 &middot; PROHIBITONIONS, CC BY-SA 3.0",   # not downloaded yet (Commons 429); swap in for v_building72 when it is
      "v_building72.mp4@0": "THE ISRAELI TEAM&rsquo;S BUILDING, MUNICH, 1972 &middot; ARCHIVE VIA " + DWCR,
      "b0_2.mp4@0": DWCR, "b1_3.mp4@0": DWCR, "v_walk2.mp4@1.74": "NIJMEGEN FOUR DAYS MARCH &middot; " + DWCR}
# Shares: a negative number is a fixed length in seconds, a positive one shares what is left. x = object-position % (numeric = full-bleed).
# Photo x measured on gridded stills: childphoto child at 16% of the width (x 5), nbc wall him at 68% (x 75), toi shoes 44% (x 41),
# connolly_front building 60% (x 68), gpo_podium him centre (x 60), 1968 face at 35% of a 2:3 frame (x 10), afp poster him at 50%.
PLAN = [
    ("h1", [(1, "P", "jn-belsen-childphoto.jpg", 5, "")]),
    ("h2", [(1, "P", "jn-1968-mexico.jpg", 10, "")]),
    ("b0", [(-1.62, "V", "v_walk.mp4@0", 50, ""), (1, "V", "b0_2.mp4@0", "tall50", "z0.55")]),          # 12-16 face gate: full frame his face ran to y 1208 and the name label sits at 1562 - no room for the big "to WALK." / "I don't KNOW." blocks between them -> the approved picture-in-blur window for this bite only, z0.55 (z0.62 still left the block 16 px short)          # "I love to walk" over him walking; his face, in sync, from "Why"
    ("n1", [(.45, "V", "v_belsen_stone.mp4@0", 50, ""), (.55, "P", "nbc-ap-2022-belsen.jpg", 75, "geo:BELSEN")]),
    ("b1", [(-1.80, "V", "b_b1_0.mp4@0", 50, ""), (-3.90, "V", "g_tomato.mp4@0", 50, ""), (1, "V", "b1_3.mp4@0", 50, "")]),   # "a tomato plant growing" on his face, the tomato (AI shot) from "and then", "unable ... hungry" back on his face in sync
    ("n2", [(.30, "P", "nbc-ap-2022-belsen.jpg", 40, "z1.1"), (.34, "P", "gpo_podium.jpg", 60, "geo:ISRAEL flash"), (.36, "P", "gpo_podium.jpg", 60, "z1.12")]),
    ("n3", [(-2.25, "V", "v_munich72.mp4@0", 50, "flash"), (-1.60, "P", "connolly_front.jpg", 68, "geo:MUNICH"), (-2.25, "P", "connolly_front.jpg", 68, ""), (1, "P", "connolly_front.jpg", 40, "z1.2")]),          # cuts before "Munich" (2.36), "Before" (3.88), "Gunmen" (6.18)
    ("b3", [(-1.35, "V", "b_b3_0.mp4@0", 50, ""), (-1.60, "P", "toi-ap-2020-shoes.jpg", 41, ""), (1, "V", "b_b3_0.mp4@2.95", 50, "")]),   # shoes on "I put my shoes on" (1.42-2.20), back on his face before "didn't" (2.98)
    ("n4", [(-2.25, "V", "v_building72.mp4@0", 50, ""), (-2.20, "P", "connolly_plaque.jpg", 30, "title:Never_came_home|ELEVEN"), (1, "V", "v_afp_israel.mp4@0", 50, "")]),          # cuts before "Eleven" (2.42) and "Some papers" (4.52). 2026-11-24c: the team's 1972 building on "slipped out the back"; him alive (archive) under "listed him among the dead"
    ("n5", [(-2.00, "P", "afp_record_poster.jpg", 12, "flash title:50-mile_world_record|7:23:50"), (-1.95, "P", "bgu_campus.jpg", 50, ""), (-1.25, "P", "ladany_2019.jpg", 50, ""), (1, "V", "v_walk2.mp4@0", 50, "")]),          # cuts before "professor" (2.7 said at 3.1), "every birthday" (4.04), "walks" (4.86)          # 12-16 face gate: poster x 50 -> 12 (the poster's own 'DR. SHAUL / 50 Mile Race-Walk' lettering and his arm); at x 50 the title (y 1090) sat on his neck/chin (face boxes to y 1280)
    ("b4", [(-0.14, "V", "v_walk2.mp4@1.74", 50, "z1.06"), (1, "V", "b_b4_0.mp4@0.14", 50, "")]),          # V2: file 0.033 of b_b4_0 is a burned-in WJC text card (audit 62.49): v_walk2 carries on (real time, z1.06 = where its push-in ended) until he starts talking at 0.14
    ("end", [(1, "V", "b_b4_0.mp4@8.52", 50, "z1.06")]),          # V2: carries on in real time (@8.52-9.07), z1.06 continues the push-in
]
GEO = {"BELSEN": {"box": (-12, 32, 40, 60), "view0": (10, 51, 26), "view1": (9.9, 52.6, 6.0), "lines": [],
                  "hl": [("countries.geojson", "NAME", "Germany")], "labels": [("BERGEN-BELSEN", 9.91, 52.76, 62), ("GERMANY", 10.4, 50.9, 56)]},
       "SWISS": {"box": (-12, 32, 38, 60), "view0": (10, 50, 26), "view1": (8.2, 46.8, 6.0), "lines": [],
                 "hl": [("countries.geojson", "NAME", "Switzerland")], "labels": [("SWITZERLAND", 8.2, 46.8, 62)]},
       "ISRAEL": {"box": (10, 55, -15, 40), "view0": (33, 15, 40), "view1": (35.0, 31.4, 5), "lines": [],
                  "hl": [("countries.geojson", "NAME", "Israel")], "labels": [("ISRAEL", 34.9, 31.3, 70)]},
       "MUNICH": {"box": (-12, 32, 38, 60), "view0": (10, 51, 26), "view1": (11.5, 48.4, 6.0), "lines": [],
                  "hl": [("countries.geojson", "NAME", "Germany")], "labels": [("MUNICH", 11.58, 48.14, 70), ("GERMANY", 10.4, 51.0, 56)]}}
