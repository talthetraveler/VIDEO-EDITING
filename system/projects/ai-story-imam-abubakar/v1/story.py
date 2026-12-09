# Imam Abdullahi Abubakar: "I did not allow them to harm my guests". V1, 2026-11-23. DeployTLV "THE STORY" in Social Accords gold
# (formats/ai-story-reel.md 0c), built on the Dalia Ziada v1 template. His own (English, as published) voice opens and closes it; a man he
# sheltered speaks in the middle; the narrator (George) joins it up. Script + fact ledger: script.md.
# E = "Chatting with a Hero - Imam Abdulahi", U.S. Embassy Nigeria (YouTube aHvr8BFHVA4). A US-government production; the English is the
#     Embassy's own (whether it is his voice or an interpreter's could not be confirmed by listening: see script.md).
# T = "ABUBAKAR ABDULLAHI: Community Celebrates Honoured Imam Who Saves 262 Christians", Trust TV (YouTube 5RAeOP3cV-w), 24 Oct 2022.
#     Third-party Nigerian news footage, NOT cleared; a faint centred TRUST TV watermark stays in every T shot.
E = "A:/CLAUDE WORK/imam/aHvr8BFHVA4.mp4"
T = "A:/CLAUDE WORK/imam/5RAeOP3cV-w.mp4"
CE = "crop=960:1080:288:0"          # Embassy close-up: his face sits at 23-54% of the width; checked on 10 stills (stills/e_grid.jpg)
CT = "crop=684:762:810:8"           # Trust TV ward head: drops the 8 px black line at the top, the Trust logo (top left) and the NEWS UPDATE lower thirds (from y 778); checked on stills
CTW = "crop=1152:648:384:108"       # Trust TV village B-roll, 16:9 band without logo or strap
VOICE = "JBFqnCBsd6RMkjVDRZzb"      # George
SPEED = 1.08
L = [("n1", "That's Imam Abdullahi Abubakar. His guests that day were 262 neighbours, most of them Christian."),
     ("n2", "June 2018, central Nigeria. Gunmen attacked the villages nearby, and families ran to his mosque."),
     ("n3", "He hid the women in his house, and the men inside the mosque."),
     ("n4", "When the armed men came for them, he refused to hand them over. He offered his own life for theirs, and they left."),
     ("n5", "Why risk his life? He said the answer went back decades."),
     ("n6", "In 2019, America gave him its Religious Freedom Award. He died in January 2026, aged ninety."),
     ("n7", "262 people survived because one man opened his door.")]
ON = {"b0": (E, [(253.48, 259.33)], (253.48, 259.95), CE),          # cold open: "It was a tense moment. But I did not give up, or allow them to harm my guests."
      "b1": (E, [(216.72, 222.75)], (216.72, 223.40), CE),          # "I beckoned everyone fleeing, both Muslims and Christians, to come in there for protection."
      "s2": (T, [(98.88, 104.70)], (98.88, 105.30), CT),            # ward head Da Mafulul Mangai: "I meet our people, Christians inside the mosque and Muslims inside the mosque."
      "b3": (E, [(522.80, 530.25)], (522.80, 530.90), CE),          # "the non-Muslim natives gave us the land on which the mosque is built, because of the trust and understanding between us."
      "b5": (E, [(767.06, 770.25)], (767.06, 771.00), CE)}          # "God wants us to live together in peace."
CLIPS = {"v_vil2": (T, 9.5, 13.3, 1.0, CTW),         # houses and a path
         "v_vil4": (T, 180.0, 184.2, 1.0, CTW),      # arched building, red-earth road (NOT claimed to be the mosque)
         "v_imam_a": (E, 182.0, 190.0, 1.0, CE),     # the imam talking (under narration)
         "v_imam_b": (E, 306.5, 312.0, 1.0, CE),     # the imam gesturing as he describes pleading
         "v_imam_c": (E, 856.2, 862.0, 1.0, CE)}     # the imam smiling at the end of the interview
SEQ = [("b0", .30), ("n1", .20), ("n2", .20), ("b1", .25), ("n3", .15), ("s2", .30), ("n4", .25), ("n5", .20), ("b3", .30),
       ("n6", .30), ("b5", .35), ("n7", .40)]
IM = "IMAM ABDULLAHI ABUBAKAR &middot; NGHAR, NIGERIA"
WHO = {"b0": IM, "b1": IM, "s2": "DA MAFULUL MANGAI &middot; SHELTERED IN THE MOSQUE", "b3": IM}
END = ("DIFFERENT", "TOGETHER.")
TEXT = {
    "b0": "It was | a *tense moment. | But I did *not | give up, | or allow them | to harm | my *guests.",
    "n1": "~That&rsquo;s Imam | ~Abdullahi Abubakar. | His guests | that day were | *262 neighbours, | most of them | *Christian.",
    "n2": "~June 2018, | ~central Nigeria. | Gunmen attacked | the villages nearby, | and families ran | to his *mosque.",
    "b1": "I beckoned | everyone fleeing, | both *Muslims | and *Christians, | to come in there | for *protection.",
    "n3": "He hid the women | in his *house, | and the men | inside the *mosque.",
    "s2": "I meet | our people, | *Christians | inside the mosque, | and *Muslims | inside the mosque.",
    "n4": "When the armed men | came for them, | he *refused | to hand them over. | He offered | his own *life | for theirs, | and they *left.",
    "n5": "Why risk | his life? | He said | the answer | went back *decades.",
    "b3": "The non-Muslim | natives | *gave us the land | on which | the mosque is built, | because of the *trust | and understanding | between us.",
    "n6": "~In 2019, | ~America gave him | ~its Religious | ~Freedom Award. | He died | in January 2026, | aged *ninety.",
    "b5": "God wants us | to live *together | in *peace.",
    "n7": "*262 people | survived | because one man | opened his *door.",
}
EMB = "U.S. EMBASSY NIGERIA"
TTV = "TRUST TV, 2022"
CREDIT = {"X": EMB}
BITECREDIT = {"b0": EMB, "b1": EMB, "s2": TTV, "b3": EMB, "b5": EMB}
PC = {"imam_smile.jpg": "IMAM ABDULLAHI ABUBAKAR &middot; " + EMB, "imam_listen.jpg": "IMAM ABDULLAHI ABUBAKAR &middot; " + EMB,
      "imam_852.jpg": "IMAM ABDULLAHI ABUBAKAR &middot; " + EMB, "v_imam_a.mp4@3.50": EMB,
      "jos_hills.jpg": "JOS, PLATEAU STATE &middot; IBJAJA055, CC BY-SA 4.0",
      "v_vil2.mp4@0": "NGHAR VILLAGE &middot; " + TTV, "imam_think.jpg": "IMAM ABDULLAHI ABUBAKAR &middot; " + EMB,
      "vom.jpg": "VOM, PLATEAU STATE &middot; AARON288, CC BY-SA 4.0",
      "v_vil4.mp4@0": "NGHAR VILLAGE &middot; " + TTV,
      "v_imam_a.mp4@0": EMB, "v_imam_b.mp4@0": EMB, "v_imam_c.mp4@0": EMB}
PLAN = [
    ("b0", [(-2.00, "V", "b_b0_0.mp4@0", "tall50", ""), (-2.05, "V", "b_b0_0.mp4@2.00", "tall50", "z1.2"), (1, "V", "b_b0_0.mp4@4.05", "tall50", "z1.38")]),
    ("n1", [(-1.70, "P", "imam_smile.jpg", 50, "whip title:Imam|ABDULLAHI|ABUBAKAR"), (.5, "V", "v_imam_a.mp4@0", "tall50", "whip num:262"), (.5, "P", "imam_852.jpg", 50, "whip")]),
    ("n2", [(.34, "P", "jos_hills.jpg", 50, "whip title:23_June|2018"), (.33, "P", "vom.jpg", 50, "whip"), (.33, "P", "g_path.jpg", 50, "")]),
    ("b1", [(-2.60, "V", "b_b1_0.mp4@0", "tall50", "whip"), (-1.80, "P", "g_door.jpg", 50, ""), (1, "V", "b_b1_0.mp4@4.40", "tall50", "z1.2")]),
    ("n3", [(.5, "P", "g_house.jpg", 50, "whip"), (.5, "P", "g_floor.jpg", 50, "")]),
    ("s2", [(-2.00, "V", "b_s2_0.mp4@0", "tall50", "whip"), (-2.10, "V", "b_s2_0.mp4@2.00", "tall50", "z1.15"), (1, "V", "b_s2_0.mp4@4.10", "tall50", "z1.3")]),
    ("n4", [(.33, "P", "g_shoes.jpg", 50, "whip"), (.34, "V", "v_imam_b.mp4@0", "tall50", ""), (.33, "P", "g_hands.jpg", 50, "")]),
    ("n5", [(.5, "V", "v_imam_b.mp4@3.0", "tall50", "whip z1.15"), (.5, "P", "imam_think.jpg", 43, "whip")]),
    ("b3", [(-2.00, "V", "b_b3_0.mp4@0", "tall50", "whip"), (-2.00, "P", "g_earth.jpg", 50, ""), (-1.90, "V", "b_b3_0.mp4@4.00", "tall50", "z1.2"), (1, "V", "b_b3_0.mp4@5.90", "tall50", "z1.38")]),
    ("n6", [(-3.20, "P", "imam_listen.jpg", 50, "whip title:2019|RELIGIOUS|FREEDOM_AWARD"), (.22, "V", "v_imam_a.mp4@3.50", "tall50", "z1.15"), (.23, "P", "imam_852.jpg", 50, "whip z1.15"), (.23, "P", "g_lamp.jpg", 50, "")]),
    ("b5", [(-1.80, "V", "b_b5_0.mp4@0", "tall50", "whip"), (1, "V", "b_b5_0.mp4@1.80", "tall50", "z1.25")]),
    ("n7", [(.55, "V", "v_imam_c.mp4@0", "tall50", "whip"), (.45, "P", "g_door2.jpg", 50, "shim")]),
    ("end", [(1, "P", "imam_smile.jpg", 50, "")]),
]
# Agnes illustrations: places, objects and hands only. Never a face standing in for him or for anyone he saved. Daylight: it began about
# 3:30 pm, after the mid-afternoon prayer (his own account, Embassy interview 3:02).
GEN = {"path": "A red-earth village footpath between mud-brick houses with rusty tin roofs, rocky green hills of central Nigeria behind, many footprints in the dust, afternoon light, no people",
       "door": "Seen from inside a dim mud-brick room, a plain wooden door standing wide open onto a sunny red-earth village yard with a tree and tin-roofed houses, central Nigeria, afternoon, no domes, no people",
       "house": "A small mud-brick house with a tin roof in a Nigerian village, its wooden door half open, colourful wrapper cloths hanging on a line outside, afternoon, no people",
       "floor": "Rows of woven prayer mats on the floor of a simple mud-brick village mosque, afternoon light falling through a small window, no people",
       "shoes": "Dozens of pairs of sandals and small children's shoes left together outside the entrance of a simple village mosque, afternoon light, no people",
       "hands": "A very old Black African man's dark-skinned weathered hand, white kaftan sleeve, gently holding a young Black child's small dark-skinned hand, close-up, hands only, warm light, no faces",
       "earth": "Two pairs of dark-skinned Black African hands, one pouring a handful of dry brown farm soil into the other, a green farm field behind, hands only, no faces",
       "lamp": "A simple oil lamp glowing on the windowsill of a mud-brick house at dusk, rocky hills of central Nigeria beyond, no people",
       "door2": "A wide-open wooden door with warm golden light pouring out onto a red-earth path at dusk, a small village mosque, no people"}
GENSTYLE = "Mixed-media hand-cut paper collage, editorial zine style, vertical. Torn paper edges, scissor-cut borders, tape corners, halftone print dot patterns, paper drop shadows. Printed-texture cut-outs from vintage photography. NOT 3D, NOT CGI. Palette: warm sand and pale grey paper, charcoal black, one warm gold accent, one soft green. No text, no letters, no faces. Subject: "
