# V2 GLITCH-GATE REBUILD 2026-12-15 (AUDIT-2026-12-15.md 4): the near-black icon_alldark (3.75-6.03) is now icon_trio.mp4, the three
# yellow icon cards' own animations on a navy full frame (made locally from src/icon_wifi/bt/gps, staggered 0/0.25/0.5 s, icons in the
# top third so the caption line stays clear); doc_drawN/doc_88/doc_case/clip_smith "cuts" are our own designed punches/pop-in (cutok,
# looked at frame by frame); n11 pt_boat@2.5 ran into a washed-out dissolve -> @0.9 (the boat at speed).
# HEDY LAMARR - "The Story You Never Knew" (Tal's series: open on something billions recognise, reveal the Jewish human story
# behind it). AI explainer V1, 2026-12-06. Built to ai-story-kit/BUILD-BRIEF-2026-12-05.md incl. UPDATE 1-3 (FOUNDED DgGWaDZRkwD
# level: full-bleed 9:16, ~1 s shots, rolefont captions, SA yellow cards, GRADE, IMPACTS, shaped music, ending reuses the hook).
# Fact ledger + every source: script.md. Footage/research: C:/Users/taldo/claude-work/hedy-lamarr/ (A: unplugged).
# PICTURES (all real, no AI images):
#  - MGM theatrical trailers on archive.org, each marked Public Domain there (Lady of the Tropics 1939, Boom Town 1940 reissue,
#    Crossroads 1942, The Heavenly Body 1944). Only clean in-shot ranges between the trailers' title cards and dissolves.
#  - U.S. Patent 2,292,387 (Google Patents PDF, US government work) + the National Archives patent case file (Wikimedia Commons, PD),
#    animated by our own docpunch.py (page untouched; only our underline drawn over it). Smithsonian Magazine quote = fx/clipping.py,
#    the words verbatim from Alice George's 4 Apr 2019 article.
#  - U.S. Navy films NPC-1719 (torpedo range, Montauk 1944) + NPC-12120 (motor torpedo boats 1944), Universal Newsreel 1941 (naval
#    radio school), all archive.org Public Domain mark. Prelinger aerials of Hollywood (late 1940s). Duo-Art player piano (Commons, PD).
#  - Photos (Wikimedia Commons): 1939 LA Times portrait (CC BY 4.0, UCLA), 1940 MGM stills (PD), Screenland Oct 1942 (PD),
#    Hedy Kiesler 1933 (PD), Vienna 1913 (PD), George Antheil 1927 + 1920s (PD), Algiers 1938 still (PD).
#  - Our own: SA-yellow icon cards (Wi-Fi / Bluetooth / GPS) drawn by tools/icons.py.
D = "C:/Users/taldo/claude-work/hedy-lamarr/dl/"
TR, BT, CR, HV = D + "tropics.mp4", D + "boomtown.mp4", D + "crossroads.mp4", D + "heavenly.mp4"          # 720x536 trailers
N19, N12, RAD, HW, DUO = D + "npc1719.mov", D + "npc12120.mov", D + "radio1941.mpeg", D + "hwaerial.mp4", D + "duoart.ogv"
def T9(x): return f"crop=302:536:{x}:0"          # 9:16 out of the 720x536 trailers
def N9(x): return f"crop=405:720:{x}:0"          # 9:16 out of 1280x720; NPC-1719's burned RTC timecode is at x 107-613, y 580-625: x >= 620 only
def R9(x): return f"crop=270:480:{x}:0"          # 9:16 out of 640x480
PREP_VF = "scale=-2:1920:flags=lanczos,setsar=1"          # the docs/icons are made at 1080x1920; keep the archive crops at full frame size
LOOK = "deploy"
NO_GLOW = True
GOLD = "#FACC27"          # Social Accords yellow cards (the engine maps #FACC27 to GOLD)
CAPLOOK = "rolefont"          # UPDATE 2 (Tal): FOUNDED's caption line
CAPBLUR = False
GRADE = True
IMPACTS = True
SNAPCUTS = True
PACE = (45, 60)
END_HOLD = 0.6
ROLEFONT_LOW = 1530          # 0.80: the low line clears the chins of these tight 1930s-40s close-ups (1480 sat on two of them); still above IG's caption UI
VOICE = "JBFqnCBsd6RMkjVDRZzb"      # George
SPEED = 1.1
# vo/*.wav: ElevenLabs takes, then _tighten.py (pauses inside a segment cut to <= 0.24 s, edge silence trimmed; originals vo/_orig/).
# words.json: Groq, then _fixwords.py (n10 "bonds, $25" split on the measured energy gap).
L = [("h1", "Everyone thought she was just a beautiful actress."),
     ("h2", "But her invention helped change how the world communicates."),
     ("n1", "Meet Hedy Lamarr. Hollywood called her the most beautiful woman in the world."),
     ("n2", "She was born Hedwig Kiesler, in 1914, to a Jewish family in Vienna."),
     ("n3", "At eighteen, she married an arms maker. Secret weapons, she said, were discussed at their table."),
     ("n4", "He was jealous and controlling. In 1937, she got away, and went to Hollywood."),
     ("n5", "By day, a movie star. At night, she invented."),
     ("n6", "In the war, she and the composer George Antheil took on one problem: a radio-guided torpedo could be jammed."),
     ("n7", "Their answer: a signal that hops between eighty-eight frequencies, run by a player-piano roll."),
     ("n8", "In 1942, they got the patent."),
     ("n9", "The Navy turned it down. Too cumbersome, engineers said."),
     ("n10", "She sold war bonds: twenty-five million dollars' worth, in ten days."),
     ("n11", "In the 1950s, the Navy came back to her idea. She was never paid for it."),
     ("n12", "Today, the Smithsonian says, her idea helped lay the groundwork for Wi-Fi, Bluetooth and GPS."),
     ("n13", "The thanks came late: a pioneer award in 1997. The Inventors Hall of Fame, in 2014."),
     ("n14", "She once said: any girl can be glamorous. All you have to do is stand still and look stupid."),
     ("n15", "Hedy Lamarr never stood still.")]
ON = {}
BITELANG = {}
CLIPS = {
    # Hedy in the trailers (clean ranges, looked at frame by frame at 4 fps)
    "tr_hood": (TR, 9.00, 13.60, 1.0, T9(224)),          # Lady of the Tropics: white hood close-up (title cards end 8.6, dissolve out 13.8) - NOT USED: the white scarf sits under every caption slot
    "tr_white": (TR, 67.70, 77.80, 1.0, T9(70)),          # beside a man in a white suit (dissolve in until ~68.3: in-points >= 1.0)
    "tr_dark": (TR, 17.00, 19.30, 1.0, T9(194)),          # dark-hair close-up
    "tr_cloak": (TR, 26.10, 28.30, 1.0, T9(269)),          # dark cloak
    "tr_glance": (TR, 38.25, 40.30, 1.0, T9(239)),          # close-up, eyes down (cut to Robert Taylor at 40.7)
    "tr_head": (TR, 105.95, 113.30, 1.0, T9(209)),          # jewelled headdress close-up (title card from 113.5)
    "tr_hood2": (TR, 134.40, 136.10, 1.0, T9(246)),          # hood close-up (title from 136.4)
    "bt_close": (BT, 128.75, 129.95, 1.0, T9(231)),          # Boom Town reissue: close-up, looks up (LAMARR title from 130.0)
    "cr_close": (CR, 130.15, 130.95, 1.0, T9(209)),          # Crossroads: close-up after her name card faded (cut 131.0)
    "cr_stairs": (CR, 36.10, 37.35, 1.0, T9(149)),          # on the stairs (her name card from 37.5)
    "cr_night": (CR, 0.60, 4.40, 1.0, T9(179)),          # night street, wet cobbles, a lone figure
    "cr_shadow": (CR, 102.10, 105.50, 1.0, T9(200)),          # shadowy men in hats, dark room
    "cr_silh": (CR, 108.50, 111.60, 1.0, T9(260)),          # a man's silhouette at a window
    "hv_two": (HV, 47.20, 55.00, 1.0, T9(89)),          # The Heavenly Body: Hedy beside William Powell - NOT USED: her white ruff sits under both caption slots
    "hv_seat": (HV, 86.40, 91.00, 1.0, T9(0)),          # The Heavenly Body: Hedy seated, looking up
    # war, radio, torpedoes (U.S. Navy / newsreel, public domain)
    "pt_boat": (N12, 192.00, 196.50, 1.0, N9(300)),          # motor torpedo boat at speed, 1944
    "pt_dock": (N12, 5.00, 8.50, 1.0, N9(400)),          # torpedo boats at the dock
    "pt_fleet": (N12, 179.50, 184.50, 1.0, N9(450)),          # boats turning in formation (134-139 had white flash frames)
    "binoc": (N19, 0.50, 6.00, 1.0, N9(700)),          # a Navy observer with big binoculars (silhouette)
    "launch": (N19, 19.00, 28.00, 1.0, N9(620)),          # torpedo launched from the barge, wake
    "torp_shop": (N19, 256.00, 268.00, 1.0, N9(800)),          # the torpedo shop, rows of torpedoes
    "torp_crane": (N19, 303.00, 316.00, 1.0, N9(640)),          # a torpedo on a truck crane
    "morse": (RAD, 57.15, 57.85, 1.0, R9(200)),          # a hand on a Morse key (naval radio school, 1941)
    "radio_op": (RAD, 58.20, 59.90, 1.0, R9(250)),          # radio operators at their sets
    "headphone": (RAD, 62.10, 64.00, 1.0, R9(150)),          # headphones / receiver
    "hollywood": (HW, 15.00, 22.00, 1.0, "minterpolate=fps=30:mi_mode=mci," + N9(450)),          # Hollywood from the air (late 1940s); 23.98 fps source motion-interpolated to 30 (a padded frame every 4th = judder, LESSONS 2026-12-06)
    "duo_keys": (DUO, 30.00, 36.00, 1.0, "minterpolate=fps=30:mi_mode=mci," + R9(250)),          # a Duo-Art player piano playing itself (25 fps source motion-interpolated to 30)
    "duo_roll": (DUO, 125.00, 133.00, 1.0, "minterpolate=fps=30:mi_mode=mci," + R9(30)),          # its paper roll turning
}
# Made locally (1080x1920, already in src/, not cut by prep.py): doc_drawN (patent drawing, dark, punch onto her signature + yellow
# underline at 0.55/0.70 s), doc_night (patent Fig. 2 as a night blueprint), doc_88 (patent text, punch at 0.5 onto "use of 88
# different carrier frequencies", red underline 0.62), doc_case (National Archives case file, punch at 0.4 onto HEDY KIESLER MARKEY,
# underline 0.52), clip_smith (Smithsonian quote, highlights 0.55 / 1.25), icon_wifi / icon_bt / icon_gps (yellow), icon_alldark.
SEQ = [("h1", .05), ("h2", .15), ("n1", .10), ("n2", .10), ("n3", .10), ("n4", .15), ("n5", .10), ("n6", .10), ("n7", .10), ("n8", .10),
       ("n9", .15), ("n10", .15), ("n11", .10), ("n12", .15), ("n13", .15), ("n14", .15), ("n15", .05)]
WHO = {}
TEXT = {
    "h1": "Everyone thought | she was just | a beautiful actress.",
    "h2": "But her invention | helped change | how the world | communicates.",
    "n1": "Meet Hedy Lamarr. | Hollywood called her | the most beautiful | woman in the world.",
    "n2": "She was born | Hedwig Kiesler, | in 1914, | to a Jewish family | in Vienna.",
    "n3": "At 18, | she married | an arms maker. | Secret weapons, | she said, | were discussed | at their table.",
    "n4": "He was jealous | and controlling. | In 1937, | she got away, | and went to Hollywood.",
    "n5": "By day, | a movie star. | At night, | she invented.",
    "n6": "In the war, | she and the composer | George Antheil | took on | one problem: | a radio-guided | torpedo | could be jammed.",
    "n7": "Their answer: | a signal that hops | between 88 frequencies, | run by | a player piano roll.",
    "n8": "In 1942, | they got the patent.",
    "n9": "The Navy | turned it down. | Too cumbersome, | engineers said.",
    "n10": "She sold war bonds: | $25 million worth, | in 10 days.",
    "n11": "In the 1950s, | the Navy came back | to her idea. | She was never paid | for it.",
    "n12": "Today, | the Smithsonian says, | her idea helped | lay the groundwork | for Wi-Fi, | Bluetooth | and GPS.",
    "n13": "The thanks | came late: | a pioneer award | in 1997. | The Inventors | Hall of Fame, | in 2014.",
    "n14": "She once said: | any girl | can be glamorous. | All you have to do | is stand still | and look stupid.",
    "n15": "Hedy Lamarr | never stood still.",
}
CREDIT = {"X": "", "V": ""}
LT, BTn, CRn, HVn = "LADY OF THE TROPICS, 1939", "BOOM TOWN, 1940", "CROSSROADS, 1942", "THE HEAVENLY BODY, 1944"
NAVY, RADN = "U.S. NAVY FILM, 1944", "UNIVERSAL NEWSREEL, 1941"
PC = {"paper.jpg": "", "p_1939.jpg": "LOS ANGELES TIMES, 1939 &middot; UCLA, CC BY 4.0", "p_1940a.jpg": "MGM, 1940", "p_1940b.jpg": "MGM, 1940",
      "p_screen.jpg": "SCREENLAND, OCTOBER 1942", "p_k33.jpg": "HEDY KIESLER, 1933", "p_vienna.jpg": "VIENNA, 1913", "p_kai.jpg": "VIENNA, 1913",
      "p_antheil.jpg": "GEORGE ANTHEIL, 1927", "p_antpiano.jpg": "GEORGE ANTHEIL, 1920s", "p_algiers.jpg": "ALGIERS, 1938"}
for c_, cr_ in [("tr_hood", LT), ("tr_dark", LT), ("tr_cloak", LT), ("tr_glance", LT), ("tr_head", LT), ("tr_hood2", LT), ("bt_close", BTn),
                ("cr_close", CRn), ("cr_stairs", CRn), ("cr_night", CRn), ("cr_shadow", CRn), ("cr_silh", CRn), ("hv_two", HVn), ("hv_seat", HVn), ("tr_white", LT),
                ("pt_boat", NAVY), ("pt_dock", NAVY), ("pt_fleet", NAVY), ("binoc", NAVY), ("launch", NAVY), ("torp_shop", NAVY), ("torp_crane", NAVY),
                ("morse", RADN), ("radio_op", RADN), ("headphone", RADN), ("hollywood", "HOLLYWOOD &middot; PRELINGER ARCHIVES"),
                ("duo_keys", "DUO-ART PLAYER PIANO, 1920"), ("duo_roll", "DUO-ART PLAYER PIANO, 1920"),
                ("doc_drawN", "U.S. PATENT 2,292,387, 1942"), ("doc_night", "U.S. PATENT 2,292,387, 1942"), ("doc_88", "U.S. PATENT 2,292,387, 1942"),
                ("doc_case", "PATENT FILE &middot; NATIONAL ARCHIVES"), ("clip_smith", ""), ("icon_wifi", ""), ("icon_bt", ""), ("icon_gps", ""), ("icon_alldark", ""), ("icon_trio", "")]:
    PC[f"{c_}.mp4@0"] = cr_
Y = "wcard:#FACC27"          # UPDATE 2: Social Accords yellow card; no text = the running caption is the card's text (printed dark, 2x)
PLAN = [          # negative share = seconds (cut on the word, from words.json); SNAPCUTS moves the rest onto onsets
    # Caption slot chosen per shot by measuring the picture under it (check/sheet): bright B&W naval footage gets "grey" (darker) so the
    # white line reads; close-ups take "caplow" (ROLEFONT_LOW 1530, under the chin); the white-scarf / white-ruff shots were dropped.
    ("h1", [(-0.62, "V", "tr_head.mp4@0.3", 50, "caplow"), (-0.36, "P", "p_1940b.jpg", 50, "caplow"), (-0.32, "V", "tr_dark.mp4@1.9", 50, "caplow"),          # 12-16 face gate: bt_close (her face to y 1739 - no slot for "she was just / a beautiful actress.") -> tr_dark@1.9, a close-up with room under the chin
            (-0.30, "V", "tr_cloak.mp4@1.0", 50, "caplow"), (1, "V", "tr_white.mp4@4.0", 50, "caplow")]),
    ("h2", [(-1.32, "V", "doc_drawN.mp4@0", 50, "caplow cutok"), (1, "V", "icon_trio.mp4@0", 50, "")]),          # her signature on the patent, then what it became
    ("n1", [(-0.22, "P", "p_1939.jpg", 50, "hit caplow"), (-0.22, "V", "tr_dark.mp4@1.4", 50, "caplow"), (-0.22, "V", "tr_hood2.mp4@0", 50, "caplow"),
            (-0.22, "V", "tr_cloak.mp4@1.6", 50, "caplow"),          # 4 portraits on the name (FOUNDED); 12-16 face gate: tr_glance@0 (face to y 1685, no slot for "Meet Hedy Lamarr.") -> tr_cloak@1.6, the hooded portrait (chin ~1090)
            (-0.85, "V", "hollywood.mp4@0", 50, "grey caplow"), (-0.78, "V", "tr_white.mp4@2.5", 50, "caplow"), (1, "V", "tr_head.mp4@2.0", 50, "caplow")]),          # 12-16 face gate: bt_close@0.35 (face to y 1621) -> tr_white@2.5 for "Hollywood called her / the most beautiful"
    ("n2", [(-1.40, "P", "p_k33.jpg", 15, "hit"), (-1.00, "P", "paper.jpg", 50, Y), (-1.30, "P", "p_vienna.jpg", 20, ""),
            (1, "P", "p_vienna.jpg", 80, "z1.3 flag:at@Vienna")]),          # one 1913 photo, two crops (FOUNDED): Praterstern, then the giant wheel
    ("n3", [(-0.70, "V", "tr_cloak.mp4@0", 50, "caplow"), (-1.45, "P", "paper.jpg", 50, Y), (-1.30, "V", "torp_shop.mp4@5.5", 50, ""),
            (1, "V", "cr_shadow.mp4@0", 50, "")]),
    ("n4", [(-0.80, "V", "cr_silh.mp4@0", 50, ""), (-0.85, "V", "tr_dark.mp4@0", 50, "caplow"), (-0.95, "P", "paper.jpg", 50, Y),
            (-1.20, "V", "cr_night.mp4@0.55", 50, ""), (1, "V", "hollywood.mp4@4.0", 50, "grey caplow")]),          # cr_night: the trailer irises in until 1.0 s of the source (= 0.4 of the clip)
    ("n5", [(-0.70, "V", "cr_stairs.mp4@0", 50, "caplow"), (-0.92, "V", "tr_head.mp4@6.0", 50, "caplow"), (1, "V", "doc_night.mp4@0", 50, "")]),
    ("n6", [(-0.70, "V", "pt_boat.mp4@0", 50, "grey"), (-0.40, "P", "p_1940b.jpg", 50, "caplow"), (-0.60, "P", "p_antpiano.jpg", 40, ""),
            (-0.85, "P", "p_antheil.jpg", 50, "hit"), (-1.30, "P", "paper.jpg", 50, Y), (-0.40, "V", "morse.mp4@0", 50, "grey"),
            (-0.45, "V", "radio_op.mp4@0", 50, ""), (-0.42, "V", "launch.mp4@0.5", 50, "grey"), (1, "P", "paper.jpg", 50, Y)]),
    ("n7", [(-0.72, "P", "paper.jpg", 50, Y), (-0.73, "V", "headphone.mp4@0", 50, ""), (-1.90, "V", "doc_88.mp4@0", 50, "nocap cutok"),
            (-0.85, "V", "duo_roll.mp4@0", 50, "caplow"), (1, "V", "duo_keys.mp4@0", 50, "")]),
    ("n8", [(-0.95, "P", "paper.jpg", 50, Y), (1, "V", "doc_case.mp4@0", 50, "nocap cutok")]),
    ("n9", [(-0.75, "V", "binoc.mp4@0.5", 50, "caplow"), (-0.70, "V", "pt_dock.mp4@0", 50, "grey"), (-1.00, "V", "torp_crane.mp4@0", 50, "grey"),
            (1, "V", "torp_shop.mp4@4.0", 50, "")]),
    ("n10", [(-1.40, "P", "p_screen.jpg", 50, ""), (-1.40, "V", "tr_white.mp4@6.0", 50, "caplow count:cap||$0..$25|_million"),
             (1, "P", "paper.jpg", 50, Y)]),
    ("n11", [(-1.10, "P", "paper.jpg", 50, Y), (-0.92, "V", "pt_boat.mp4@0.9", 50, "grey"), (-0.90, "V", "doc_night.mp4@0.4", 50, ""),
             (1, "V", "tr_dark.mp4@0.6", 50, "caplow")]),          # 12-16 face gate: tr_glance@0.3 (face to y 1682, no slot for "to her idea. / She was never paid / for it.") -> tr_dark@0.6, serious, looking up (chin ~1340)
    ("n12", [(-1.40, "V", "hv_seat.mp4@0", 50, "caplow"), (-1.90, "V", "clip_smith.mp4@0", 50, "nocap cutok"), (-0.64, "V", "icon_wifi.mp4@0", 50, "nocap"),
             (-0.60, "V", "icon_bt.mp4@0", 50, "nocap"), (1, "V", "icon_gps.mp4@0", 50, "nocap")]),
    ("n13", [(-1.10, "P", "p_1939.jpg", 50, "caplow"), (-1.00, "V", "tr_white.mp4@1.0", 50, "caplow"), (-1.45, "P", "paper.jpg", 50, Y),
             (-0.71, "V", "cr_stairs.mp4@0.3", 50, "caplow"), (1, "P", "paper.jpg", 50, Y)]),
    ("n14", [(-0.75, "P", "p_1940b.jpg", 50, "caplow"), (-1.50, "V", "tr_head.mp4@4.0", 50, "caplow"), (-1.40, "V", "hv_seat.mp4@2.0", 50, "caplow"),
             (1, "V", "tr_hood2.mp4@0", 50, "caplow")]),
    ("n15", [(-0.80, "V", "doc_drawN.mp4@1.0", 50, "caplow"), (1, "V", "tr_head.mp4@0.3", 50, "caplow")]),          # the hook's signature, then the hook's first face
    ("end", [(1, "V", "tr_head.mp4@1.35", 50, "")]),          # the same take carries on from n15's tr_head shot (72.67-73.72 = 1.05 s from @0.3)
]
# Sound (FOUNDED): full under the hook, boom on the name, thin under the backstory, a riser into the mechanism, sub on "88",
# near-silence under the obstacle (the Navy says no, war bonds), back on the turn (the Navy came back), dead stop on the last word.
# IMPACTS adds the hits on the years (1914, 1937, 1942, 1997, 2014), the "hit" intros and the last word.
MUSIC_CUES = [("boom", "n1@Hedy"), ("thin", "n2", "n5.end"), ("riser", "n7", 1.2), ("sub", "n7@88"), ("drop", "n9", "n10.end"),
              ("return", "n11", 0), ("level", "n14", -4), ("cut", "n15.end")]
MUSIC_AUTO = False          # FOUNDED: hits on intros, dates and the end only (IMPACTS + the cues above), not a sub under every card
GEO = {}
