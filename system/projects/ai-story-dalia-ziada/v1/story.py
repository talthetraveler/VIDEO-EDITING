# Dalia Ziada: "I fell in love with Judaism". V1, 2026-11-23. Tal: "make a script about ... a high quality video ... an amazing story ...
# you see how they found a real clip online of someone speaking, and then they integrated that with the story" (DeployTLV "THE STORY",
# formats/ai-story-reel.md 0c). Her own voice carries it; the narrator (George) only joins it up. Script + fact ledger: script.md.
# Her words: "I Risked Everything To Stand With Israel | Dalia Ziada (Part 1)", Here I Am With Shai Davidai, YouTube J1Q-3c8qkvw. NOT cleared;
# Tal asked for real clips of the subject (LESSONS 105) and named this source himself (his PDF, reference 01).
LOOK = "deploy"          # 2026-11-25: the house look the other 15 have (Tal: "with our new font")
W = "A:/CLAUDE WORK/dalia/part1.mp4"
CU = "crop=960:1080:576:0"          # her close-up camera, face at 50-58% of the width
WIDE = "crop=740:830:20:110"        # the wide two-shot, cropped onto her chair (left of frame); checked on a still
VOICE = "JBFqnCBsd6RMkjVDRZzb"      # George
L = [("n1", "That's Dalia Ziada, an Egyptian Muslim, raised to see Israel as the enemy. Standing up for Israel cost her her home. This is her story."),
     ("n2", "At eighteen, as a freshman in Cairo, she marched against Israel with everyone else. Then the organizers brought out the flags."),
     ("n3", "The organizers were the Muslim Brotherhood. So she went and studied everything she had been taught. Israel. Islam. Judaism."),
     ("n4", "She spent the next twenty years on Muslim and Jewish dialogue, and helped lead Egypt's revolution in 2011."),
     ("n5", "Then came October 7th."),
     ("n6", "She was accused of treason and of spying for Israel. She got death threats, and had to leave Egypt."),
     ("n7", "She lost her home for saying it. She's still saying it.")]
ON = {"b0": (W, [(563.30, 566.36)], (563.30, 566.75), CU),           # cold open: "I fell in love with Judaism. It's a great, great religion"
      "b1": (W, [(312.10, 318.74)], (312.10, 319.10), CU),           # "the media, the school, the mosque ..."
      "b2a": (W, [(450.95, 455.34)], (450.95, 455.40), WIDE),        # "they started by burning the Israeli flag, and then the American flag"
      "b2b": (W, [(459.50, 467.98)], (459.50, 468.40), CU),          # camera changes to her close-up at 459.71
      "b3": (W, [(170.98, 178.20)], (170.98, 178.25), CU),           # picture here is the HOST camera: covered with her photos
      "b4": (W, [(117.88, 124.20)], (117.88, 124.65), CU)}           # "a better Middle East ... living with everyone happily"
SEQ = [("b0", .30), ("n1", .20), ("b1", .25), ("n2", .20), ("b2a", .05), ("b2b", .30), ("n3", .25), ("n4", .25), ("n5", .20), ("b3", .30), ("n6", .25), ("b4", .35), ("n7", .40)]
WHO = {"b0": "DALIA ZIADA &middot; EGYPTIAN ACTIVIST", "b1": "DALIA ZIADA &middot; EGYPTIAN ACTIVIST", "b2b": "DALIA ZIADA &middot; EGYPTIAN ACTIVIST", "b4": "DALIA ZIADA &middot; EGYPTIAN ACTIVIST"}
END = ("ENEMY", "FRIEND.")
TEXT = {
    "b0": "And I fell | in love with | *Judaism. | It&rsquo;s a great, | great religion.",
    "n1": "~That&rsquo;s | ~Dalia Ziada, | an *Egyptian Muslim, | raised to see | *Israel | as the *enemy. | Standing up | for Israel | cost her | her *home. | !This is her story.",
    "b1": "The media, | the school, | the *mosque | is telling us | that the Jewish people | are our *enemies, | and Israel | is our *enemy.",
    "n2": "At *eighteen, | as a freshman | in *Cairo, | she marched | against Israel | with everyone else. | Then the organizers | brought out | the *flags.",
    "b2a": "They started | by burning | the *Israeli flag, | and then | the *American flag.",
    "b2b": "And then | they burned | the *Egyptian flag. | And this was | the moment, | literally the moment | I got out | of the *ideological box.",
    "n3": "The organizers were | the *Muslim Brotherhood. | So she went | and studied | everything | she had been taught. | ~Israel. | ~Islam. | ~Judaism.",
    "n4": "She spent | the next *twenty years | on Muslim | and Jewish *dialogue, | and helped lead | Egypt&rsquo;s *revolution | in 2011.",
    "n5": "~Then came | ~October 7th.",
    "b3": "So I had to | *stand up. | I had to | *speak up. | I had to tell | my people | that this is | not acceptable. | This is *wrong.",
    "n6": "She was accused | of *treason | and of spying | for Israel. | She got | *death threats, | and had to | *leave Egypt.",
    "b4": "A better | Middle East, | a *calmer | Middle East, | where everyone | is living | with everyone | *happily.",
    "n7": "She lost her home | for saying it. | She&rsquo;s *still | *saying it.",
}
HI = "HERE I AM WITH SHAI DAVIDAI"
CREDIT = {"X": HI}
BITECREDIT = {"b0": HI, "b1": HI, "b2a": HI, "b2b": HI, "b3": HI, "b4": HI}
PC = {"dz_1.jpg": "DALIA ZIADA &middot; CC BY-SA 4.0", "dz_2.jpg": "DALIA ZIADA &middot; CC BY-SA 4.0", "dz_author.jpg": "DALIA ZIADA &middot; MAIBRAHIMY, CC BY-SA 4.0",
      "dz_casual.jpg": "DALIA ZIADA &middot; CC BY-SA 4.0", "cairo_univ.jpg": "CAIRO UNIVERSITY &middot; SAMIR I. SHARBATY, CC BY-SA 3.0",
      "tahrir_1.jpg": "TAHRIR SQUARE, FEB 2011 &middot; MONA, CC BY 2.0",
      "il_flag_cairo.jpg": "ISRAELI EMBASSY, CAIRO 2011 &middot; GIGI IBRAHIM, CC BY 2.0",
      "mb_rally.jpg": "MUSLIM BROTHERHOOD RALLY, CAIRO 2012 &middot; VOA, PUBLIC DOMAIN",
      "g_freshman.jpg": "ILLUSTRATION &middot; AI IMAGE", "g_march2000.jpg": "ILLUSTRATION &middot; AI IMAGE",
      "g_usflag.jpg": "ILLUSTRATION &middot; AI IMAGE", "g_egflag.jpg": "ILLUSTRATION &middot; AI IMAGE"}
PLAN = [
    ("b0", [(1, "V", "b_b0_0.mp4@0", "tall50", "")]),
    ("n1", [(.36, "P", "dz_1.jpg", 67, "whip title:an_Egyptian_Muslim|DALIA|ZIADA"), (.30, "P", "g_classroom.jpg", 50, ""), (1, "P", "g_leaving.jpg", 50, "whip")]),
    ("b1", [(1, "V", "b_b1_0.mp4@0", "tall50", "whip")]),
    # Tal 2026-11-26: "make sure the picture actually correlates to what she's talking about" - every flag on its own word, the
    # 18-year-old is an 18-year-old, the Muslim Brotherhood is the Muslim Brotherhood (real VOA photo).
    ("n2", [(.5, "P", "g_freshman.jpg", 50, "whip title:in_2000_she_was|18"), (.5, "P", "g_march2000.jpg", 50, "")]),
    ("b2a", [(-1.40, "V", "b_b2a_0.mp4@0", "tall50", "whip"), (-2.08, "P", "il_flag_cairo.jpg", 59, "z1.35"), (1, "P", "g_usflag.jpg", 50, "")]),          # "the Israeli flag" @1.48, "the American flag" @3.30
    ("b2b", [(-2.60, "P", "g_egflag.jpg", 50, ""), (1, "V", "b_b2b_0.mp4@2.60", "tall50", "")]),          # "they burned the Egyptian flag" (0-1.9) on a burning Egyptian flag          # 2026-11-25: was a 0.30 s flash of the flag (a glitch); now the burning flag holds over "they burned the Egyptian flag"
    ("n3", [(-1.90, "P", "mb_rally.jpg", 50, "whip"), (.4, "P", "g_books.jpg", 50, "whip"), (.6, "X2", "paper.jpg", 50, "check:#efe8dc|She_studied|Israel|Islam|Judaism cuts:cut_books")]),          # "the Muslim Brotherhood" on their real rally
    ("n4", [(.45, "P", "dz_2.jpg", 22, "whip"), (.55, "P", "tahrir_1.jpg", 50, "")]),
    ("n5", [(1, "P", "g_candles.jpg", 50, "whip grey title:then_came|OCTOBER_7")]),
    ("b3", [(.5, "P", "dz_author.jpg", 50, "whip"), (.5, "P", "g_typing.jpg", 50, "")]),
    ("n6", [(.5, "P", "g_phone.jpg", 50, "whip"), (.5, "P", "g_suitcase.jpg", 50, "")]),
    ("b4", [(1, "V", "b_b4_0.mp4@0", "tall50", "whip")]),
    ("n7", [(.45, "P", "g_keys.jpg", 50, "whip"), (1, "P", "dz_casual.jpg", 50, "whip shim")]),
    ("end", [(1, "P", "dz_casual.jpg", 50, "")]),          # same photo continuing (adjacent, not a repeat)
]
GEN = {"classroom": "An old Egyptian school classroom, wooden desks in rows, an open Arabic schoolbook on a desk, a blackboard, warm afternoon light, no people",
       "march": "A crowd of university students marching on a campus seen from behind, raised fists and handmade banners without readable text, Cairo, 2000, no faces",
       "flag": "A plain white cloth flag on a pole catching fire at its corner against a dark night sky, smoke, no symbols, no text, no people",
       "books": "Hands opening several old books on a library desk, a Torah scroll, a Quran on a wooden stand and a notebook full of handwriting, warm lamp light, hands only, no faces",
       "phone": "A smartphone lying face up on a dark kitchen table at night, its screen glowing with a stack of blurred notifications, no readable text, no people",
       "leaving": "A woman seen from behind at an airport window at dusk, a single carry-on bag beside her, planes outside, back only, no face",
       "candles": "Rows of small memorial candles burning at night on stone steps, no people, no text",
       "typing": "A woman's hands typing on a laptop at a kitchen table late at night, a cup of tea, hands only, no face, no readable screen",
       "keys": "A set of house keys left on an empty windowsill of a bare apartment, morning light, no people",
       "suitcase": "A packed suitcase standing by an open apartment door at night, a coat over it, the hallway light on, no people"}
GENSTYLE = "Cinematic documentary photograph, 35mm film, natural light, realistic, vertical frame. "          # 2026-11-25 Tal: no collage. The g_ pictures are now Nano Banana 2 stills from OpenArt (LESSONS 264); the old collage ones are in photos/_collage/
