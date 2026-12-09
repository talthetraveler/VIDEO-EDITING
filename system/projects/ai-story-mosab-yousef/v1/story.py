# Mosab Hassan Yousef: "Then you must kill me first". V1, 2026-11-23. DeployTLV "THE STORY" look in Social Accords gold (formats/ai-story-reel.md 0c).
# His real voice carries it; the narrator (George) only joins it up. Script + fact ledger: script.md.
# His words: "WAKE UP, AMERICA! Son Of Hamas, Mosab Hassan Yousef ...", Being Jewish with Jonah Platt, YouTube qGjfN5iXPNw (recorded live
# 30 Aug 2026, Jewish American Summit). NOTE: the URL in the brief (-pyL58xD8EM) is a Dr. Phil monologue with no Mosab in it.
# NOT cleared; credited on screen. Bites chosen ONLY from his personal lines; most of this interview is anti-Muslim rhetoric we do not use.
LOOK = "deploy"          # 2026-11-25: the house look the other 15 have (Tal: "with our new font")
W = "A:/CLAUDE WORK/mosab/src.mp4"
CUA = "crop=960:1080:540:0"          # his close-up 2766.5-2810: face at x~1020; Birthright logo (x>1510) cropped out. Checked on stills 2767.4/2777.5/2800.3/2807.5
CUB = "crop=960:1080:400:0"          # his close-up 2543.3-2548: face at x~880. Checked 2544.0/2547.2
SIDEM = "crop=832:936:784:0"         # side two-shot 2577-2581: host's face (x~660) and the low-right logo both out. Checked 2577.3/2578.6/2580.3
SIDEH = "crop=832:936:864:0"         # side two-shot 729.4-733.96. Checked 729.6/731.5/733.8
VOICE = "JBFqnCBsd6RMkjVDRZzb"      # George
SPEED = 1.12
L = [("n1", "That's Mosab Hassan Yousef, talking to his own father, a co-founder of Hamas. The son went on to secretly work for Israel. This is his story."),
     ("n2", "The eldest son, seen as his heir. At ten, he was arrested for throwing rocks. In 1996, Israel's Shin Bet arrested him again."),
     ("n3", "In prison, he watched Hamas leaders torture their fellow prisoners. So he agreed to work for Israel."),
     ("n4", "The Shin Bet called him its most valuable source inside Hamas. His tips stopped dozens of suicide bombings. His condition, he says: arrest them, don't kill them."),
     ("n5", "His father disowned him. Since 2007, he has lived in America."),
     ("n6", "He grew up wanting to be a fighter. Now he calls Israel home.")]
ON = {"b0a": (W, [(2800.13, 2804.40)], (2800.13, 2804.75), CUA),   # cold open: "You want to kill the Jews, then you must kill me first."
      "b0b": (W, [(2807.23, 2808.20)], (2807.23, 2808.60), CUA),   # "But you can't."  (3.2 s of silence before it cut out)
      "b1a": (W, [(2767.19, 2771.28)], (2767.19, 2771.55), CUA),   # "I had a life back in Ramallah."
      "b1b": (W, [(2775.24, 2778.42)], (2775.24, 2778.80), CUA),   # "I had status. I had a family."  ("I was protected, I was well(-funded)" dropped)
      "b2": (W, [(727.60, 736.15)], (729.47, 733.92), SIDEH),      # "When I wake up in the morning ... This is not how I start my day." picture = side shot only (starts 1.87 s into the sound)
      "b4a": (W, [(2540.60, 2542.20)], (2540.60, 2542.20), CUB),   # "Israel is my home."  picture is the WIDE stage shot: sound only, covered with photos
      "b4b": (W, [(2543.80, 2547.38)], (2543.80, 2547.75), CUB),   # "So is the United States."
      "b5": (W, [(2577.15, 2580.40)], (2577.15, 2580.80), SIDEM)}  # "It's a miracle that Israel is still standing."
SEQ = [("b0a", .25), ("b0b", .30), ("n1", .20), ("b1a", .15), ("b1b", .25), ("n2", .20), ("n3", .20), ("n4", .25), ("b2", .30),
       ("n5", .25), ("b4a", .20), ("b4b", .25), ("b5", .30), ("n6", .40)]
NAME = "MOSAB HASSAN YOUSEF"
WHO = {"b0a": NAME, "b4b": NAME}
END = ("ENEMY", "HOME.")
TEXT = {
    "b0a": "You want | to kill | the *Jews, | then you must | kill *me | *first.",
    "b0b": "But you *can&rsquo;t.",
    "n1": "~That&rsquo;s | ~Mosab Hassan Yousef, | talking to | his own *father, | a co-founder | of *Hamas. | The son | went on | to *secretly | work for *Israel. | !This is his story.",
    "b1a": "I had a life | back in | *Ramallah.",
    "b1b": "I had *status. | I had | a *family.",
    "n2": "The eldest son, | seen as | his *heir. | At *ten, | he was arrested | for throwing *rocks. | In *1996, | Israel&rsquo;s *Shin Bet | arrested him | again.",
    "n3": "In prison, | he watched | Hamas leaders | *torture | their fellow | prisoners. | So he agreed | to work | for *Israel.",
    "n4": "The Shin Bet | called him | its most *valuable | source | ~inside Hamas. | His tips | stopped *dozens | of suicide | bombings. | His condition, | he says: | *arrest them, | don&rsquo;t *kill them.",
    "b2": "When I wake up | in the morning, | I don&rsquo;t have | any thought | of *harming | any living | being. | This is not | how I start | my *day.",
    "n5": "His father | *disowned him. | Since *2007, | he has lived | in *America.",
    "b4a": "Israel | is my *home.",
    "b4b": "So is | the *United States.",
    "b5": "It&rsquo;s a *miracle | that Israel | is still | *standing.",
    "n6": "He grew up | wanting to be | a *fighter. | Now he calls | Israel *home.",
}
BJ = "BEING JEWISH WITH JONAH PLATT"
CREDIT = {"X": BJ}
BITECREDIT = {k: BJ for k in ON}
PC = {"v_ramallah.mp4@0": "RAMALLAH &middot; AI VIDEO", "my_1.jpg": "MOSAB HASSAN YOUSEF, BUDAPEST 2019 &middot; ELEKES ANDOR, CC BY-SA 4.0",
      "my_2.jpg": "MOSAB HASSAN YOUSEF, BUDAPEST 2019 &middot; ELEKES ANDOR, CC BY-SA 4.0",
      "my_3.jpg": "MCC SUMMIT, BUDAPEST 2019 &middot; ELEKES ANDOR, CC BY-SA 4.0",
      "my_oxford.jpg": "MOSAB HASSAN YOUSEF (LEFT), OXFORD 2024 &middot; YOSEPH HADDAD, CC BY-SA 4.0",
      "ramallah_1.jpg": "RAMALLAH OLD CITY &middot; FATEEN888, CC BY-SA 4.0",
      "ramallah_2.jpg": "RAMALLAH OLD CITY &middot; FATEEN888, CC BY-SA 4.0",
      "ramallah_3.jpg": "RAMALLAH OLD CITY &middot; FATEEN888, CC BY-SA 4.0"}
# Picture plan. A V shot is split at the same media offset it plays at (lip sync kept), the second half punched in (zN). A new picture
# or a punch-in every 1.5-2.5 s (Tal, 2026-11-23). Picture ranges above run past the sound so a V shot can fill its pause slot.
PLAN = [
    ("b0a", [(-2.2, "V", "b_b0a_0.mp4@0", "tall50", ""), (1, "V", "b_b0a_0.mp4@2.2", "tall50", "z1.15")]),
    ("b0b", [(1, "V", "b_b0b_0.mp4@0", "tall50", "z1.24")]),
    ("n1", [(.34, "P", "my_1.jpg", 64, "whip title:this_is|MOSAB|HASSAN_YOUSEF"), (.32, "P", "ramallah_1.jpg", 50, "title:talking_to_his_father,|A_CO-FOUNDER|OF_HAMAS"), (1, "P", "g_secret.jpg", 50, "whip")]),
    ("b1a", [(-2.0, "V", "b_b1a_0.mp4@0", "tall50", "whip"), (1, "V", "v_ramallah.mp4@0", 50, "whip")]),          # Tal 2026-11-25: "when he says Ramallah ... a drone shot", not a still
    ("b1b", [(-1.6, "P", "ramallah_3.jpg", 50, ""), (1, "V", "b_b1b_0.mp4@1.6", "tall50", "z1.12")]),
    ("n2", [(.25, "P", "my_2.jpg", 51, "whip"), (.13, "P", "g_alley.jpg", 50, "grey title:arrested_at|10"), (.24, "P", "g_rocks.jpg", 50, "whip"),
            (.19, "P", "g_prison.jpg", 50, "whip"), (.19, "P", "g_prison.jpg", 50, "z1.2")]),
    ("n3", [(.33, "P", "g_bars.jpg", 50, "whip"), (.25, "P", "g_bars.jpg", 50, "z1.2"), (.42, "P", "g_pen.jpg", 50, "whip")]),
    ("n4", [(.24, "P", "g_phone.jpg", 50, "whip title:the_most_valuable|SOURCE|INSIDE_HAMAS"), (.26, "P", "g_street.jpg", 50, "whip cuts:cut_phone"),
            (.25, "P", "g_handshake.jpg", 50, "whip"), (.25, "P", "g_cuffs.jpg", 50, "title:arrest_them|DON&rsquo;T|KILL_THEM")]),
    ("b2", [(-1.87, "P", "g_morning.jpg", 50, "whip"), (-2.2, "V", "b_b2_0.mp4@0", "tall50", ""), (-2.2, "V", "b_b2_0.mp4@2.2", "tall50", "z1.15"),
            (1, "P", "my_3.jpg", 50, "whip z1.12")]),
    ("n5", [(.5, "P", "g_photo.jpg", 50, "whip"), (.5, "P", "g_plane.jpg", 50, "whip cuts:cut_passport")]),
    ("b4a", [(1, "P", "g_jerusalem.jpg", 50, "whip")]),
    ("b4b", [(-1.9, "V", "b_b4b_0.mp4@0", "tall50", "whip"), (1, "V", "b_b4b_0.mp4@1.9", "tall50", "z1.15")]),
    ("b5", [(-1.8, "V", "b_b5_0.mp4@0", "tall50", "whip"), (1, "V", "b_b5_0.mp4@1.8", "tall50", "z1.15")]),
    ("n6", [(.45, "P", "g_flags.jpg", 50, "whip z1.15"), (.55, "P", "my_oxford.jpg", 24, "whip shim")]),
    ("end", [(1, "P", "my_oxford.jpg", 24, "")]),          # same photo continuing (adjacent, not a repeat)
]
GEN = {"rocks": "A child's small hand gripping a rough stone on a dusty limestone street, late 1980s, hand only, no faces",
       "prison": "An empty prison corridor with barred cell doors, harsh fluorescent light, 1990s, no people",
       "bars": "Two hands resting on the bars of a cell door, seen from inside, dim light, hands only, no faces",
       "pen": "A single hand holding a pen over a blank sheet of paper on a bare grey metal table, a desk lamp, nothing else on the table, no photographs, no portraits, no people, no faces anywhere",
       "phone": "An old 1990s mobile phone lying on a wooden table beside a folded note, night, a lamp, no people",
       "alley": "A narrow stone alley in an old West Bank town, late 1980s, loose stones on the ground, no people",
       "handshake": "Two men's hands shaking over a bare metal table in a dim room, sleeves only, hands only, no faces",
       "secret": "A man's hand sliding a folded note across a cafe table at night toward another hand, hands only, no faces",
       "street": "A busy Jerusalem street on an ordinary morning, a city bus passing, shoppers seen from behind, early 2000s, no faces",
       "cuffs": "A pair of handcuffs lying open on a plain wooden table, soft side light, no people",
       "morning": "Morning sunlight through a window onto a simple bedroom, an unmade bed and a cup of coffee on the sill, no people",
       "photo": "An old family photograph album lying closed on a table, a man's hand resting on the cover, hand only, no faces",
       "plane": "View from an airplane window at dawn over a coastline, the wing in frame, no people",
       "jerusalem": "The old city walls of Jerusalem in warm evening light, cypress trees, no people",
       "flags": "An Israeli flag and an American flag side by side on a sunny balcony railing, blue sky, no people"}
GENSTYLE = "Cinematic documentary photograph, 35mm film, natural light, realistic, vertical frame. "          # 2026-11-25 Tal: no collage. The g_ pictures are now Nano Banana 2 stills from OpenArt (LESSONS 264); the old collage ones are in photos/_collage/
