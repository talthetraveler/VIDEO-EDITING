# Faiq al-Sheikh Ali: "The finest community in Iraq: the Jews". V2, 2026-12-15 glitch-gate rebuild of V1 (REBUILD-BRIEF-2026-12-15.md):
# every V shot is now FULL-FRAME (was the tall50 picture-in-blur window; Tal 12-13 wants full vertical): his chin lands at ~y 900,
# the 1322 caption sits on his jacket (checked on a face-box sheet). The faiq_a +0.25 s jump is now continuous (gate). V1 2026-11-23. DeployTLV "THE STORY" look in Social Accords gold
# (formats/ai-story-reel.md 0c). His real Arabic voice carries it, captioned in English (machine-assisted, NOT certified; script.md
# has the Arabic and the English side by side). The narrator (George) only joins it up and gives the history. Fact ledger: script.md.
# His words: "المقابلة الكاملة للسياسي العراقي فائق الشيخ علي مع العربية", Al Arabiya, YouTube lAGJ4cutYew (uploaded 10 Apr 2026).
# NOT cleared; credited on screen. Tal's reference reel (Df7CCaRtH76) used an English dub: we do NOT dub.
# Bites are ONLY his lines about Iraq's Jews (28:26-29:34). The rest of that answer (Iran, Gaza, Lebanon, "Zionists") is left out.
W = "A:/CLAUDE WORK/faiq/src.mp4"
CU = "crop=734:1080:600:0"           # his close-up, 1712.76-1735.32 and 1695-1709.8: face at x~900-1020; Al Arabiya logo (x>1680) and the red panel (x>1450) cropped out. Checked on 10 stills
CU4 = "crop=734:1080:630:0"          # the same camera at 1750.2-1776: he leans right at 1771.5, so 30 px further right. Checked 1767.0/1768.5/1770.0/1771.5/1773.0
VOICE = "JBFqnCBsd6RMkjVDRZzb"      # George
SPEED = 1.12
L = [("n1", "That's Faiq al-Sheikh Ali, a former member of Iraq's parliament."),
     ("n2", "Iraq's Jewish community goes back about 2,600 years, to the Babylonian exile. In the early 1900s, about a third of Baghdad was Jewish."),
     ("n3", "Iraq's first finance minister was Jewish. So were members of its parliament."),
     ("n4", "In June 1941, a mob turned on Baghdad's Jews. About 180 were killed. Some were saved by their Muslim neighbours."),
     ("n5", "By 1952, nearly the whole community, about 120,000 people, had left. They had to give up their citizenship, and their property was frozen."),
     ("n6", "By 2021, after twenty-six centuries, only a handful of Jews were left in Iraq."),
     ("n7", "And now, a former Iraqi lawmaker on Arab television, calling them the finest community in Iraq.")]
# Sound ranges: word starts from Groq whisper-large-v3 (ar) on 1670-1785, edges moved onto real pauses from a 20 ms RMS read.
ON = {"b0": (W, [(1722.25, 1729.40)], (1722.25, 1729.45), CU),                     # cold open, 28:42.25: "the most refined ... community in Iraq: the Jews" (stops BEFORE "and none other")
      "b1": (W, [(1706.66, 1707.56), (1712.27, 1713.40)], (1706.66, 1707.62), CU),  # 28:26.7 "What's wrong with the Jews?" + 28:32.3 "I'm Iraqi" (his repeated "this is the crux" dropped). 1709.8-1712.76 is the WIDE studio shot: "I'm Iraqi" is covered with a photo
      "b3": (W, [(1730.66, 1734.96)], (1730.66, 1735.28), CU),                      # 28:50.7 "They never attacked anyone. See for yourself: the court records, the police stations." Ends before the host's "lakin" at 1735.0
      "b4": (W, [(1766.88, 1774.06)], (1766.88, 1774.10), CU4)}                     # 29:26.9 "We removed them, deported them, sent them to Israel ... movable and immovable"
CLIPS = {"faiq_a": (W, 1696.0, 1700.4, 1.0, CU),                                  # his close-up, silent, under the narrator's "That's Faiq al-Sheikh Ali"
         "faiq_b": (W, 1716.2, 1720.0, 1.0, CU)}
BITELANG = {"b0": "ar", "b1": "ar", "b3": "ar", "b4": "ar"}
SEQ = [("b0", .25), ("n1", .20), ("b1", .25), ("n2", .20), ("n3", .25), ("b3", .30), ("n4", .25), ("n5", .25), ("b4", .35), ("n6", .25), ("n7", .40)]
NAME = "FAIQ AL-SHEIKH ALI &middot; FORMER IRAQI MP"
WHO = {"b0": NAME, "b3": NAME}          # 12-16 face gate: no name label on b4 (its 3rd showing) - with his close-up filling the frame the label at y 1580 left no caption slot under his chin for "We removed them, DEPORTED them" / "and we STOLE their property"
END = ("FORGOTTEN", "REMEMBERED.")
# Arabic bites: the engine spreads each English phrase over the Arabic words by count, so every phrase below carries exactly as many
# space-separated tokens as the Arabic words it translates (&nbsp; joins English words that render one Arabic word).
TEXT = {
    "b0": "The&nbsp;most&nbsp;*refined, | the&nbsp;most&nbsp;*beautiful, | the&nbsp;*greatest, | the&nbsp;*finest, | the&nbsp;*gentlest | community in&nbsp;Iraq: | it&rsquo;s the&nbsp;*Jews.",
    "n1": "~That&rsquo;s | ~Faiq al-Sheikh Ali, | a former member | of Iraq&rsquo;s *parliament.",
    "b1": "What&rsquo;s&nbsp;wrong&nbsp;with the&nbsp;*Jews? | I&rsquo;m *Iraqi.",
    "n2": "Iraq&rsquo;s Jewish community | goes back | about *2,600 years, | to the | Babylonian *exile. | In the early 1900s, | about *a third | of Baghdad | was Jewish.",
    "n3": "Iraq&rsquo;s first | finance minister | was *Jewish. | So were members | of its *parliament.",
    "b3": "They never *attacked anyone. | See&nbsp;for&nbsp;yourself: | the court records, | and&nbsp;the *police&nbsp;stations.",
    "n4": "~In June 1941, | a mob | turned on | Baghdad&rsquo;s Jews. | About *180 | were killed. | Some were *saved | by their | Muslim *neighbours.",
    "n5": "By 1952, | nearly the | *whole community, | about *120,000 people, | had left. | They had to | give up their | *citizenship, | and their property | was *frozen.",
    "b4": "We&nbsp;removed&nbsp;them, *deported&nbsp;them, | sent&nbsp;them&nbsp;off to&nbsp;*Israel. | We&nbsp;uprooted&nbsp;them | from their&nbsp;*roots, | and&nbsp;we&nbsp;*stole their&nbsp;property, | movable and *immovable.",
    "n6": "By 2021, | after | twenty-six centuries, | only a *handful | of Jews | were left in Iraq.",
    "n7": "And now, | a former | Iraqi lawmaker | on Arab television, | calling them | the *finest | community | in Iraq.",
}
AA = "AL ARABIYA"
CREDIT = {"X": AA}
BITECREDIT = {k: AA for k in ON}
PC = {"dangoor.jpg": "FAMILY OF HAKHAM EZRA DANGOOR, BAGHDAD, 1910 &middot; PUBLIC DOMAIN",
      "greatsyn.jpg": "SYNAGOGUE, BAGHDAD &middot; ELDORADO PHOTO POSTCARD, PUBLIC DOMAIN",
      "school59.jpg": "JEWISH SCHOOL, BAGHDAD, 1959 &middot; MAURICE SHOHET, PUBLIC DOMAIN",
      "farhudboat.jpg": "IRAQI JEWISH YOUTHS AFTER THE FARHUD, 1941 &middot; MOSHE BARUCH, PUBLIC DOMAIN",
      "imm1951.jpg": "JEWISH IMMIGRANTS FROM IRAQ, LOD, 1951 &middot; GPO, PUBLIC DOMAIN",
      "lod.jpg": "IMMIGRANTS FROM IRAQ, LOD AIRPORT, 1950 &middot; HANS PINN / GPO, PUBLIC DOMAIN",
      "tigris.jpg": "THE TIGRIS, BAGHDAD, 1932 &middot; MATSON COLLECTION, LIBRARY OF CONGRESS, PD",
      "sunset.jpg": "THE TIGRIS AT SUNSET, BAGHDAD, 1932 &middot; MATSON COLLECTION, LIBRARY OF CONGRESS, PD"}
# Picture plan. A V shot is split at the same media offset it plays at (lip sync kept); a new picture or a punch-in every 1.3-2.6 s.
# V2: every V is full frame (x 50 on the 734x1080 pre-crop); photos are full frame; titles sit over photos, never over a flat card.
PLAN = [
    ("b0", [(-2.1, "V", "b_b0_0.mp4@0", 50, ""), (-2.0, "V", "b_b0_0.mp4@2.1", 50, "z1.15"), (-1.9, "V", "b_b0_0.mp4@4.1", 50, ""),
            (1, "P", "dangoor.jpg", 50, "whip")]),                                          # "it's the Jews" lands on a Baghdad Jewish family, 1910
    ("n1", [(.55, "V", "faiq_a.mp4@0", 50, "whip"), (.45, "P", "g_chamber.jpg", 30, "whip z1.4 title:former_Iraqi_MP|FAIQ|AL-SHEIKH_ALI")]),          # 12-16 face gate: the name title moved off his close-up (its top at y 1090 sat right on his chin, face to y 1051-1100) onto the parliament chamber (no faces) on "a former member of Iraq's parliament"; tight z1.4 so it is not the same framing as n3's chamber
    ("b1", [(-0.92, "V", "b_b1_0.mp4@0", 50, "whip"), (1, "P", "tigris.jpg", 50, "whip")]),          # "I'm Iraqi" is on the wide studio shot in the source: covered
    ("n2", [(.25, "P", "g_exile.jpg", 50, "whip tag:2,600 YEARS"), (.2, "P", "sunset.jpg", 50, "whip"), (.25, "P", "greatsyn.jpg", 50, "whip"),
            (.3, "P", "dangoor.jpg", 30, "whip z1.12 title:Baghdad,_early_1900s|1_IN_3|WAS_JEWISH")]),
    ("n3", [(.5, "P", "g_tik.jpg", 50, "whip title:Iraq&rsquo;s_first_finance_minister|JEWISH"), (.5, "P", "g_chamber.jpg", 50, "whip")]),
    ("b3", [(-1.45, "V", "b_b3_0.mp4@0", 50, "whip"), (-1.55, "P", "g_ledger.jpg", 50, "whip"), (1, "V", "b_b3_0.mp4@3.0", 50, "z1.15")]),
    ("n4", [(.3, "P", "g_nightstreet.jpg", 50, "whip grey title:June_1941|THE_FARHUD"), (.22, "P", "farhudboat.jpg", 50, "whip grey"),
            (.24, "P", "g_door.jpg", 50, "whip"), (.24, "P", "g_door.jpg", 50, "z1.2")]),
    ("n5", [(.3, "P", "imm1951.jpg", 50, "whip title:by_1952|120,000|HAD_LEFT"), (.2, "P", "lod.jpg", 40, "whip"), (.25, "P", "g_passport.jpg", 50, "whip"),
            (.25, "P", "g_suitcases.jpg", 50, "whip tag:PROPERTY FROZEN")]),
    ("b4", [(-2.3, "V", "b_b4_0.mp4@0", 80, "whip"), (-2.0, "V", "b_b4_0.mp4@2.3", 50, "z1.15"), (-1.6, "V", "b_b4_0.mp4@4.3", 50, ""),
            (1, "P", "g_keys.jpg", 50, "whip")]),          # V2: b4@0 framed at x 80 - he swings from x 0.2 to 0.8 of the pre-crop in its first 2.3 s; at x 50 the full-frame crop cut his face at the right edge (1.0-1.8 s)
    ("n6", [(.55, "P", "g_emptysyn.jpg", 50, "whip title:by_2021|A_HANDFUL|OF_JEWS_LEFT"), (.45, "P", "sunset.jpg", 50, "whip z1.15")]),
    ("n7", [(-2.2, "V", "faiq_b.mp4@0", 50, "whip"), (.5, "P", "school59.jpg", 50, "whip shim"), (.5, "P", "school59.jpg", 50, "z1.15")]),
    ("end", [(1, "P", "school59.jpg", 50, "")]),
]
GEN = {"ledger": "Hands turning the pages of an old handwritten court ledger on a wooden desk, a rubber stamp and an ink pad beside it, Baghdad 1930s, hands only, no faces",
       "door": "A heavy wooden door in a narrow old Baghdad alley, opened a crack at night, warm lamplight spilling out, one hand on the edge of the door, hand only, no faces",
       "passport": "Two hands holding a plain blank 1950s travel document over a bare desk, a plain round ink stamp mark with only a simple star in it, a wooden rubber stamp beside it, no portraits, no photographs, no seals with heads, no readable text, hands only, no faces anywhere",
       "keys": "A ring of old iron house keys lying on a wooden table in front of a closed window shutter, dust in the light, 1951, no people",
       "exile": "An ancient Mesopotamian river at dawn, reed boats on the still water, palm trees and the silhouette of a ziggurat on the far bank, no people",
       "tik": "An ornate silver cylindrical Torah case in the Iraqi Jewish tradition standing on a wooden table on an embroidered cloth, warm lamplight, no people, no text",
       "chamber": "An empty 1920s parliament chamber, curved rows of wooden benches with green leather seats, tall arched windows, no people, no text",
       "nightstreet": "A narrow old Baghdad street at night in the 1940s, carved wooden balconies overhanging, shutters closed, one street lamp, no people",
       "emptysyn": "The interior of an old empty synagogue in Baghdad, dust in shafts of light, an empty wooden reader's platform under an arched brick ceiling, no people, no text",
       "suitcases": "Old leather suitcases and bundles tied with rope, stacked on the tarmac of a small 1950s airfield beside a propeller plane, no people"}
GENSTYLE = "Mixed-media hand-cut paper collage, editorial zine style, vertical. Torn paper edges, scissor-cut borders, tape corners, halftone print dot patterns, paper drop shadows. Printed-texture cut-outs from vintage photography. NOT 3D, NOT CGI. Palette: pale grey paper, charcoal black, one warm gold accent, one soft red. No text, no letters, no faces. Subject: "
