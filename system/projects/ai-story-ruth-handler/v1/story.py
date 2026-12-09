# RUTH HANDLER - Barbie's inventor and her second invention (Nearly Me). "The Story You Never Knew" #1. AI story V1, 2026-12-06.
# Fact ledger with every source: script.md (this folder). Footage + research: C:/Users/taldo/claude-work/ruth-handler/ (A: unplugged).
# Built to system/projects/ai-story-kit/BUILD-BRIEF-2026-12-05.md incl. UPDATE 1-3 (FOUNDED look: rolefont, SA yellow cards, GRADE,
# IMPACTS, SNAPCUTS, 45-60 cuts/min, music thin -> drop -> return -> dead stop, the ending reuses the hook's pictures).
# HER REAL VOICE: CBS "Eye to Eye with Connie Chung", 1994 (archive.org youtube-cleZIXu4PXM, 640x360, 4:3 picture at x 64-574,
# an uploader watermark "mytalkshowheroes - youtube - 0450" burned in at y 267-298). Every CBS crop stays ABOVE y 262: the 16:9
# STRIP crops (466x262) for video, 9:16 crops (148x262) only for the old photos inside the CBS piece.
# Barbie ads 1959-1962 (Mattel; archive.org the-barbie-commercial-showcase_202510). Photos: Ruth Handler 1961 (Los Angeles Times,
# CC BY 4.0, Wikimedia Commons), Betty Ford 1974 (White House, public domain). The Mattel fraud case (1970s) is left out on purpose.
# RIGHTS: CBS 1994 and the Mattel ads are NOT cleared (news/commentary use, credited on screen). No Barbie movie footage.
S_ = "C:/Users/taldo/claude-work/ruth-handler/src/"
EYE = S_ + "eye1994.mp4"           # CBS Eye to Eye, 1994 (Connie Chung)
B59 = S_ + "barbie1959.mp4"        # Barbie TV ad, 1959 (474x358 picture at x 84)
F62 = S_ + "fashions1962.mp4"      # Barbie ad, 1962 "New Barbie Fashions" (632x480 picture at x 4): two girls with their Barbies
I62 = S_ + "ifyou1962.mp4"         # Barbie ad, 1962 "If You Were Barbie" (630x480 picture at x 112)
K61 = S_ + "ken1961.mp4"           # Barbie ad, 1961 "Introducing Ken" (640x480 at x 106)


def ST(x):          # CBS video as a 16:9 letterbox strip, above the burned watermark (x 64..108)
    return f"crop=466:262:{x}:0"


def EP(x):          # a 9:16 window out of a CBS photo shot, above the watermark (x 64..426)
    return f"crop=148:262:{x}:0"


def BB(x):          # 9:16 out of the 1959 ad (x 84..358)
    return f"crop=200:356:{x}:2"


def FF(x):          # 9:16 out of a 480p ad
    return f"crop=270:480:{x}:0"


PREP_VF = "scale=-2:1280:flags=lanczos,setsar=1"
LOOK = "deploy"
NO_GLOW = True
CAPLOOK = "rolefont"          # BUILD-BRIEF UPDATE 2: FOUNDED's line
CAPBLUR = False
GOLD = "#FACC27"          # Social Accords yellow cards stay yellow
GRADE = True
IMPACTS = True
SNAPCUTS = True
PACE = (45, 60)
VOICE = "JBFqnCBsd6RMkjVDRZzb"      # George
SPEED = 1.1
L = [("h1", "The Jewish woman who invented Barbie had a second invention."),
     ("h2", "This one helped women with cancer."),
     ("n1", "Meet Ruth Handler."),
     ("n2", "Born in Denver, the youngest of ten children of Polish-Jewish immigrants."),
     ("n3", "With her husband Elliot, she co-founded Mattel. Then she dreamed up a doll with a grown-up body."),
     ("n4", "In 1959, she named it after her daughter, Barbara: Barbie."),
     ("n5", "More than a billion have been sold since."),
     ("n6", "Then, in 1970, breast cancer. She lost a breast."),
     ("n7", "And she couldn't find a decent breast prosthesis."),
     ("n8", "So she made her own, and called it Nearly Me."),
     ("n9", "She went store by store, fitting women herself. Even former First Lady Betty Ford was fitted for one."),
     ("n10", "Barbie, she said, was for a little girl's self-esteem. Nearly Me gave it back, to women who had lost theirs.")]
# Bites: Ruth Handler on CBS Eye to Eye, 1994. Edges from Groq whisper-large-v3 word times (C:/Users/taldo/claude-work/ruth-handler/tx/
# eye.json) + a 40 ms RMS read (tx/rms.py); start ~0.1 s before the first word, end in the silence before the next voice.
ON = {"c0": (EYE, [(580.24, 582.82)], (580.24, 583.10), ST(64)),        # "I revolutionized the breast business." (silence 580.12-580.34; narrator "Woman" 583.00). Picture: Ruth in red at a seminar from 580.50 (machine shot before)
      "b1": (EYE, [(116.02, 121.22)], (116.02, 121.45), ST(84)),        # "I don't know what was driving me, but I needed to prove myself from the day I was born." (narrator ends 115.84, next 121.36). On camera from ~116.4 (dissolve from a doll)
      "b2": (EYE, [(202.04, 212.42)], (202.04, 212.95), ST(84)),        # "The whole idea was that a little girl could dream dreams of growing up, and every grown-up that she saw had breasts." (Chung's question ends 201.7; narrator "One" 212.52). Chung on camera to 202.70, Ruth 202.77-212.95
      "b3": (EYE, [(537.12, 542.18)], (537.12, 542.27), ST(84)),        # "When I lost my breast, it was as if I had lost my femininity." (dip 537.12-537.20 after "and"; next voice 542.40; sound ends 542.18 so the picture stops 3+ frames before CBS's cut at 542.28). Picture: Ruth 537.12-537.48, CHUNG 537.50-540.45 (covered), Ruth 540.47-542.25
      "c1": (EYE, [(561.44, 566.10)], (561.44, 566.60), ST(108))}       # "Losing a breast is not the end of the world, ladies and gentlemen." (narrator "The former" 566.20). Picture: Ruth in red, 561.39-567.10
BITELANG = {}
# AI stills (Agnes, gen.py) ONLY where no real picture can exist: no faces, no text; the engine labels them "ILLUSTRATION · AI IMAGE".
GENSTYLE = "Cinematic documentary photograph, 35mm film, early 1970s, natural light, shallow depth of field, realistic, vertical frame, no people's faces, no text. "
GEN = {"hosp": "An empty 1970 hospital room: a made bed with white sheets, a window with afternoon light through venetian blinds, a vase of flowers on a side table. No people.",
       "store": "A 1970s department store lingerie counter: glass display case, a few plain beige bra boxes on the counter, soft warm store light, the aisle empty. No people, no readable text."}
CLIPS = {
    # CBS Eye to Eye 1994 - old photos inside the piece (9:16 windows above the watermark) and the Nearly Me footage (strips)
    "e_kid": (EYE, 122.40, 126.70, 1.0, ST(86)),          # Ruth as a little girl (Denver), sepia
    "e_car": (EYE, 127.60, 130.30, 1.0, ST(86)),           # young Ruth in a car
    "e_couple": (EYE, 131.10, 134.30, 1.0, ST(86)),        # Ruth and Elliot Handler, young
    "e_couple2": (EYE, 135.10, 138.30, 1.0, ST(86)),       # Ruth and Elliot, standing
    "e_bldg": (EYE, 139.10, 141.80, 1.0, ST(86)),          # the first workshop: "MATTEL CREATIONS"
    "e_work": (EYE, 142.60, 145.60, 1.0, ST(86)),          # Ruth and Elliot at work
    "e_men": (EYE, 160.60, 164.30, 1.0, ST(86)),           # Ruth among Mattel's men, 1960s
    "e_newhome": (EYE, 165.00, 167.90, 1.0, ST(86)),       # "NEW HOME OF MATTEL TOY CO."
    "e_boxes": (EYE, 191.60, 193.20, 1.0, ST(86)),         # vintage Barbies in their boxes (colour)
    "e_barbara": (EYE, 216.60, 218.90, 1.0, ST(86)),      # her daughter Barbara as a girl
    "e_family": (EYE, 246.00, 247.80, 1.0, ST(86)),        # the Handler family
    "e_smile": (EYE, 168.50, 170.80, 1.0, ST(86)),        # Ruth, 1994, smiling (not speaking)
    "e_greet": (EYE, 542.50, 547.30, 1.0, ST(86)),         # Ruth greets women at a Nearly Me event
    "e_hall": (EYE, 548.40, 552.90, 1.0, ST(86)),          # Ruth walks into the seminar room (from behind)
    "e_table": (EYE, 567.20, 570.60, 1.0, ST(64)),         # Ruth at the seminar table, the audience
    "e_machine": (EYE, 577.70, 580.20, 1.0, ST(86)),       # a prosthesis mould on the factory machine
    "e_audience": (EYE, 583.30, 584.60, 1.0, ST(86)),      # women in the audience
    "e_hands": (EYE, 584.80, 585.95, 1.0, ST(86)),         # a Nearly Me prosthesis in her hands
    "e_fit1": (EYE, 586.10, 588.70, 1.0, ST(86)),          # Ruth fitting at a table
    "e_products": (EYE, 589.00, 589.95, 1.0, ST(86)),      # Nearly Me boxes on the table
    "e_fit2": (EYE, 590.10, 592.90, 1.0, ST(86)),          # Ruth with a woman in a hat
    "e_red": (EYE, 593.10, 595.00, 1.0, ST(108)),          # Ruth close, red jacket
    "e_table2": (EYE, 600.20, 604.30, 1.0, ST(86)),        # Ruth and women at the products table
    "e_red2": (EYE, 604.45, 606.70, 1.0, ST(108)),         # Ruth close, red jacket (9:16)
    "e_prod2": (EYE, 611.30, 612.90, 1.0, ST(86)),         # Nearly Me forms in their boxes
    "e_hand2": (EYE, 613.20, 616.60, 1.0, ST(86)),         # Ruth hands a form over
    "e_fit3": (EYE, 621.45, 626.30, 1.0, ST(64)),          # Ruth fits a woman in a hat, form in hand
    # Mattel's Barbie ads (archive.org showcase)
    "b59_tag": (B59, 0.90, 3.60, 1.0, BB(221)),            # 1959: the Barbie tag in a bouquet
    "b59_bouquet": (B59, 4.10, 9.40, 1.0, BB(221)),        # 1959: Barbie with a bouquet
    "b59_runway": (B59, 10.10, 15.20, 1.0, "crop=474:266:84:46"),          # 1959: Barbie and friends on the runway (strip)
    "b59_swim": (B59, 29.60, 31.95, 1.0, BB(270)),         # 1959: the first Barbie, zebra swimsuit, "$3.00"
    "b59_cards": (B59, 32.15, 37.40, 1.0, BB(221)),        # 1959: Barbie among fashion cards
    "b59_bride": (B59, 49.40, 53.80, 1.0, BB(221)),        # 1959: bride Barbie, close
    "f62_girls": (F62, 35.10, 39.90, 1.0, "crop=632:356:4:60"),         # 1962: two girls with their Barbies (strip)
    "f62_girls2": (F62, 53.10, 58.50, 1.0, "crop=632:356:4:40"),        # 1962: the girls laughing, Barbie in hand (strip)
    "f62_line": (F62, 41.00, 46.80, 1.0, "crop=632:356:4:60"),          # 1962: the Barbie fashions line-up (strip)
    "i62_sketch": (I62, 13.45, 16.60, 1.0, FF(175)),       # 1962: a fashion sketch for Barbie
    "i62_girl": (I62, 30.40, 33.20, 1.0, FF(260)),         # 1962: a young woman holds Barbie
    "k61_ken": (K61, 12.25, 13.80, 1.0, FF(275)),          # 1961: Ken (named after her son)
}
SEQ = [("h1", .05), ("h2", .10), ("c0", .15), ("n1", .05), ("n2", .10), ("b1", .15), ("n3", .10), ("b2", .15), ("n4", .05), ("n5", .15),
       ("n6", .10), ("b3", .0), ("n7", .05), ("n8", .10), ("n9", .10), ("c1", .20), ("n10", .05)]
WHO = {}
TEXT = {
    "h1": "The Jewish woman | who invented Barbie | had a second | invention.",
    "h2": "This one | helped women | with cancer.",
    "c0": "I revolutionized | the breast business.",
    "n1": "Meet | Ruth Handler.",
    "n2": "Born in Denver, | the youngest | of ten children | of Polish Jewish | immigrants.",
    "b1": "I don&rsquo;t know | what was driving me, | but I needed | to prove myself | from the day | I was born.",
    "n3": "With her husband | Elliot, | she co-founded | Mattel. | Then she dreamed up | a doll | with a grown-up | body.",
    "b2": "The whole idea | was that | a little girl | could dream dreams | of growing up, | and every grown-up | that she saw | had breasts.",
    "n4": "In 1959, | she named it | after her daughter, | Barbara: | Barbie.",
    "n5": "More than a billion | have been | sold since.",
    "n6": "Then, in 1970, | breast cancer. | She lost | a breast.",
    "b3": "And when I lost | my breast, | it was as if | I had lost | my femininity.",
    "n7": "And she couldn&rsquo;t find | a decent | breast prosthesis.",
    "n8": "So she made | her own, | and called it | Nearly Me.",
    "n9": "She went | store by store, | fitting women | herself. | Even former | First Lady | Betty Ford | was fitted | for one.",
    "c1": "Losing a breast | is not the end | of the world, | ladies and gentlemen.",
    "n10": "Barbie, she said, | was for | a little girl&rsquo;s | self-esteem. | Nearly Me | gave it back, | to women | who had lost theirs.",
}
CBS = "CBS EYE TO EYE, 1994"
CREDIT = {"X": "", "V": ""}
BITECREDIT = {k: CBS for k in ON}
PC = {"paper.jpg": "", "clip_ford.mp4@0": "",
      "ruth1961.jpg": "RUTH HANDLER, 1961 &middot; LOS ANGELES TIMES (CC BY 4.0)", "barbies1961.jpg": "LOS ANGELES TIMES, 1961 (CC BY 4.0)",
      "ford1974.jpg": "BETTY FORD &middot; WHITE HOUSE PHOTO, 1974", "ford1975.jpg": "BETTY FORD &middot; WHITE HOUSE PHOTO, 1975",
      "immig1907.jpg": "JEWISH IMMIGRANTS, ELLIS ISLAND, c.1907 &middot; LOC"}
for c_ in CLIPS:
    PC[f"{c_}.mp4@0"] = CBS if c_.startswith("e_") else {"b59": "MATTEL TV AD, 1959", "f62": "MATTEL TV AD, 1962", "i62": "MATTEL TV AD, 1962", "k61": "MATTEL TV AD, 1961"}[c_[:3]]
Y = "wcard:#FACC27"          # Social Accords YELLOW cards (UPDATE 2)
# Cuts are placed ON word onsets from words.json (SNAPCUTS then moves them 0.04 s earlier; a b_* in-point moves with its cut, so the
# bite shots below are written at the word's onset and land in sync). CBS strips carry "caplow": the line sits on the black bar
# under the strip (y 1480), never on a face. Bite source cuts: b2 Chung -> Ruth at file 0.73; b3 Ruth 0-0.36 / CHUNG 0.38-3.33 /
# Ruth 3.35-5.15; b1 dissolve from a doll to ~0.6; c0 machine shot to 0.26.
PLAN = [
    ("h1", [(-0.66, "P", "ruth1961.jpg", 10, "hit"), (-0.94, "V", "b59_swim.mp4@0", 50, ""), (-0.56, "P", "paper.jpg", 50, Y + ":had_a_second"),
            (1, "V", "e_hands.mp4@0", "strip", "caplow")]),
    ("h2", [(-1.20, "V", "e_fit3.mp4@0", "strip", "caplow"), (1, "V", "e_fit1.mp4@0.4", "strip", "caplow")]),
    ("c0", [(-0.45, "V", "e_products.mp4@0", "strip", "caplow"), (1, "V", "b_c0_0.mp4@0.45", "strip", "")]),
    ("n1", [(-0.22, "P", "ruth1961.jpg", 10, "hit z1.5"), (-0.22, "V", "e_red2.mp4@0.3", "strip", "caplow"), (-0.22, "V", "e_smile.mp4@0.3", "strip", "caplow"),
            (-0.22, "V", "e_men.mp4@2.6", "strip", "caplow"), (1, "P", "ruth1961.jpg", 10, "z1.25")]),          # FOUNDED: 4 portraits of her on the name
    ("n2", [(-0.98, "V", "e_kid.mp4@0", "strip", "caplow"), (-1.18, "P", "paper.jpg", 50, Y + ":the_youngest|of_ten_children"), (-1.10, "P", "immig1907.jpg", 75, "flag:pl@Polish caplow"),
            (1, "P", "immig1907.jpg", 25, "z1.4 caplow")]),
    ("b1", [(-0.86, "V", "e_kid.mp4@1.6", "strip", "caplow"), (-1.64, "V", "b_b1_0.mp4@0.86", "strip", ""), (-1.12, "V", "e_car.mp4@0", "strip", "caplow"),
            (1, "V", "b_b1_0.mp4@3.62", "strip", "")]),
    ("n3", [(-0.78, "V", "e_couple.mp4@0", "strip", "caplow hit"), (-0.62, "V", "e_couple2.mp4@0.5", "strip", "caplow"), (-0.54, "V", "e_bldg.mp4@0", "strip", "caplow"),
            (-1.16, "V", "e_newhome.mp4@0", "strip", "caplow"), (-0.96, "V", "i62_sketch.mp4@0", 50, ""), (-0.58, "V", "b59_bouquet.mp4@1.0", 50, ""),
            (1, "V", "b59_cards.mp4@1.0", 50, "")]),
    ("b2", [(-0.90, "V", "b59_bride.mp4@0.5", 50, "caplow"), (-0.94, "V", "b_b2_0.mp4@0.9", "strip", ""), (-1.38, "V", "f62_girls.mp4@0.3", "strip", "caplow"),
            (-1.64, "V", "i62_girl.mp4@0.2", 50, "caplow"), (-1.28, "V", "f62_girls2.mp4@0.3", "strip", "caplow"), (-1.08, "V", "b_b2_0.mp4@6.14", "strip", ""),
            (-1.74, "V", "f62_line.mp4@0.5", "strip", "caplow"), (1, "V", "b_b2_0.mp4@8.96", "strip", "")]),
    ("n4", [(-1.10, "P", "paper.jpg", 50, Y + ":In_1959,"), (-0.88, "V", "e_family.mp4@0", "strip", "caplow"), (-1.00, "V", "e_barbara.mp4@0", "strip", "caplow hit"),
            (1, "V", "b59_tag.mp4@0.3", 50, "")]),
    ("n5", [(-1.06, "V", "e_boxes.mp4@0", "strip", "count:cap|Over|0..1,000,000,000| caplow"), (1, "P", "barbies1961.jpg", 40, "")]),
    ("n6", [(-1.28, "P", "paper.jpg", 50, Y + ":Then,_in_1970,"), (-0.94, "P", "g_hosp.jpg", 50, ""), (1, "V", "e_hall.mp4@0", "strip", "caplow")]),
    ("b3", [(-0.28, "V", "b_b3_0.mp4@0", "strip", ""), (-1.72, "V", "e_hall.mp4@2.2", "strip", "caplow"), (-1.52, "V", "e_table.mp4@0", "strip", "caplow"),
            (1, "V", "b_b3_0.mp4@3.52", "strip", "")]),
    ("n7", [(-1.20, "P", "g_store.jpg", 50, ""), (1, "P", "paper.jpg", 50, Y)]),
    ("n8", [(-0.94, "V", "e_machine.mp4@0", "strip", "caplow"), (-0.76, "V", "e_hand2.mp4@0", "strip", "caplow"), (1, "V", "e_prod2.mp4@0", "strip", "hit caplow")]),
    ("n9", [(-0.84, "V", "e_greet.mp4@0", "strip", "caplow"), (-0.56, "V", "e_table2.mp4@0.3", "strip", "caplow"), (-1.08, "V", "e_fit2.mp4@0", "strip", "caplow"),
            (-0.76, "V", "e_fit1.mp4@1.2", "strip", "caplow"), (-0.92, "P", "ford1975.jpg", 50, ""), (-0.60, "P", "ford1974.jpg", 50, "hit"),
            (1, "V", "clip_ford.mp4@0", 50, "nocap")]),
    ("c1", [(-3.36, "V", "b_c1_0.mp4@0", "strip", ""), (-0.62, "V", "e_audience.mp4@0", "strip", "caplow"), (1, "V", "b_c1_0.mp4@3.98", "strip", "")]),
    ("n10", [(-1.08, "V", "b59_swim.mp4@0", 50, ""), (-1.32, "V", "f62_girls2.mp4@2.2", "strip", "caplow"), (-0.98, "V", "f62_girls.mp4@2.6", "strip", "caplow"),
             (-1.40, "V", "e_fit3.mp4@0", "strip", "caplow"), (1, "V", "e_hand2.mp4@1.0", "strip", "caplow")]),
    ("end", [(1, "P", "ruth1961.jpg", 10, "")]),          # the ending returns to the hook's first picture
]
# Sound shape (FOUNDED): full under the hook, a boom on the name, thin under the backstory, full again for Barbie's success, a gap and
# a near drop-out under the cancer + her own line + the search, back BIGGER on the turn ("So she made her own"), low under her
# seminar line, dead stop on the last word. Voice >= 10 dB over the bed (musicshape prints the margin).
MUSIC_CUES = [("boom", "n1@Ruth"), ("thin", "n2", "b2.end"), ("level", "b1", -4), ("level", "b2", -4), ("sub", "n5"),
              ("gap", "n6", 0.4), ("drop", "n6", "n7.end"), ("return", "n8", -1.5), ("level", "n9", -2), ("level", "c1", -7), ("level", "n10", -3),
              ("cut", "n10.end")]
MUSIC_AUTO = False          # FOUNDED: hits on intros, dates and the end (IMPACTS), not under every card
END_HOLD = 0.6
GEO = {}
