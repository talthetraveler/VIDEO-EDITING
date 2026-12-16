# folder v2 = the 2026-12-15 glitch-gate rebuild of Frame.io "Red Sea Diving Resort V2" (built from v1).
# THE HOTEL WITH A SECRET: the Mossad's Arous Holiday Village on the Red Sea (Operation Brothers) and Operation Solomon.
# EXPLAINER (AI-VIDEO-GUIDE formats C + D): George narrator, real archive photos, Blender diorama (blender_resort.py),
# OpenArt AI shots (Nano Banana 2 stills -> Gemini Omni 1.2 Flash 3 s). Script, sources, flags: ../SCRIPT.md.
# Changed from SCRIPT.md on purpose: "$320,000" and "some left by air" dropped (single sources), "600 miles" -> "hundreds of
# miles"; the Blender 34-planes shot dropped (the low-poly planes read as rows of crosses).
LOOK = "deploy"
VOICE = "JBFqnCBsd6RMkjVDRZzb"      # George
SPEED = 1.1
L = [("n1", "Tourists dove at this hotel in Sudan. They had no idea it was run by Israeli agents."),
     ("n2", "And at night, it was saving lives. This is the hotel's story."),
     ("n3", "Arous Holiday Village, seventy kilometres north of Port Sudan. In the early nineteen-eighties, its managers posed as Swiss businessmen."),
     ("n4", "Guests got sunshine, coral, and a very friendly staff."),
     ("n5", "But on some nights, Ethiopian Jewish families, who had walked all the way to Sudan hoping to reach Israel, were driven hundreds of miles to that beach."),
     ("n6", "Rubber boats and navy commandos carried them out to a ship waiting offshore."),
     ("n7", "Back on the beach, the divers kept diving. Nobody at the bar noticed."),
     ("n8", "The resort closed in the mid-eighties. The road home did not."),
     ("n9", "In nineteen ninety-one, Operation Solomon flew fourteen thousand, three hundred and twenty-five people to Israel in thirty-six hours."),
     ("n10", "A hotel that sold sunshine, and quietly gave people a way home.")]
SEQ = [("n1", .25), ("n2", .45), ("n3", .20), ("n4", .25), ("n5", .20), ("n6", .30), ("n7", .55), ("n8", .35), ("n9", .45), ("n10", .40)]
TEXT = {
    "n1": "Tourists dove | at this hotel | in *Sudan. | !They had no idea | it was run | by *Israeli agents.",
    "n2": "And at *night, | it was saving *lives. | This is | the hotel&rsquo;s story.",
    "n3": "Arous Holiday Village, | seventy kilometres | north of *Port Sudan. | In the early 1980s, | its managers | posed as | *Swiss businessmen.",
    "n4": "Guests got | *sunshine, | coral, | and a very | friendly *staff.",
    "n5": "But on some nights, | *Ethiopian Jewish | families, | who had walked | all the way to Sudan | hoping to reach *Israel, | were driven | hundreds of miles | to that *beach.",
    "n6": "Rubber boats | and navy commandos | carried them out | to a *ship | waiting offshore.",
    "n7": "Back on the beach, | the divers | kept *diving. | Nobody at the bar | *noticed.",
    "n8": "The resort closed | in the mid-eighties. | !The road home did not.",
    "n9": "In 1991, | Operation *Solomon | flew *14,325 people | to Israel | in 36 *hours.",
    "n10": "A hotel | that sold *sunshine, | and quietly | gave people | a way *home.",
}
CREDIT = {"X": "", "V": ""}
AI = "AI RECREATION &middot; NOT A REAL PHOTO"
PC = {"red-sea-reef-marsa-alam.jpg": "THE RED SEA &middot; THOMAS HUBAUER, CC BY-SA 2.0",
      "port-sudan-harbour.jpg": "PORT SUDAN TODAY &middot; BERTRAMZ, CC BY 3.0",
      "solomon-X.jpg": "ETHIOPIAN JEWS WAITING TO LEAVE, 1991 &middot; IDF ARCHIVES, CC BY-SA 3.0",
      "solomon-hercules-line.jpg": "OPERATION SOLOMON, 25 MAY 1991 &middot; TSVIKA ISRAELI / GPO, CC BY-SA 3.0",
      "solomon-hercules-crowd.jpg": "OPERATION SOLOMON, 25 MAY 1991 &middot; TSVIKA ISRAELI / GPO, CC BY-SA 3.0 (CROPPED)",
      "solomon-b747.jpg": "OPERATION SOLOMON, 1991 &middot; MICHAEL ZARFATI / IDF ARCHIVES, CC BY-SA 3.0",
      "solomon-V.jpg": "OPERATION SOLOMON, 1991 &middot; IDF ARCHIVES, CC BY-SA 3.0",
      "solomon-groundcrew.jpg": "OPERATION SOLOMON, MAY 1991 &middot; TSVIKA ISRAELI / GPO, CC BY-SA 3.0",
      "solomon-groundcrew-girl.jpg": "OPERATION SOLOMON, MAY 1991 &middot; TSVIKA ISRAELI / GPO, CC BY-SA 3.0 (CROPPED)",
      "g_beachdivers.jpg": AI, "g_bar_night.jpg": AI, "g_closed.jpg": AI,
      "convoy.mp4@0": AI, "dive.mp4@0": AI, "dive.mp4@1.5": AI, "boat.mp4@0": AI,
      "resort_arrive.mp4@0": "3D RECONSTRUCTION", "resort_arrive.mp4@2": "3D RECONSTRUCTION",
      "resort_row.mp4@0": "3D RECONSTRUCTION", "resort_top.mp4@0": "3D RECONSTRUCTION", "resort_top.mp4@0.6": "3D RECONSTRUCTION", "resort_arrive.mp4@2.6": "3D RECONSTRUCTION", "resort_arrive.mp4@1.5": "3D RECONSTRUCTION", "resort_arrive.mp4@0.6": "3D RECONSTRUCTION", "resort_row.mp4@0.4": "3D RECONSTRUCTION", "boat_still.jpg": AI, "ai_aerial.jpg": AI, "ai_bar.jpg": AI, "ai_divers.jpg": AI, "aerial.mp4@0": AI, "night.mp4@0": AI, "convoy.mp4@0.4": AI}
# 2026-11-24 late: no picture twice (LESSONS 261). n5 convoy -> route map; n7 dive + bar -> g_beachdivers, g_bar_night (AI, AI-SHOTS.md);
# n8 ai_aerial -> g_closed (AI); n9 hercules line -> solomon-groundcrew (Commons, CC BY-SA 3.0); n10 reef = the z1.6 callback.
PLAN = [
    ("n1", [(-1.7, "P", "red-sea-reef-marsa-alam.jpg", 50, ""), (-2.9, "V", "aerial.mp4@0", 50, ""), (1, "P", "ai_bar.jpg", 50, "")]),
    ("n2", [(-2.9, "V", "convoy.mp4@0", 50, "flash"), (1, "P", "ai_night.jpg", 50, "")]),
    ("n3", [(-3.2, "P", "port-sudan-harbour.jpg", 50, "geo:SD"), (-2.0, "P", "port-sudan-harbour.jpg", 50, "whip"), (1, "P", "g_desk.jpg", 50, "")]),          # was ai_aerial.jpg: the same image as aerial.mp4 in n1 (a repeat Tal would see)
    ("n4", [(-1.6, "V", "dive.mp4@0", 50, ""), (1, "P", "ai_divers.jpg", 50, "")]),
    ("n5", [(-2.8, "P", "solomon-X.jpg", 50, "flash"), (-2.9, "V", "night.mp4@0", 50, ""), (1, "P", "paper.jpg", 50, "map:THE_CAMPS,35.4,14.0;AROUS,37.25,20.2@24,50,10,28")]),
    ("n6", [(-1.88, "P", "boat_still.jpg", 50, ""), (1, "V", "boat.mp4@0", 50, "")]),          # 2026-12-15 glitch gate: boat.mp4 is 3.00 s; at -1.8 it played 3.05 s (0.05 s frozen)
    ("n7", [(-1.5, "V", "g_beachdivers.mp4@0", 50, ""), (1, "P", "g_bar_night.jpg", 50, "")]),
    ("n8", [(.5, "P", "g_closed.jpg", 50, "title:Mid-1980s|IT_CLOSED"), (1, "P", "solomon-hercules-crowd.jpg", 50, "whip")]),          # 2026-12-15: the TOP of the same GPO photo (solomon-hercules-line.jpg, y 0-1560: the plane, the crowd small below it). In the full frame "THE ROAD HOME DID NOT" sat on the boy's and the girls' faces
    ("n9", [(.34, "P", "solomon-b747.jpg", 75, "flash title:Operation_Solomon|1991"), (.36, "P", "solomon-groundcrew-girl.jpg", 70, "title:People_flown_home|14,325"), (1, "P", "solomon-V.jpg", 50, "title:In_just|36_HOURS")]),          # 12-16 face gate: groundcrew-girl x 34 -> 70 (the crew's hands helping the wrapped elder down; the girl's face sat right under the title at y 1090), "still" reverted
    # 2026-12-15: n9 solomon-b747 at x 75 (the man in the purple suit): at x 50 the credit sat on the boy's chin at the bottom. solomon-groundcrew-girl.jpg = the lower part (y 1780-2880) of solomon-groundcrew.jpg: the title at y 1090 sat on the old woman's face in the full photo
    ("n10", [(1, "P", "red-sea-reef-marsa-alam.jpg", 22, "z1.6")]),          # the one allowed callback (LESSONS 261): tight zoom, other side of the frame than n1
    ("end", [(1, "P", "red-sea-reef-marsa-alam.jpg", 22, "z1.6")]),
]
GEO = {"SD": {"box": (20, 50, 3, 34), "view0": (35, 20, 44), "view1": (37.0, 19.9, 7.5),
              "ring": [("countries.geojson", "NAME", "Sudan")], "hl": [("countries.geojson", "NAME", "Sudan")],
              "labels": [("SUDAN", 35.4, 18.4, 84), ("AROUS", 38.6, 20.3, 58), ("PORT SUDAN", 38.9, 19.4, 50)]}}
