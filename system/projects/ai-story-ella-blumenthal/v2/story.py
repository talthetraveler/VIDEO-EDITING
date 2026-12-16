# 12-15b FACE GATE + Tal's ending rule (live engine): NO band / inset anywhere (Tal banned strips). The hook b0 is a full-frame re-frame
#   (x 42; captions under her chin at 1640; her own words are the captions now, the title that sat on her face is gone, no name label on
#   b0 - she says her name). b3/b5/b8 play in the "tall33" picture-in-blur window at z0.62 (captions at ~1480 under her chin, name label
#   under them). The big words Auschwitz / family / live / tomorrow do not fit under that window: plain caption words now.
#   LOOK = "deploy" (the default look printed a typed "FOLLOW THE SOCIAL ACCORDS FOR STORIES THAT UNITE PEOPLE" end card). New last
#   line n10 "Follow for more stories." (voice.py, George); n9 + n10 on telaviv_1 (her smile filled the frame: no caption slot), the
#   silent end hold is her smile, full frame, no text. The source repeats a frame about every 0.4 s (noted, left as it is).
# REBUILD 2026-12-15 (folder v2 = Frame.io "Ella Blumenthal V2" + the glitch gate, REBUILD-BRIEF-2026-12-15.md). The three number cards
# were count: rolls on #111111 (an empty near-black screen that started at "0", audit 43.5/54.7/61.9): each is now a title: over a real
# picture, the final number from the first frame (warsaw_1, birkenau_rails, g_cake). Her bites were tall50 windows: her face fills that
# window (forehead to chin y ~480-1750), so every caption (y 1322) and her name label (y 1600) sat on her mouth and chin. They are
# now the 4:3 "band" (y 420-1230, captions and label below it) and the hook is an "inset" with the title above her. z1.15 on the
# second half of each bite is gone (a cutaway sits between the halves; zoomed, the band ran down onto the captions).
# Ella Blumenthal: "wait one more day". V2 (Tal, 2026-10-13: "have her mostly speaking at the beginning, and then go into it"; V1 is story.v1.py). Her own voice carries it; narrator (ElevenLabs George) only frames it.
# Asked for by Tal 2026-10-12 ("look at the video of Ella Blumenthal and her speech of her struggle on claims conference" ... "yes yes").
# Her words: Claims Conference #RememberThis (youtube 8rKfMCPoSwU, posted 24 July 2026 for her 105th birthday; she says "103" in it). NOT cleared.
# Facts: Wikipedia + UN profile (born Warsaw 25 July 1921, youngest of seven; Warsaw Ghetto, Majdanek, Auschwitz, Bergen-Belsen; of 27 in her
# immediate family only she and her niece Roma survived; later Paris, Tel Aviv, South Africa). Roma's plea is told by the narrator in gentle words.
LOOK = "deploy"          # 12-15b: the house look (sa-story-style.md). The default look wrote a typed end card "FOLLOW THE SOCIAL ACCORDS FOR STORIES THAT UNITE PEOPLE" (Tal 12-15: replaced by the spoken "Follow for more stories."); deploy has no typed card, the gold outro follows
W = "src/8rKfMCPoSwU.mp4"
BOX = "crop=926:870:376:0"         # her picture inside the Claims Conference frame, above their subtitles
VOICE = "JBFqnCBsd6RMkjVDRZzb"     # George
L = [("n2", "Ella was born in Warsaw in 1921, the youngest of seven children. She lived through the Warsaw Ghetto, and then three camps."),
     ("n4", "One day, Roma told her she could not go on. She wanted them both to give up."),
     ("n6", "They waited. One more day became liberation. Of twenty-seven people in her family, only Ella and Roma survived."),
     ("n7", "Ella built a new life in South Africa. In July 2026, she turned one hundred and five."),
     ("n9", "This story is proof that sometimes, hope is just one more day."),
     ("n10", "Follow for more stories.")]          # Tal 2026-12-15: the last spoken line, exactly (sa-story-style.md 2.9)
ON = {"b0": (W, [(0.45, 6.45)], (0.45, 6.5), "crop=926:690:376:180"),          # V2: she opens the video herself; this crop also drops their caption box at the top of her picture
      "b3": (W, [(27.0, 40.1)], (27.0, 40.15), BOX),
      "b5": (W, [(61.5, 78.4)], (61.5, 78.45), BOX),
      "b8": (W, [(85.4, 103.25)], (85.4, 103.3), BOX)}
CLIPS = {"open": (W, 0.4, 3.6, 1.0, BOX), "wait": (W, 63.2, 67.4, 1.0, BOX), "smile": (W, 104.8, 110.4, 1.0, BOX)}          # "open" stops before their own caption box appears at about 4 s
VID = {k: f"src/{k}.mp4" for k in CLIPS}
SEQ = [("b0", .07), ("b3", .25), ("n4", .25), ("b5", .05), ("n2", .25), ("n6", .25), ("n7", .25), ("b8", .30), ("n9", .40), ("n10", .30)]          # rebuild: b0 .25 -> .07 and b5 .30 -> .05, so each bite ends inside its file (b0 6.07 of 6.10, b5 16.95 of 16.97; V2 froze 0.15 / 0.23 s); 0.45 s after "live." stays
WHO = {"b3": "ELLA BLUMENTHAL &middot; AUSCHWITZ SURVIVOR", "b5": "ELLA BLUMENTHAL &middot; AUSCHWITZ SURVIVOR", "b8": "ELLA BLUMENTHAL &middot; AUSCHWITZ SURVIVOR"}
END = ("TODAY", "TOMORROW.")
TEXT = {
    "b0": "My name is | Ella Blumenthal | and I&rsquo;m an | Auschwitz survivor.",          # 12-15b: the "~" (no caption) was for the hook title, which sat on her face and is gone: her own words are the captions
    "n2": "Ella was born | in *Warsaw | in 1921, | ~the youngest | ~of seven children. | She lived through | the Warsaw Ghetto, | ~and then | ~three camps.",
    "b3": "When I was | in Auschwitz, | I had already lost | my entire family | and survived | only with | my niece, | *Roma.",
    "n4": "One day, | Roma told her | she could not | *go on. | She wanted them both | to *give up.",
    "b5": "I convinced her | to wait | *one more day, | and then again | to wait | *another day, | because I wasn&rsquo;t | ready to die. | I wanted | to live.",
    "n6": "They *waited. | One more day | became *liberation. | ~Of twenty-seven people | ~in her family, | ~only Ella and Roma | ~survived.",
    "n7": "Ella built | a new life | in *South Africa. | ~In July 2026, | ~she turned | ~one hundred and five.",
    "b8": "I have lived my life | always believing | that tomorrow | will be better | than *today, | and that I will | *never give up, | no matter what.",
    "n10": "Follow for | more stories.",
    "n9": "This story is proof | that sometimes, | hope is just | *one more day.",
}
CC = "CLAIMS CONFERENCE &middot; #REMEMBERTHIS"
CREDIT = {"X": CC, "open": CC, "wait": CC, "smile": CC}
BITECREDIT = {"b0": CC, "b3": CC, "b5": CC, "b8": CC}
WC = " &middot; WIKIMEDIA COMMONS"
PC = {"warsaw_1.jpg": "WARSAW, 1930s &middot; WILLEM VAN DE POLL, CC0", "warsaw_2.jpg": "WARSAW, 1930s &middot; WILLEM VAN DE POLL, CC0", "ghetto_1.jpg": "WARSAW GHETTO WALL &middot; PUBLIC DOMAIN", "ghetto_2.jpg": "WARSAW GHETTO WALL &middot; ADRIAN GRYCUK, CC BY-SA",
      "fence_1.jpg": "AUSCHWITZ-BIRKENAU &middot; DUDVA, CC BY-SA", "fence_2.jpg": "AUSCHWITZ-BIRKENAU &middot; PUBLIC DOMAIN", "fence_3.jpg": "AUSCHWITZ-BIRKENAU &middot; PUBLIC DOMAIN", "majdanek_1.jpg": "MAJDANEK &middot; PUBLIC DOMAIN",
      "birkenau_gate_tracks_2019.jpg": "AUSCHWITZ-BIRKENAU" + WC, "birkenau_rails.jpg": "AUSCHWITZ-BIRKENAU" + WC, "capetown_1.jpg": "CAPE TOWN &middot; DANIEL CASE, CC BY-SA", "capetown_2.jpg": "CAPE TOWN &middot; DANIEL CASE, CC BY-SA", "telaviv_1.jpg": "TEL AVIV &middot; PUBLIC DOMAIN"}
PLAN = [
    ("b0", [(1, "V", "b_b0_0.mp4@0", "tall42", "z0.62 glow")]),          # 12-16 face gate: full frame her face filled the screen (to y 1759) - no slot for "My name is / Ella Blumenthal / and I'm an / Auschwitz survivor." -> the same picture-in-blur window (z0.62) as her other bites b3/b5/b8          # rebuild: "inset" (4:3 picture at y 600-1215 on paper) puts the title ABOVE her (y 300) - in tall50 the title (y 1090) and the name label sat on her mouth and chin. The arrow is dropped (it pointed at y 700, above the inset)
    ("b3", [(-5.5, "V", "b_b3_0.mp4@0", "tall33", "z0.62 whip"), (-3.6, "P", "birkenau_gate_tracks_2019.jpg", 50, ""), (-3.05, "V", "b_b3_0.mp4@9.1", "tall33", "z0.62"), (1, "P", "fence_2.jpg", 50, "whip")]),          # rebuild: her picture ends after "my niece," (file 12.15; V2 ran to 13.35 of a 13.17 s file = 0.18 s frozen); n4's opening fence comes in under "Roma" (1.2 s)
    ("n4", [(.5, "P", "fence_3.jpg", 50, ""), (.5, "P", "g_hands.jpg", 50, "")]),          # rebuild: fence_2 moved into b3's tail; fence_3 (V1's "her niece wanted to give up" picture) opens n4
    ("b5", [(-6.2, "V", "b_b5_0.mp4@0", "tall33", "z0.62 whip"), (-3.4, "P", "g_tally.jpg", 50, ""), (-3.0, "P", "fence_1.jpg", 50, ""), (1, "V", "b_b5_0.mp4@12.6", "tall33", "z0.62")]),
    ("n2", [(.34, "P", "warsaw_2.jpg", 50, "whip"), (.16, "P", "warsaw_1.jpg", 50, "title:the_youngest_of|7|CHILDREN"), (.20, "P", "ghetto_2.jpg", 50, ""), (.30, "X2", "paper.jpg", 50, "check:#efe8dc|Three_camps|Majdanek|Auschwitz|Bergen-Belsen")]),          # 12-15b deploy look: the title starts on "youngest" (it started under "in 1921" = text on text) and ends before "She lived through"; the check card waits for "the Warsaw Ghetto" to be read
    ("n6", [(.26, "P", "g_tally.jpg", 50, "whip"), (.24, "P", "g_gate.jpg", 50, ""), (.5, "P", "birkenau_rails.jpg", 50, "title:of_27_in_her_family|2|SURVIVED")]),
    ("n7", [(.27, "P", "capetown_1.jpg", 50, "whip"), (.73, "P", "g_cake.jpg", 50, "title:in_July_2026_she_turned|105")]),          # rebuild: the cake carries the 105 (cut before "In July")
    ("b8", [(-6.0, "V", "b_b8_0.mp4@0", "tall33", "z0.62 whip"), (-3.4, "P", "g_sunrise.jpg", 50, ""), (-3.0, "P", "capetown_2.jpg", 50, ""), (-4.72, "V", "b_b8_0.mp4@12.4", "tall33", "z0.62"), (1, "P", "g_sunrise.jpg", 50, "whip")]),          # rebuild: her picture ends after "no matter" (file 17.12; V2 ran to 18.15 of 17.90 = 0.25 s frozen); the sunrise comes in under "what." (1.03 s)
    ("n9", [(1, "P", "telaviv_1.jpg", 50, "shim")]),          # 12-15b: her smile (narrator over it) filled the frame forehead to chin - no caption slot; Tel Aviv, where she rebuilt her life after the war, carries the meaning line          # rebuild: the sunrise moved into b8's tail; her smile carries the last line (@0.6-4.9 of 5.6 s)
    ("n10", [(1, "P", "telaviv_1.jpg", 50, "")]),          # 12-15b: "Follow for more stories." (the same photo carries on)
    ("end", [(1, "smile", 0.6, 35, "")]),          # 12-15b: the last picture is HER smile, full frame, with no text on it (the end hold has no voice and no captions)
]
GEN = {"hands": "Two pairs of women's hands holding each other tightly, seen very close, worn striped sleeves, a wooden bunk behind. Hands only, no faces, no bodies",
       "tally": "Pencil tally marks scratched in rows on a rough wooden plank, one fresh mark at the end, a thin shaft of morning light across it, no people",
       "gate": "An open iron gate at dawn with a wide empty road beyond it and birds in a pale sky, barbed wire fence posts left behind at the edges, no people",
       "cake": "A birthday cake crowded with dozens of small lit candles on a lace tablecloth, flowers in a vase, warm window light, no people, no photographs",
       "sunrise": "Sunrise over the sea seen through an open window with a white curtain moving, a cup of tea on the sill, warm gold light, no people"}
GENSTYLE = "Mixed-media hand-cut paper collage, editorial zine style, vertical. Torn paper edges, scissor-cut borders, tape corners, halftone print dot patterns, paper drop shadows. Printed-texture cut-outs from vintage photography. NOT 3D, NOT CGI. Palette: pale grey paper, charcoal black, one warm gold accent, one soft red. No text, no letters, no faces. Subject: "
