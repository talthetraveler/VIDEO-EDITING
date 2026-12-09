# FIX 2026-12-06 (review): hook cake shot (an unidentified woman) -> crumble; Berni's recipe page -> name-free crops (pagefood, pagetext);
# hands -> listeners + her smile; the letterboxed book -> the full-bleed cover; caplow on the hook portraits (the 0.77 slot clears her chin).
# GLITCH FIX 2026-12-06: phrases that started on a mid picture and ran onto a talking face ("Hungry" onto Erika, "It kept us alive",
# "Food is something" onto Sally, "In Auschwitz" onto her close-up) -> caplow on those pictures (+ n2's pagetext, so the seamless page
# keeps one slot); the n2 white card now starts ON "the only way" (it printed small and dark, then "they could:" 2x); the n7 yellow card
# ends on "can" ("can bake" started on it and ran 2x over the book cover). n1 gap .10 -> .13, n2 .12 -> .11: six card cuts fell exactly on a frame
# and showed the neighbouring caption on/off the card for 1 frame; 10-30 ms later they fall between frames.
# Erika Hacker: starving in Auschwitz she traded recipes from memory; at 98 her Sachertorte is in a Melbourne cookbook. AI story V1, 2026-12-05.
# Tal: "Erica Hacker food - starving in Auschwitz she dreamed of food, now the world can taste her kosher recipes" + the 7NEWS
# Melbourne reel he sent (FB 1844131600252702, 5 Dec 2026). Facts + sources: script.md. Research: A:/CLAUDE WORK/erica-recipes/.
# Look: Tal's level target (BUILD-BRIEF UPDATE, @founded DgGWaDZRkwD): full-bleed 9:16 every shot, ~1 s shots, word-on-onset caption
# line (rolefont, UPDATE 2), Social Accords yellow cards (#FACC27) on the dates and the turn, one warm grade, impacts on the name / dates / end, shaped music, the ending reuses the
# hook's pictures. Holocaust in two gentle lines: the camp only as a distant gate, tracks and wire, no people, no archive horror.
# Left out on purpose (script.md): the Bondi lines, "kosher" (no source), her birthplace (USHMM record not linked for certain).
# 7NEWS bug sits bottom right (x 1610-1830, y 925-1030 of 1920x1080) and its lower thirds start at y ~885: every 7NEWS crop below
# ends left of x 1600, or above y 885.
W = "A:/CLAUDE WORK/erica-recipes/"
N7 = W + "src/fb_reel.mp4"                                # 7NEWS Melbourne, 1920x1080, 76.1 s (picture 76.08 s, audio 76.14 s)
VR = W + "vid/vienna_tram_1.webm"                         # Robot8A, CC BY-SA 4.0: tram 1 timelapse along the Ring, Vienna
VT = W + "vid/vienna_tram_0.webm"                         # Robot8A, CC BY-SA 4.0: Karlsplatz tram curve, Vienna
def C9(x0):                                               # full-height 9:16 window out of the 1080p 7NEWS frame
    assert x0 + 607 <= 1600, "would include the 7NEWS bug"
    return f"crop=607:1080:{x0}:0"
def CT(x0, h=884):                                        # shorter 9:16 window above the 7NEWS lower third (starts y ~885)
    return f"crop={h * 9 // 16}:{h}:{x0}:0"
PREP_VF = "scale=-2:1080,setsar=1"                        # keep 1080 lines: the 9:16 windows are only ~607 px wide
LOOK = "deploy"
NO_GLOW = True
CAPLOOK = "rolefont"          # UPDATE 2 (Tal, evening 2026-12-05): FOUNDED's caption line - function words + numbers serif italic, content words Inter 800, y 0.50 (0.61 on "caplow" shots = her face), hard on the onset
CAPBLUR = True
PACE = (45, 60)
GRADE = True          # FOUNDED: one warm grade over every source
IMPACTS = True        # FOUNDED: impact + sub on person intros (WHO bites, "hit" shots), the year 1944, the last word
SNAPCUTS = True       # cuts inside a segment move onto the nearest word onset; the bite cuts below sit ON an onset, so lip sync holds
# GOLD removed 2026-12-05: it turned the Social Accords yellow cards (#FACC27) into gold
VOICE = "JBFqnCBsd6RMkjVDRZzb"      # George
SPEED = 1.1
L = [("h1", "Starving in Auschwitz, this woman dreamed of food."),
     ("h2", "Today she's ninety-eight, and the world can taste her recipes."),
     ("n1", "Her name is Erika Hacker. In 1944, at sixteen, she and her family were deported."),
     ("n2", "There, on the dirt floor, the women cooked the only way they could: from memory, trading recipes."),
     ("n3", "She survived. And those recipes, she says, did more than pass the time."),
     ("n4", "Eighty years later, she lives in Melbourne, Australia, with her sister Terry, who is a hundred and one."),
     ("n5", "Their Jewish care home just turned eighty-five. So residents, families and staff wrote a cookbook: forty-five recipes."),
     ("n6", "Erika's is her Auntie Gerda's Sachertorte, the chocolate cake of Vienna, with apricot jam inside."),
     ("n7", "In Auschwitz, she could only dream of food. Now anyone can bake her cake.")]
# Bites, every one ON CAMERA in sync (edges from 40 ms RMS reads of the 7NEWS audio: start 0.12 s before the first word, out
# where her last word decays, BEFORE the reporter's next word - e1 reporter "She" at 39.90, e2 reporter "It's" at 50.52,
# s1 reporter "Among" at 29.58).
ON = {"e1": (N7, [(34.70, 39.74)], (34.96, 39.70), CT(400)),   # Erika: "Hungry as we were, we ate the most beautiful food in our fantasy." (picture from the shot change at 34.92)
      "e2": (N7, [(44.36, 50.30)], (45.40, 50.18), C9(450)),   # Erika: "It kept us alive. I mean, we were absolutely frantic for food." (her close-up starts 45.36, ends 50.20)
      "s1": (N7, [(26.84, 29.46)], (27.46, 29.34), C9(860))}   # Sally Vanston, Emmy Monash: "Food is something that connects all of us." (her shot 27.44-29.36)
BITELANG = {}
CLIPS = {"bal": (N7, 45.40, 50.18, 1.0, C9(450)),         # Erika close, balloons behind (the hook face, the ending face)
         "c1": (N7, 31.05, 33.15, 1.0, C9(710)),          # Erika smiling, no mic
         "mic": (N7, 34.96, 35.95, 1.0, C9(260)),         # Erika with the mic, before the lower third comes in (36.0)
         "cake": (N7, 14.02, 14.80, 1.0, C9(850)),        # a chocolate torte carried in at the launch (the reporter chip slides in from ~14.9)
         "cake2": (N7, 20.70, 21.55, 1.0, C9(880)),       # the same, after the chip has animated out (~20.6)
         "page": (N7, 22.30, 26.90, 1.0, C9(250)),        # a recipe spread on a stand (after the dissolve from the cake shot)
         "cover": (N7, 29.40, 30.05, 1.0, C9(760)),       # the cover, close and tilted (dissolves into Erika from ~30.2)
         "room": (N7, 33.22, 34.88, 1.0, C9(480)),        # the launch talk, the room full
         "hands": (N7, 39.80, 45.30, 1.0, CT(700, 900)),  # an old woman holding a younger woman's hand (NOT identified by 7NEWS - general lines only)
         "slice": (N7, 50.24, 53.40, 1.0, C9(720)),       # cakes cut at the launch
         "aud2": (N7, 53.50, 55.65, 1.0, C9(980)),        # guests listening
         "aud3": (N7, 59.95, 61.30, 1.0, C9(700)),        # guests listening (after the dissolve out of Sally's chip)
         "serve": (N7, 61.40, 63.88, 1.0, C9(350)),       # food served to a resident
         "book": (N7, 63.96, 66.20, 1.0, "crop=1600:900:260:0,scale=1080:-2,pad=1080:1920:0:(oh-ih)/2:color=0x020202"),   # THE COVER, whole, as a letterbox strip on black (proof)
         "crumb": (N7, 66.45, 68.20, 1.0, C9(600)),       # a crumble cake, close
         "kids": (N7, 68.30, 71.30, 1.0, C9(620)),        # schoolkids at the launch with the book
         "curry": (N7, 71.85, 73.05, 1.0, C9(380)),       # the book open on a recipe (the dissolve from the kids ends ~71.8)
         "walker": (N7, 74.60, 76.00, 1.0, C9(300)),      # a resident with flowers leaving the launch
         "pagefood": (N7, 22.30, 23.80, 1.0, C9(250) + ",crop=405:720:180:360"),   # FIX 2026-12-06: the gnocchi photo only - no "LINDY TAMIR" box (cut locally from src/page.mp4, A: offline); a contributor photo enters after 1.0 s, use 0-0.9
         "pagetext": (N7, 24.30, 26.90, 1.0, C9(250) + ",crop=405:720:100:330"),   # FIX 2026-12-06: recipe text only - no "BERNI'S NAPOLI SAUCE / BERNI HAMERSFELD" heading (cut locally from src/page.mp4)
         "ring": (VR, 12.0, 14.4, 1.0, "crop=607:1080:656:0"),   # Vienna, the Ring (timelapse)
         "tram": (VT, 2.8, 5.4, 1.0, "crop=607:1080:300:0")}     # Vienna, a red tram arriving
SEQ = [("h1", .05), ("h2", .15), ("n1", .13), ("n2", .11), ("e1", .20), ("n3", .10), ("e2", .20), ("n4", .12), ("n5", .10),
       ("s1", .20), ("n6", .12), ("n7", .25)]
WHO = {"e1": "ERIKA HACKER, 98", "s1": "SALLY VANSTON &middot; EMMY MONASH"}
TEXT = {
    "h1": "Starving | in *Auschwitz, | this woman | dreamed of *food.",
    "h2": "Today | she&rsquo;s 98, | and the world | can taste | her *recipes.",
    "n1": "Her name is | *Erika Hacker. | In 1944, | at 16, | she and her family | were *deported.",
    "n2": "There, | on the dirt floor, | the women cooked | the only way | they could: | from *memory, | trading recipes.",
    "e1": "Hungry | as we were, | we ate | the most beautiful | *food | in our *fantasy.",
    "n3": "She *survived. | And those recipes, | she says, | did more | than pass the time.",
    "e2": "It kept us *alive. | I mean, | we were absolutely | *frantic | for food.",
    "n4": "Eighty years later, | she lives in | *Melbourne, | Australia, | with her sister | *Terry, | who is | 101.",
    "n5": "Their Jewish | care home | just turned | 85. | So residents, | families | and staff | wrote a *cookbook: | 45 recipes.",
    "s1": "Food is something | that *connects | all of us.",
    "n6": "Erika&rsquo;s is | her Auntie *Gerda&rsquo;s | *Sachertorte, | the chocolate cake | of *Vienna, | with apricot jam | inside.",
    "n7": "In Auschwitz, | she could only | dream of food. | Now anyone | can *bake | her cake.",
}
N7C = "7NEWS MELBOURNE, DEC 2026"
CREDIT = {"X": "", "V": ""}
BITECREDIT = {"e1": N7C, "e2": N7C, "s1": N7C}
# Stills of Erika (frames of the 7NEWS reel, mouth closed or smiling) wherever the NARRATOR talks over her: no lip-flap (REVIEW 2026-12-05).
PC = {"paper.jpg": "",
      "gate_far.jpg": "AUSCHWITZ-BIRKENAU &middot; JAN KRUEMPEL, CC BY 3.0", "gate_far2.jpg": "AUSCHWITZ-BIRKENAU &middot; PUBLIC DOMAIN",
      "gate_tall.jpg": "AUSCHWITZ-BIRKENAU &middot; COR2701, CC BY 3.0", "wire.jpg": "AUSCHWITZ-BIRKENAU &middot; DUDVA, CC BY-SA 3.0",
      "wire_fence.jpg": "AUSCHWITZ &middot; LARS K JENSEN, CC BY 2.0", "fence_tall.jpg": "AUSCHWITZ &middot; ANTONY STANLEY, CC BY-SA 2.0",
      "sacher1.jpg": "SACHERTORTE &middot; WIKIMEDIA COMMONS, CC BY-SA 3.0", "sacher2.jpg": "CAF&Eacute; SPERL, VIENNA &middot; MAX263, CC BY-SA 4.0",
      "sacher3.jpg": "SACHERTORTE &middot; SWT666, CC BY-SA 4.0",
      "vienna1.jpg": "VIENNA &middot; TOBIAS KLEINLERCHER, CC BY-SA 4.0", "vienna4.jpg": "VIENNA &middot; C.STADLER/BWAG, CC BY-SA 4.0",
      "melb2.jpg": "MELBOURNE &middot; DXR, CC BY-SA 4.0", "melb3.jpg": "MELBOURNE &middot; DXR, CC BY-SA 4.0",
      "jam1.jpg": "APRICOT JAM &middot; KOLFORN, CC BY-SA 4.0", "jam2.jpg": "APRICOT JAM, WACHAU &middot; CC BY-SA 2.0 AT"}
for c_ in ["er_smile.jpg", "er_smile2.jpg", "er_smile3.jpg", "er_close.jpg", "er_close2.jpg", "er_close3.jpg", "er_mic.jpg"]:
    PC[c_] = N7C
for c_ in ["bal", "c1", "mic", "cake", "cake2", "page", "cover", "room", "hands", "slice", "aud2", "aud3", "serve", "book",
           "crumb", "kids", "curry", "walker"]:
    PC[f"{c_}.mp4@0"] = N7C
for c_, cr_ in [("ring", "VIENNA &middot; ROBOT8A, CC BY-SA 4.0"), ("tram", "VIENNA &middot; ROBOT8A, CC BY-SA 4.0")]:
    PC[f"{c_}.mp4@0"] = cr_
# Shot shares: negative = fixed seconds, positive = share of what is left. Cuts set on the word times in words.json (V1 pass 2).
PLAN = [
    ("h1", [(-0.55, "P", "er_close.jpg", 50, "caplow"), (-0.67, "P", "gate_far.jpg", 50, ""),          # frame 0 = her face; "Auschwitz" .58 -> the gate, far
            (-0.13, "V", "c1.mp4@0.3", 50, "caplow"), (-0.13, "V", "mic.mp4@0.2", 50, "caplow"), (-0.13, "V", "bal.mp4@2.2", 50, "caplow"),          # "this woman" 1.24: three portraits of her, 4 frames each
            (-0.50, "P", "sacher2.jpg", 50, ""), (1, "V", "crumb.mp4@0.95", 50, "")]),          # FIX 2026-12-06: was cake.mp4 = an unidentified old woman right after "this woman"          # "dreamed" 1.60 / "food" 2.12
    ("h2", [(-1.42, "P", "er_smile.jpg", 50, "caplow count:cap||0..98|_years_old"), (-1.28, "V", "slice.mp4@0", 50, ""),
            (1, "V", "pagefood.mp4@0", 50, "")]),          # FIX 2026-12-06: no other contributor's recipe under "her recipes"          # "98" .70 / "and the world" 1.46 / "can taste" 2.28 / "her recipes" 2.70
    ("n1", [(-0.55, "P", "er_mic.jpg", 50, "caplow"), (-0.22, "P", "er_close2.jpg", 50, "hit caplow"), (-0.22, "P", "er_smile2.jpg", 50, "caplow"), (-0.22, "P", "er_close3.jpg", 50, "caplow"), (-0.22, "P", "er_smile3.jpg", 50, "caplow"), (-0.72, "P", "er_close.jpg", 50, "caplow"), (-1.80, "P", "paper.jpg", 50, "wcard:#FACC27"),
            (-1.00, "P", "gate_far2.jpg", 50, ""), (1, "P", "gate_tall.jpg", 50, "")]),          # "Erika" .56: four portraits of her, 0.22 s each, impact on the first (FOUNDED) / "In 1944, at 16" 2.18-3.9 on the yellow card / "she and her family" 3.96 / "deported" 4.98
    ("n2", [(-1.36, "P", "fence_tall.jpg", 50, ""), (-0.72, "P", "wire_fence.jpg", 50, ""), (-1.58, "P", "paper.jpg", 50, "wcard:white"),
            (-0.92, "P", "er_smile2.jpg", 50, "caplow"), (1, "V", "pagetext.mp4@0.3", 50, "caplow")]),          # "the women" 1.38 / "the only way" 2.30 / "From memory" 3.68 / "trading recipes" 4.60
    ("e1", [(-0.26, "V", "pagetext.mp4@2.13", 50, "caplow"), (-3.08, "V", "b_e1_0.mp4@0", 50, "caplow"),          # the page runs on 0.26 s from where n2 left it (seamless) so her picture lands in sync (picture starts 0.26 s after the sound)
            (-0.82, "V", "crumb.mp4@0.2", 50, ""), (1, "P", "sacher3.jpg", 50, "")]),          # "food" 3.34 / "fantasy" 4.16
    ("n3", [(-0.84, "P", "er_smile3.jpg", 50, "caplow"), (-1.64, "P", "paper.jpg", 50, "wcard:#FACC27"), (1, "P", "er_smile2.jpg", 50, "caplow z1.1")]),          # FIX 2026-12-06: hands.mp4 (an unidentified woman) read as Erika's          # "She survived" / "And those recipes, she says," on yellow / "did more" 2.52 / "than pass the time"
    ("e2", [(-1.60, "P", "wire_fence.jpg", 50, "z1.3 caplow"), (-3.62, "V", "b_e2_0.mp4@0.56", 50, "caplow"), (1, "V", "slice.mp4@1.5", 50, "")]),          # her picture starts 1.04 s into the sound (45.40 vs 44.36): cut ON "I" (1.64-0.04) with @0.56 = in sync and SNAPCUTS-proof; "food." over the cakes
    ("n4", [(-0.94, "P", "paper.jpg", 50, "wcard:#FACC27"), (-0.84, "P", "melb2.jpg", 50, ""), (-0.78, "P", "melb3.jpg", 50, "flag:au@Australia"),
            (-1.04, "P", "paper.jpg", 50, "wcard:white"), (1, "P", "paper.jpg", 50, "wcard:#FACC27:who_is_101")]),          # "Eighty years later" / "Melbourne" 1.52 / "Australia" 2.00 (flag pops on the word) / "with her sister Terry" 2.58 (no picture of her: white card) / "who is 101" 3.88
    ("n5", [(-1.24, "V", "room.mp4@0", 50, ""), (-1.18, "V", "aud2.mp4@0", 50, ""), (-1.52, "V", "serve.mp4@0", 50, ""),
            (-0.50, "V", "cake2.mp4@0.3", 50, ""), (-1.32, "V", "pagetext.mp4@0", 50, ""),
            (-1.15, "V", "curry.mp4@0", 50, "count:cap||0..45|_recipes"), (1, "V", "kids.mp4@0", 50, "")]),          # "turned 85" 1.28 / "So residents" 2.44 / "families" 3.60 / "and staff" 3.96 / "wrote a cookbook" 4.46 / "45 recipes" 5.78
    ("s1", [(-0.90, "V", "pagefood.mp4@0", 50, "caplow"), (-1.60, "V", "b_s1_0.mp4@0.28", 50, "caplow"), (1, "V", "slice.mp4@2.5", 50, "")]),          # her picture starts 0.62 s into the sound: cut ON "something" (.90), Sally @0.28 = in sync and SNAPCUTS-proof
    ("n6", [(-0.60, "P", "er_mic.jpg", 50, "caplow"), (-1.00, "P", "paper.jpg", 50, "wcard:white"), (-0.85, "P", "sacher3.jpg", 50, ""),
            (-0.85, "P", "sacher2.jpg", 50, ""), (-0.85, "V", "tram.mp4@0.6", 50, "flag:at@Vienna"), (-0.85, "P", "jam1.jpg", 50, ""), (1, "P", "sacher1.jpg", 50, "z1.3")]),          # "Erika's" / "Auntie Gerda's" (white card) / "Sachertorte" 1.62 / "the chocolate cake" 2.46 / "Vienna" 3.52 / "apricot jam" 4.18 / "inside" 4.96
    ("n7", [(-0.74, "P", "gate_far.jpg", 50, "caplow"), (-0.92, "P", "er_close.jpg", 50, "caplow"), (-0.74, "P", "sacher2.jpg", 50, ""),
            (-0.38, "P", "paper.jpg", 50, "wcard:#FACC27"), (-0.88, "V", "cover.mp4@0", 50, "caplow"), (1, "P", "sacher3.jpg", 50, "")]),          # the hook's pictures again; "Now" 2.42 on yellow; the book; "her cake" 3.46
    ("end", [(1, "P", "er_smile.jpg", 50, "caplow")]),
]
MUSIC_CUES = [("level", "h2", -4),          # Bach cello builds: bed kept >= 10 dB under the voice in the speech band (musicshape margin)
              ("thin", "n1", "n3.end"),          # backstory and the camp: thinned
              ("drop", "e1", "e1.end"),          # her first line in silence
              ("cut", "e2.end"), ("return", "n4", -3), ("boom", "n4"),          # the turn: "Eighty years later" comes back full
              ("level", "n6", -5), ("level", "n7", -8),
              ("cut", "n7.end")]          # dead stop on the last word
MUSIC_AUTO = True
GEO = {}
