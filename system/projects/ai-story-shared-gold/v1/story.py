# SHARED GOLD - Barshim (Qatar) and Tamberi (Italy), Tokyo 2020 high jump (1 Aug 2021). AI story, V1, 2026-12-05.
# Brief (main session for Tal): the famous moment is the hook (the official, "can we have two golds", the jump into each other's arms,
# Tamberi's cast); both came back from the same ankle injury; friends since 2010; their own words on camera for the turn and ending.
# Unity across countries, warm, no politics. Religion only because Barshim says it himself (Bloomberg). Facts + sources: script.md.
# Footage and transcripts: A:/CLAUDE WORK/shared-gold/clips (yt-dlp, original audio; ids below). Built to BUILD-BRIEF-2026-12-05.md
# + its UPDATE (Tal's level target @founded DgGWaDZRkwD: full-bleed 9:16, ~1 s shots, red cards for dates, impacts, shaped music,
# the ending reuses the hook's pictures) and UPDATE 2 (rolefont captions, Social Accords yellow cards, GRADE, IMPACTS).
# RIGHTS: Olympic broadcast (IOC/OBS) is used only in the cold open (4.4 s of real audio, the official + "Can we have two golds?")
# and a few 0.4-1.2 s cutaways; Monaco 2016 + Szekesfehervar 2018 are meeting broadcasts (short cutaways). Everything else is
# news-agency material (Reuters, Bloomberg, BBC/Getty photos) and the athletes' own talk (Aspire Global Summit 2023). NOT cleared.
C = "A:/CLAUDE WORK/shared-gold/clips/"
O = C + "8pzFZqUVjb4.mp4"      # Olympics (IOC) "The moment two champions shared Olympic Gold!" - the official, the jump-off offer; burned subs at y>0.80 (cropped off)
R = C + "TdOmsanzHRM.mp4"      # Reuters "How two friends decided to share Olympic gold" - photos + Barshim remote interview (orange frame)
B = C + "jK9v1-ot6DM.mp4"      # Bloomberg Quicktake "Mutaz Barshim's journey to gold" 1080x1080, burned captions at y>0.80 (cropped off)
K = C + "KMjYy5ppk48.mp4"      # BBC World Service: Getty photos of the final
A = C + "40rUYXpASiQ.mp4"      # Aspire Global Summit 2023 (Rome), Barshim + Tamberi on stage with Guillem Balague
M = C + "mdwbDShe_KM.mp4"      # Monaco Diamond League, 15 Jul 2016: Tamberi hurt on a 2.41 attempt (720p)
H = C + "h46Pu7nA9-E.mp4"      # Gyulai Memorial, Szekesfehervar, Jul 2018: Barshim's 2.46 attempts (watermark top, cropped off)
Y = C + "Aco2H7U9kr0.mp4"      # Barshim's own channel: World Juniors Moncton 2010, 2.30 (360p)
G = C + "51Tutu0YFrg.mp4"      # GS+2 (Italian): photos of Tamberi's cast "ROAD TO TOKYO 2020" (480p)
def OC(x): return f"crop=486:864:{x}:0"          # Olympic / Bloomberg: 9:16 above the burned subtitles
def RC(x): return f"crop=607:1080:{x}:0"         # Reuters photos, full height
def AC(x): return f"crop=486:864:{x}:40"         # Aspire stage, inside the maroon border, above the title bug
def MC(x): return f"crop=405:720:{x}:0"          # Monaco 720p
def HC(x): return f"crop=528:940:{x}:135"        # Szekesfehervar, under the watermark bar
def KC(x): return f"crop=540:960:{x}:60"         # BBC/Getty
PREP_VF = "scale=-2:1280:flags=lanczos,setsar=1"
LOOK = "deploy"
NO_GLOW = True
CAPLOOK = "rolefont"          # Tal's level target DgGWaDZRkwD: one small line at y 0.50, function words + numbers in serif italic, hard on the onset
GOLD = "#FACC27"          # 2026-12-05: keep the Social Accords yellow cards yellow (the engine rewrites #FACC27 to GOLD)
SNAPCUTS = True
PACE = (45, 60)
GRADE = True          # UPDATE 2: FOUNDED's one warm grade over every picture
IMPACTS = True        # UPDATE 2: impact + sub on person intros (shot flag "hit"), spoken years, the last word
VOICE = "JBFqnCBsd6RMkjVDRZzb"      # George
SPEED = 1.1
# FIX 2026-12-06 (review): "two golds" was said three times (c0, h1, n13); h1 now only names him and h2 carries "Two golds".
L = [("h1", "That's Mutaz Barshim."),
     ("h2", "Two golds: one for him, from Qatar,"),
     ("h3", "and one for his rival, from Italy,"),
     ("h4", "who brought his old leg cast to the final."),
     ("h5", "So why refuse to win alone?"),
     ("n1", "They met as teenagers, in 2010."),
     ("n2", "Six years later, Tamberi set an Italian record, three weeks before Rio."),
     ("n3", "Then he tried 2.41."),
     ("n4", "A torn ankle ligament. No Rio."),
     ("n5", "On his cast, he wrote: Road to Tokyo 2020."),
     ("n6", "Two years later, Barshim went for a world record: 2.46."),
     ("n7", "Same injury."),
     ("n8", "Tamberi says he was there, and stayed with him all night."),
     ("n9", "Then Tokyo was postponed. 2020 became 2021."),
     ("n10", "In the final, both cleared every height first time, up to 2.37."),
     ("n11", "Then three misses each at 2.39. A jump-off would decide it."),
     ("n13", "So he asked for two.")]
# Bites: (source, [sound ranges], (picture range), crop). Edges from Groq word times + a 30 ms energy read (no listening).
# FIX 2026-12-06: the cold open starts on "Can we have two golds?" (the official's jump-off line and the back of his head are gone);
# vo/c0.wav was trimmed LOCALLY (A: offline) to the last two ranges of the old file (kept in vo/_orig/c0.wav).
ON = {"c0": (O, [(5.85, 6.80), (8.75, 9.72)], (5.85, 7.40), OC(990)),     # official: "We can continue with the jump-off." / Barshim: "Can we have two golds?" / official: "It's possible." (quiet, crowd under it)
      "t1": (A, [(141.48, 145.18)], (141.48, 145.40), AC(960)),          # the stage camera zooms in slowly from 144.2: one crop that holds him all the way                           # Tamberi: "Man, you won the world championship. I didn't even get in the final." (next word 145.38)
      "b1": (A, [(966.27, 968.25)], (966.27, 968.90), AC(590)),          # Barshim: "A few moments later, you're in a wheelchair." (next word 969.21, after a 1.2 s pause)
      "t2": (A, [(1677.85, 1684.30)], (1677.85, 1684.80), "crop=405:720:718:40"),                        # Tamberi: "one can live the best moment of his life, the other will cry. What would you do?" (silence 1684.07-1684.40)
      "b2": (R, [(68.12, 70.82)], (68.12, 71.80), "crop=560:996:680:44"),                 # Barshim (Reuters): "So I would hate for him to end up in the silver position" (on camera 68.4-71.9; "because" at 70.85)
      "b3": (B, [(99.80, 105.56)], (99.80, 105.56), OC(297))}                              # Barshim (Bloomberg): "We don't have the same religion, and all that, you know, differences. But when it comes to sport, we're really the same." (on camera from 101.0)
BITELANG = {}
CLIPS = {"m_off": (O, 2.42, 5.40, 1.0, OC(380)),       # the official offers the jump-off (Tamberi listening)
         "m_ask": (O, 5.85, 7.40, 1.0, OC(990)),       # Barshim: "Can we have two golds?"
         "m_yes": (O, 8.75, 10.60, 1.0, OC(520)),      # the official: "It's possible", Tamberi beside him
         "m_hug": (O, 12.80, 15.90, 1.0, OC(420)),     # Tamberi runs and jumps into Barshim's arms
         "o_bface": (O, 30.0, 32.4, 1.0, OC(0)),       # Barshim, close, after
         "o_dec": (O, 74.5, 77.2, 1.0, OC(717)),       # the decision with the official
         "o_laugh": (O, 82.0, 84.0, 1.0, OC(1010)),    # Tamberi laughing
         "r_hug": (R, 4.0, 9.0, 1.0, RC(170)),         # Reuters photo: the jump into each other's arms
         "r_flag": (R, 42.0, 47.0, 1.0, RC(470)),      # Barshim + Tamberi, Italian flag
         "r_shake": (R, 48.0, 52.5, 1.0, RC(656)),     # podium handshake, masks
         "r_bcel": (R, 63.0, 67.0, 1.0, RC(500)),      # Barshim crouched, roaring
         "r_kneel": (R, 72.5, 77.0, 1.0, RC(656)),     # Tamberi kneeling on the track
         "r_cry": (R, 77.6, 81.8, 1.0, RC(656)),       # Tamberi crying, hands on his head
         "r_laugh": (R, 92.0, 96.0, 1.0, RC(950)),     # the two laughing
         "r_hug2": (R, 98.0, 102.0, 1.0, RC(100)),     # the hug again
         "r_kiss": (R, 119.5, 122.6, 1.0, RC(560)),    # Barshim kisses the medal
         "bl_cast": (B, 63.9, 68.0, 1.0, OC(0)),       # the cast: ROAD TO... TOKYO 2020 (crossed) 2021
         "bl_flagsB": (B, 105.7, 108.8, 1.0, OC(60)),  # Barshim with the Qatar flag
         "bl_flagsT": (B, 105.7, 108.8, 1.0, OC(500)), # Tamberi with the Italy flag
         "k_b1": (K, 25.5, 27.8, 1.0, KC(650)),        # Getty: Barshim over the bar
         "k_t1": (K, 36.0, 40.5, 1.0, KC(1100)),        # Getty: Tamberi under the bar
         "k_b2": (K, 54.0, 58.5, 1.0, KC(650)),        # Getty: Barshim, TOKYO 2020
         "k_t2": (K, 62.8, 64.8, 1.0, KC(350)),          # 61.5-62.7 is still the interview        # Getty: Tamberi over the bar
         "k_b3": (K, 42.0, 43.6, 1.0, KC(560)),        # Getty: Barshim upside down
         "mc_face": (M, 0.8, 2.9, 1.0, MC(475)),       # Monaco 2016, Tamberi before the jump
         "mc_cel": (M, 103.8, 105.6, 1.0, MC(420)),    # Monaco 2016, Tamberi celebrating a clearance that night
         "mc_run": (M, 20.6, 22.2, 1.0, MC(560)),      # the run-up at 2.41
         "mc_jump": (M, 22.2, 23.6, 1.0, MC(400)),     # the jump
         "mc_mat": (M, 24.0, 27.5, 1.0, MC(230)),      # on the mat, holding the ankle
         "mc_med": (M, 60.5, 64.0, 1.0, MC(440)),      # the medics
         "h_face": (H, 170.0, 172.5, 1.0, HC(600)),    # Szekesfehervar 2018, Barshim
         "h_run": (H, 161.0, 163.0, 1.0, HC(900)),     # run-up
         "h_246": (H, 149.8, 151.8, 1.0, HC(1260)),   # FIX 2026-12-06: src re-cropped locally below the FIFA/ELO ad logos (old file src/_orig/)    # the board: 246
         "h_fall": (H, 312.6, 314.6, 1.0, HC(790)),    # on the track, holding his ankle
         "h_lie": (H, 296.0, 299.5, 1.0, HC(790)),     # lying on the track
         "y_bar": (Y, 10.5, 15.0, 1.0, "crop=202:360:300:0"),     # Moncton 2010, teenage Barshim celebrates
         "g_cast20": (G, 0.0, 2.4, 1.0, "crop=270:480:200:0"),     # photo: Tamberi with the cast, ROAD TO TOKYO 2020
         "g_casttrack": (G, 40.0, 47.0, 1.0, "crop=270:480:100:0")}  # photo: the cast on the Tokyo track
SEQ = [("c0", .25), ("h1", .05), ("h2", .05), ("h3", .05), ("h4", .10), ("h5", .25), ("n1", .10), ("t1", .20), ("n2", .10), ("n3", .05),
       ("n4", .10), ("n5", .15), ("n6", .05), ("n7", .15), ("b1", .20), ("n8", .10), ("n9", .15), ("n10", .05), ("n11", .15),
       ("t2", .20), ("b2", .15), ("n13", .15), ("b3", .30)]
WHO = {"c0": "TOKYO 2020 FINAL &middot; 1 AUG 2021", "t1": "GIANMARCO TAMBERI", "b1": "MUTAZ BARSHIM", "b2": "MUTAZ BARSHIM"}
TEXT = {
    "c0": "Can we have | *two golds? | It&rsquo;s *possible.",
    "h1": "That&rsquo;s | *Mutaz Barshim.",
    "h2": "Two golds: | one for him, | from *Qatar,",
    "h3": "and one | for his rival, | from *Italy,",
    "h4": "who brought | his old *leg cast | to the final.",
    "h5": "So why refuse | to win alone?",
    "n1": "They met | as *teenagers, | in 2010.",
    "t1": "Man, you won | the *World Championship. | I didn&rsquo;t even | get in the *final.",
    "n2": "Six years later, | Tamberi | set an Italian record, | three weeks | before Rio.",
    "n3": "Then he tried | *2.41.",
    "n4": "A torn | ankle *ligament. | No *Rio.",
    "n5": "On his cast, | he wrote: | *Road to Tokyo | 2020.",
    "n6": "Two years later, | *Barshim | went for | a *world record: | 2.46.",
    "n7": "*Same injury.",
    "b1": "A few moments later, | you&rsquo;re in | a wheelchair.",
    "n8": "Tamberi says | he was *there, | and stayed with him | *all night.",
    "n9": "Then Tokyo | was postponed. | 2020 | became 2021.",
    "n10": "In the final, | both cleared | every height | first time, | up to 2.37.",
    "n11": "Then | three misses each | at 2.39. | A jump off | would decide it.",
    "t2": "One can live | the best moment | of his life, | the other | will *cry. | What would | you do?",
    "b2": "So I would hate | for him | to end up | in the silver position.",
    "n13": "So he asked | for *two.",
    "b3": "We don&rsquo;t have | the same religion, | and all that | differences. | But when it comes | to sport, | we&rsquo;re really | the *same.",
}
OLY = "OLYMPICS / IOC"
ASP = "ASPIRE GLOBAL SUMMIT 2023"
CREDIT = {"X": "", "V": ""}
BITECREDIT = {"c0": OLY, "t1": ASP, "b1": ASP, "t2": ASP, "b2": "REUTERS", "b3": "BLOOMBERG QUICKTAKE"}
PC = {"paper.jpg": ""}
for c_, cr_ in [("m_off", OLY), ("m_ask", OLY), ("m_yes", OLY), ("m_hug", OLY), ("o_bface", OLY),
                ("o_dec", OLY), ("o_laugh", OLY),
                ("r_hug", "REUTERS"), ("r_flag", "REUTERS"), ("r_shake", "REUTERS"), ("r_bcel", "REUTERS"), ("r_kneel", "REUTERS"),
                ("r_cry", "REUTERS"), ("r_laugh", "REUTERS"), ("r_hug2", "REUTERS"), ("r_kiss", "REUTERS"),
                ("bl_cast", "BLOOMBERG"), ("bl_flagsB", "BLOOMBERG"), ("bl_flagsT", "BLOOMBERG"),
                ("k_b1", "BBC / GETTY IMAGES"), ("k_t1", "BBC / GETTY IMAGES"), ("k_b2", "BBC / GETTY IMAGES"), ("k_t2", "BBC / GETTY IMAGES"), ("k_b3", "BBC / GETTY IMAGES"),
                ("mc_face", "MONACO, 2016"), ("mc_cel", "MONACO, 2016"), ("mc_run", "MONACO, 2016"), ("mc_jump", "MONACO, 2016"), ("mc_mat", "MONACO, 2016"),
                ("mc_med", "MONACO, 2016"),
                ("h_face", "HUNGARY, 2018"), ("h_run", "HUNGARY, 2018"), ("h_246", "HUNGARY, 2018"), ("h_fall", "HUNGARY, 2018"), ("h_lie", "HUNGARY, 2018"),
                ("y_bar", "MONCTON, 2010 &middot; @MUTAZBARSHIM"), ("g_cast20", "GS+2"), ("g_casttrack", "GS+2")]:
    PC[f"{c_}.mp4@0"] = cr_
RED = "wcard:#FACC27"          # UPDATE 2 (Tal): Social Accords YELLOW cards, never red
PLAN = [          # FIX 2026-12-06 (review): no blank/Belarus/burned-text/flash frames, cry on "cry", captions off faces, 7 yellow cards
    ("c0", [(-0.95, "V", "m_ask.mp4@0", 50, "caplow"), (1, "V", "m_yes.mp4@0", 50, "caplow")]),
    ("h1", [(-0.22, "V", "o_bface.mp4@0.8", 50, "hit caplow"), (-0.22, "V", "r_laugh.mp4@1.2", 50, ""), (-0.22, "V", "h_face.mp4@0.4", 50, ""), (1, "V", "r_bcel.mp4@0.3", 50, "")]),          # 4 portraits on the name (FOUNDED)
    ("h2", [(-0.85, "V", "m_hug.mp4@1.4", 50, ""), (1, "V", "bl_flagsB.mp4@0", 50, "flag:qa@Qatar@540,1500")]),
    ("h3", [(1, "V", "bl_flagsT.mp4@0", 50, "hit flag:it@Italy@540,1500")]),
    ("h4", [(.35, "V", "g_casttrack.mp4@0", 50, ""), (.35, "V", "r_kneel.mp4@0", 50, ""), (.3, "V", "bl_cast.mp4@0", 50, "")]),
    ("h5", [(.33, "V", "r_cry.mp4@0", 50, "caplow"), (.67, "P", "paper.jpg", 50, RED)]),          # GLITCH 2026-12-06: "to win alone?" starts on the blank card (dark, 2x) and ran 0.7 s onto the hug photo still dark 2x: the card now holds to the end of h5 (the hug is still in n13)
    ("n1", [(-0.95, "V", "y_bar.mp4@0", 50, ""), (1, "P", "paper.jpg", 50, RED + ":in_2010.")]),
    ("t1", [(1, "V", "b_t1_0.mp4@0", 50, "punch:final:1.25")]),
    ("n2", [(-0.95, "P", "paper.jpg", 50, RED + ":Six_years_later,"), (-1.92, "V", "mc_face.mp4@0", 50, ""), (-1.25, "V", "mc_cel.mp4@0.47", 50, ""), (1, "V", "mc_run.mp4@0", 50, "")]),          # GLITCH 2026-12-06: mc_cel has Monaco's own dissolve at 0.33-0.43 (wide -> close): start past it; the run-up starts under "before Rio" and runs on into n3
    ("n3", [(.5, "V", "mc_run.mp4@0.57", 50, "z1.06"), (.5, "V", "mc_jump.mp4@0", 50, "")]),          # continues n2's last shot (23.89-24.46 = 0.57 s of mc_run); z1.06 picks up its push-in where it ended (1.06), no scale jump
    ("n4", [(-0.80, "V", "mc_mat.mp4@0", 50, ""), (-0.55, "V", "mc_med.mp4@0", 50, ""), (1, "P", "paper.jpg", 50, RED)]),          # the card on "No Rio."
    ("n5", [(.55, "V", "g_cast20.mp4@0", 50, ""), (.45, "V", "g_cast20.mp4@0.2", 50, "z1.5")]),
    ("n6", [(-0.95, "P", "paper.jpg", 50, RED + ":Two_years_later,"), (.28, "V", "h_face.mp4@0", 50, ""), (.36, "V", "h_run.mp4@0.35", 50, ""),
            (.36, "V", "h_246.mp4@0", 50, "")]),
    ("n7", [(1, "V", "h_fall.mp4@0.6", 50, "")]),
    ("b1", [(1, "V", "b_b1_0.mp4@0", 50, "")]),
    ("n8", [(.35, "V", "h_lie.mp4@1.2", 50, ""), (.3, "V", "h_run.mp4@0.85", 50, ""), (.35, "V", "r_laugh.mp4@1.15", 50, "")]),          # GLITCH 2026-12-06: Reuters dissolve frame at 0.97 (snap moved @1.05 to 0.98)
    ("n9", [(-1.0, "V", "k_b2.mp4@2.5", 50, ""), (-1.15, "V", "bl_cast.mp4@0.5", 50, ""), (1, "P", "paper.jpg", 50, RED + ":became_2021.")]),
    ("n10", [(-0.95, "P", "paper.jpg", 50, RED + ":In_the_final,"), (-0.38, "V", "k_b1.mp4@0.82", 50, ""), (-0.38, "V", "k_t1.mp4@0.45", 50, ""),          # GLITCH 2026-12-06: BBC cut at 0.27 (snap moved @0.3 to 0.19: 3 frames of the interview)
             (-0.38, "V", "k_b2.mp4@0.45", 50, ""), (-0.38, "V", "k_t2.mp4@0.05", 50, ""), (1, "V", "r_bcel.mp4@0", 50, "count:cap||2.10..2.37|_m")]),          # the counter lands on the spoken "2.37"
    ("n11", [(.25, "V", "k_b3.mp4@0", 50, ""), (.25, "V", "k_t1.mp4@2.0", 50, ""), (-0.75, "V", "k_b1.mp4@0.80", 50, ""), (.25, "V", "o_dec.mp4@0", 50, "")]),          # k_b1 ends before the BBC subtitle at 1.75
    ("t2", [(-1.8, "V", "b_t2_0.mp4@0", 50, ""), (-1.6, "V", "r_bcel.mp4@1.6", 50, ""), (-1.6, "V", "r_cry.mp4@1.4", 50, "caplow"), (1, "V", "b_t2_0.mp4@5.00", 50, "")]),          # "best moment" on the roar, "cry" on the tears
    ("b2", [(-0.42, "V", "r_kneel.mp4@1.0", 50, ""), (1, "V", "b_b2_0.mp4@0.42", 50, "caplow")]),          # Reuters cuts from a photo to him at 0.40
    ("n13", [(.5, "V", "r_laugh.mp4@2.6", 50, ""), (.5, "V", "r_hug2.mp4@0.8", 50, "")]),          # GLITCH 2026-12-06: Reuters cut + dissolve at 0.57 (snap moved @0.6 to 0.47: 3 frames of the scream photo)
    ("b3", [(-1.35, "V", "bl_flagsB.mp4@1.0", 50, ""), (-1.55, "V", "b_b3_0.mp4@1.35", 50, "caplow"), (-1.50, "V", "r_shake.mp4@1.0", 50, ""),
            (-1.18, "V", "b_b3_0.mp4@4.40", 50, "caplow"), (1, "V", "r_flag.mp4@1.0", 50, "")]),          # Bloomberg cuts away at 1.33 and 5.60: the bite shots stay inside 1.35-5.58
    ("end", [(1, "V", "m_hug.mp4@1.4", 50, "")]),          # the ending reuses the hook's picture
]
MUSIC_CUES = [("cut", 0.0), ("return", "h1", -3), ("thin", "n1", "n6.end"), ("sub", "n2"), ("sub", "n6"),
              ("drop", "n7", "b1.end"), ("level", "n8", -5), ("level", "n10", -2), ("gap", "t2", 0.4), ("return", "n13", -2), ("boom", "n13@two"), ("level", "b3", -5),
              ("cut", "b3.end")]
MUSIC_AUTO = True
END_HOLD = 0.6          # FIX 2026-12-06: Founded's tail is ~0.35 s; the 1.8 s silent hold read as dead air
GEO = {}
