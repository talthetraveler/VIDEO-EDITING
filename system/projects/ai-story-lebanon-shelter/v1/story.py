# Brigitte Gabriel: a flag under her pillow in a bomb shelter. V1, 2026-11-23. DeployTLV "THE STORY" look in Social Accords gold
# (formats/ai-story-reel.md 0c). Her real voice carries it; the narrator (George) only joins it up. Script + fact ledger: script.md.
# Her words: "The Great American Conflict | Full-Length Film", Iran Alive Ministries, YouTube sVI9D1EU2oo (uploaded 2026-06-06).
# Her name is the film's own lower third at 49:08-49:13 ("BRIGITTE GABRIEL, CEO, ACT FOR AMERICA ..."): never shown, cropped out.
# NOT cleared; credited on screen. ONLY her personal story is used. The film's Lebanon section (27:32-29:44) is political and religious
# argument about groups and is NOT used; 48:59-50:04 is the shelter story, and every bite comes from it.
# Sources are two 1080p sections of the film (yt-dlp --download-sections, keyframes forced at the cuts). Offsets checked: scene cuts in
# the section and in a full 480p copy agree to 0.01 s (2976.80/2976.81, 2982.68/2982.69, 3002.82/3002.83). Times below are FILM seconds.
O = 2930.0
W = "A:/CLAUDE WORK/lebanon-shelter/sec_2930.mp4"          # film 48:50-50:10
VOICE = "JBFqnCBsd6RMkjVDRZzb"      # George
SPEED = 1.12
# Interview camera: one locked-off shot of her at the desk, face centre measured on a 10% grid (look/crops.jpg, 20 stills).
# The film's lower third (her name and title) is on screen 2948.05-2954.2 (bright text to 2953.5, then a faint fade that a first crop
# caught: measured against a clean frame, gone at 2954.2), at x<=855 of 1920. NO interview picture inside that window: b1 is covered
# with pictures until film 2954.25. Her book "RISE" on the desk sits at x<=450: out.
CUA = "crop=740:1080:750:0"          # 2954.25-2966: face centre x~1100-1150 (stills 2955, 2956.5, 2958.2, 2961, 2963.5, 2965.6)
CUB0 = "crop=740:1080:780:0"         # 2982.7-2992.2: face centre x~1100-1230 (stills 2983, 2986, 2989, 2991.3)
CUB4 = "crop=740:1080:650:0"         # 2976.8-2982.68 (tighter framing): face centre x~960-1080 (stills 2980.6, 2982.5)
HALL = "crop=740:1080:480:0"         # hallway b-roll of her walking 2993.25-2995.0: face x~1000 -> ~690 as she walks (stills 2993.2, 2994.5)


def r(a, b):
    return (round(a - O, 3), round(b - O, 3))


# Sound ranges cut on energy dips (dips.py) and proved by re-transcribing each cut (chk.sh, whisper-large-v3): first and last word
# named in each comment. Picture ranges start where the clean interview picture starts (dissolves at 2945.0-2946.9, 2965.75-2966.6,
# 2992.25-2993.0; hard cut 2976.80; jump cut 2982.68).
ON = {"b0": (W, [r(2982.92, 2991.20)], r(2982.92, 2991.95), CUB0),    # cold open: "I remember they brought me a little American flag ... every night"
      "b1": (W, [r(2944.42, 2947.50), r(2949.84, 2956.25)], r(2954.25, 2956.90), CUA),    # "I remember as a little girl sitting in a bomb shelter | watching American television ... electricity." ("at the age of 13, 14 years old" dropped). Film 2954.25 = 7.49 s in
      "b2": (W, [r(2958.10, 2965.60)], r(2958.10, 2965.70), CUA),    # "And then I would watch on Wednesday night, Dallas ... my window to America."
      "b3": (W, [r(2966.40, 2972.50)], r(2966.40, 2966.50), CUA),    # "And I see how people lived ... Why don't we have the freedom like this?" SOUND ONLY (picture is skyline b-roll)
      "b4a": (W, [r(2980.47, 2982.62)], r(2980.47, 2982.66), CUB4),   # "I remember my first visit to Israel."
      "b5": (W, [r(2992.35, 2996.22), r(3000.17, 3004.30)], r(2992.35, 2992.45), CUB0)}    # "Even if it's gonna be my last breath, I'm gonna make it to America. | I wanna experience what it's like to matter as a human being." ("because I wanna come here, I wanna experience the freedom that they have" dropped) SOUND ONLY
CLIPS = {"hall": (W, 2993.25 - O, 2995.00 - O, 1.0, HALL)}           # her, walking down a corridor (film b-roll), under b5
L = [("n1", "That's Brigitte Gabriel. In 1975, civil war tore Lebanon apart, for fifteen years."),
     ("n2", "When she was ten, an attack destroyed her family's home. For the next seven years, they lived in a bomb shelter, eight feet by ten."),
     ("n3", "Then her mother was badly wounded, and was taken across the border, to a hospital in Israel."),
     ("n4", "It was there that she was given that little flag."),
     ("n5", "In 1989, she made it. The girl from the bomb shelter now lives in the country she used to watch on a car battery.")]
SEQ = [("b0", .25), ("n1", .20), ("n2", .25), ("b1", .25), ("b2", .25), ("b3", .25), ("n3", .20), ("b4a", .05), ("n4", .30), ("b5", .35), ("n5", .40)]
NAME = "BRIGITTE GABRIEL"
WHO = {"b0": NAME, "b2": NAME}
END = ("FEAR", "FREEDOM.")
TEXT = {
    "b0": "I remember | they brought me | a little | *American flag | that I took | with me, | and I put | under my *pillow | in my | *bomb shelter, | that I would | sleep on | every night.",
    "n1": "~That&rsquo;s | ~Brigitte Gabriel. | In *1975, | *civil war | tore Lebanon | apart, | for *fifteen years.",
    "n2": "When she was *ten, | an attack | destroyed | her family&rsquo;s *home. | For the next | *seven years, | they lived | in a *bomb shelter, | eight feet | by ten.",
    "b1": "I remember | as a | *little girl, | sitting in | a *bomb shelter, | watching | *American television. | My father | learned | that we can | operate a TV | on a *car battery, | because we | didn&rsquo;t have | *electricity.",
    "b2": "And then | I would watch | on Wednesday night, | *Dallas, | and on | Friday night, | *The Love Boat. | And that was | my *window | to America.",
    "b3": "And I see | how people | lived, | and I thought, | why can&rsquo;t we | live like this? | Why don&rsquo;t we | have the | *freedom | like this?",
    "n3": "Then her *mother | was badly | wounded, | and was taken | across the *border, | to a hospital | in *Israel.",
    "b4a": "I remember | my first visit | to *Israel.",
    "n4": "It was there | that she was given | that little *flag.",
    "b5": "Even if | it&rsquo;s gonna be | my *last breath, | I&rsquo;m gonna | make it | to *America. | I wanna | experience | what it&rsquo;s like | to *matter | as a | *human being.",
    "n5": "In *1989, | she *made it. | The girl | from the | bomb shelter | now lives | in the country | she used to watch | on a *car battery.",
}
GAC = "THE GREAT AMERICAN CONFLICT &middot; IRAN ALIVE MINISTRIES"
CREDIT = {"X": GAC}
BITECREDIT = {k: GAC for k in ON}
PC = {"bg_capitol.jpg": "BRIGITTE GABRIEL &middot; POWERVIKI, CC BY-SA 4.0",
      "marj_hospital.jpg": "MARJAYOUN, SOUTH LEBANON, 1977 &middot; IPPA / NLI, CC BY 4.0",
      "marj_house.jpg": "MARJAYOUN, SOUTH LEBANON, 1977 &middot; IPPA / NLI, CC BY 4.0",
      "beirut_green.jpg": "THE GREEN LINE, BEIRUT, 1982 &middot; JAMES CASE, CC BY 2.0",
      "beirut_82.jpg": "BEIRUT, 1982 &middot; CAPCASE, CC BY 2.0",
      "tv_1980.jpg": "A 1980 TELEVISION &middot; DON CHRISTIE, CC BY-SA 4.0",
      "tv_legs.jpg": "SVEN SCHEUERMEIER, CC0",
      "fence_1977.jpg": "THE GOOD FENCE, ISRAEL-LEBANON BORDER, 1977 &middot; BEATE HAMIZRACHI, CC BY 4.0",
      "liberty.jpg": "DANIEL SCHWEN, PUBLIC DOMAIN",
      "liberty_ny.jpg": "NEW YORK &middot; WILLIAM WARBY, CC BY 2.0"}
# Picture plan. A V shot is split at the same media offset it plays at (lip sync kept), the second half punched in (zN).
# A new picture or a punch-in every 1.5-2.5 s (Tal, 2026-11-23). Interview shots are tall50 only (LESSONS 249: no wide/band).
PLAN = [
    ("b0", [(-2.3, "V", "b_b0_0.mp4@0", "tall50", ""), (-2.0, "V", "b_b0_0.mp4@2.3", "tall50", "z1.15"), (-2.1, "P", "g_flag.jpg", 50, "whip"),
            (1, "V", "b_b0_0.mp4@6.4", "tall50", "z1.24")]),
    ("n1", [(.36, "P", "bg_capitol.jpg", 50, "whip title:this_is|BRIGITTE|GABRIEL"), (.32, "P", "beirut_82.jpg", 50, "whip tag:1975"), (.32, "P", "beirut_82.jpg", 40, "z1.25")]),
    ("n2", [(.28, "P", "marj_house.jpg", 50, "whip"), (.22, "P", "marj_house.jpg", 45, "z1.25"), (.25, "P", "g_shelter.jpg", 50, "whip"), (.25, "P", "g_shelter.jpg", 50, "z1.2 title:seven_years|UNDER|GROUND")]),
    ("b1", [(-1.6, "P", "g_family.jpg", 50, "whip"), (-1.48, "P", "g_family.jpg", 50, "z1.2"), (-1.72, "P", "tv_legs.jpg", 35, "whip"),
            (-2.69, "P", "g_tvbattery.jpg", 50, "whip"), (1, "V", "b_b1_0.mp4@0", "tall50", "whip")]),          # V at 7.49 s in = film 2954.25 (lip sync), after the lower third has faded
    ("b2", [(-2.3, "V", "b_b2_0.mp4@0", "tall50", "whip"), (-2.0, "P", "tv_1980.jpg", 50, "whip"), (-2.1, "V", "b_b2_0.mp4@4.3", "tall50", "z1.15"),
            (1, "P", "liberty_ny.jpg", 50, "whip")]),
    ("b3", [(.34, "P", "g_family.jpg", 50, "whip z1.25"), (.33, "P", "marj_house.jpg", 55, "whip"), (.33, "P", "beirut_green.jpg", 60, "whip")]),
    ("n3", [(.5, "P", "fence_1977.jpg", 50, "whip"), (.5, "P", "fence_1977.jpg", 50, "z1.25")]),
    ("b4a", [(-1.5, "V", "b_b4a_0.mp4@0", "tall50", "whip"), (1, "P", "fence_1977.jpg", 30, "")]),
    ("n4", [(.5, "P", "g_flag.jpg", 50, "whip"), (.5, "P", "g_flag.jpg", 50, "z1.25")]),
    ("b5", [(-2.0, "P", "liberty.jpg", 50, "whip"), (-1.7, "V", "hall.mp4@0", "tall50", "whip"), (-2.2, "P", "g_plane.jpg", 50, "whip"),
            (1, "P", "g_stairs.jpg", 50, "whip shim")]),
    ("n5", [(.4, "P", "bg_capitol.jpg", 50, "whip tag:1989"), (.3, "P", "g_tvbattery.jpg", 50, "whip"), (.3, "P", "bg_capitol.jpg", 50, "z1.2")]),
    ("end", [(1, "P", "liberty.jpg", 50, "")]),
]
GEN = {"shelter": "A cramped underground bomb shelter room, a thin mattress on the floor, a small kerosene heater glowing, sandbags piled at the narrow doorway, south Lebanon, 1970s, no people",
       "family": "A father and a young girl seen only from behind, sitting on a mattress in a dim concrete shelter, watching the glow of a small television, backs only, no faces",
       "tvbattery": "A small 1970s portable television set standing on a wooden crate inside a dark concrete shelter, its screen glowing blank, two cables running from it to a car battery on the floor, no people, no readable text",
       "flag": "A small American flag on a thin stick tucked under a pillow on a narrow cot in a dim concrete shelter, a kerosene lamp beside it, no people",
       "plane": "View from an airplane window at dawn over a coastline and a big city, the wing in frame, 1980s, no people",
       "stairs": "Looking up a short flight of pale concrete steps out of a shelter doorway into bright morning sunlight and a clear blue sky, light everywhere, pale grey paper background with no black areas and no dark borders, hopeful, no people"}
GENSTYLE = "Mixed-media hand-cut paper collage, editorial zine style, vertical. Torn paper edges, scissor-cut borders, tape corners, halftone print dot patterns, paper drop shadows. Printed-texture cut-outs from vintage photography. NOT 3D, NOT CGI. Palette: pale grey paper, charcoal black, one warm gold accent, one soft red. No text, no letters, no faces. Subject: "
