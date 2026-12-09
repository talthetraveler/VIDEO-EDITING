# HATZALAH MEDIC - the Muslim volunteers who saved the founder's father. AI story, V1, 2026-12-05.
# Research + every source: A:/CLAUDE WORK/hatzalah-medic/RESEARCH.md ; fact ledger: script.md (this folder).
# SPINE = Eli Beer's own voice, TEDMED 2013 (TED's YouTube d0LQCXCiW8g, 720p). The ONLY on-camera telling of the father save we
# found. His tellings disagree on details (who did CPR, the defibrillator, whether the medic was Muhammad himself), so the film
# says only what TED says in his words: "one of the first volunteers to arrive ... was one of these Muslim volunteers from east
# Jerusalem who was in the first course to join Hatzalah. And he saved my father." We NEVER say the medic was Muhammad.
# Look: Tal's level target (BUILD-BRIEF UPDATE, @founded DgGWaDZRkwD): full-bleed 9:16 every shot, moving footage, a picture per
# noun, Social Accords yellow cards (#FACC27) for the turns, FOUNDED's caption line (CAPLOOK "rolefont", UPDATE 2), one warm grade, impacts on person intros,
# music thin -> near drop-out -> back full -> dead stop. Zero AI pictures: every shot is real (one United Hatzalah DRAMATIZATION,
# credited as such, for a father collapsing at home).
S_ = "A:/CLAUDE WORK/hatzalah-medic/src/"
TED = S_ + "d0LQCXCiW8g.mp4"          # Eli Beer, TEDMED April 2013 (TED channel, 1280x720)
UH12 = S_ + "y5rj4D-s_gE.mp4"         # United Hatzalah "United to Save Lives", East Jerusalem team, Oct 2012 (Beer + Murad Alian, the course, the vests)
WALLA = S_ + "sXGkMcp2uG8.mp4"        # Walla! TV, 8 Dec 2012, via United Hatzalah: Muhammad Asali of Abu Tur, his father's photo (SD picture x168-1132, y0-545)
UH23 = S_ + "14TCQQnrjMU.mp4"         # United Hatzalah "What is United Hatzalah?", 2023, 1080p
DRAMA = S_ + "W-CJqSJ5Llg.mp4"        # United Hatzalah ambucycle film, 2012: a STAGED father collapsing at a family party (dramatization)
IMFC = S_ + "CGElRFmG79Q.mp4"         # International Multi-Faith Coalition, "The Golden Rule" (2024): "I'm Christian" volunteer, POV ride
EAST19 = S_ + "LRRQBrdxIfU.mp4"       # United Hatzalah 2019, an East Jerusalem ambucycle volunteer (Nidal) on his streets
def C9(x, w=405, h=720, y=0): return f"crop={w}:{h}:{x}:{y}"          # a 9:16 window out of a 1280x720 frame
def H9(x, w=608, h=1080, y=0): return f"crop={w}:{h}:{x}:{y}"         # a 9:16 window out of a 1920x1080 frame
PREP_VF = "scale=-2:1080,setsar=1"          # keep the 1080p sources sharp (Parastoo precedent)
LOOK = "deploy"
NO_GLOW = True
GOLD = "#FACC27"                # UPDATE 2: Social Accords yellow (the engine rewrites every house #FACC27 to GOLD, so the cards stay SA yellow)
CAPLOOK = "rolefont"          # BUILD-BRIEF UPDATE 2 (Tal): FOUNDED's caption line
CAPBLUR = True
GRADE = True                   # one warm grade over TED's purple stage, 2012 SD news and 2023 1080p promo
IMPACTS = True                 # impact + sub on the person intros ("hit"), the last word
SNAPCUTS = True                # UPDATE 2; the b_* sync shots carry their snapped start as @offset (checked against the engine log)
PACE = (45, 60)
VOICE = "JBFqnCBsd6RMkjVDRZzb"      # George
SPEED = 1.1
# FIX 2026-12-06 (review): h1 is gone - the film now cold-opens on Beer's own TED line (c0), so the body no longer repeats the hook.
L = [("h2", "And it all started with another father."),
     ("n1", "This is Eli Beer. He founded United Hatzalah: volunteer medics on motorbikes, across Israel."),
     ("n2", "One day, two Muslims from East Jerusalem asked to meet him."),
     ("n3", "Eli Beer says he had one condition: bring twenty-five more people like you."),
     ("n5", "Muhammad's father waited over an hour. Eli's father got help in minutes, from the volunteers Muhammad asked for.")]
# Bites: Eli Beer at TEDMED 2013. Sound edges from the waveform (RMS, 40 ms): b1 starts 0.1 s before "Muhammad", ends 0.1 s after
# "Jerusalem" (TED's camera cuts to the wide at 456.30); b2 ends in the 0.5 s silence before "So I went ahead"; b3 ends before
# "Something special"; b4 ends 0.4 s after "moment" (applause after). Crops: Beer's face in the medium close-up.
# c0 + b4 FIX 2026-12-06 (A: offline): vo/c0.wav and the new vo/b4.wav were cut LOCALLY from the old vo/b4.wav (kept in vo/_orig/b4.wav,
# TED 516.86-532.80), edges from a 10 ms RMS read: c0 = b4 3.30-7.88 ("one of the first volunteers ... these Muslim volunteers"),
# b4 = b4 0.00-3.26 ("When my own father collapsed ... cardiac arrest") + b4 12.40-15.94 ("And he saved my father. Could you imagine ...").
# The ranges below say the same thing in TED time, so prep.py would rebuild the same files.
ON = {"c0": (TED, [(520.16, 524.74)], (516.86, 532.95), C9(470)),
      "b1": (TED, [(440.80, 456.40)], (440.80, 456.30), C9(520)),     # "Muhammad Asli and Murad Alyan. When Muhammad told me his personal story, how his father, 55 years old, collapsed at home, had a cardiac arrest, and it took over an hour for an ambulance arrive, and he saw his father die in front of his eyes, he asked me, 'Please start this in east Jerusalem.'"
      "b2": (TED, [(460.92, 467.62)], (460.92, 461.60), C9(480)),     # "and it's not about saving Jews. It's not about saving Muslims. It's not about saving Christians. It's about saving people." (picture all B-roll: TED's wide has its logo)
      "b3": (TED, [(482.44, 488.40)], (482.44, 483.94), C9(390)),     # "We started hand in hand saving Jews and Arabs. Arabs were saving Jews. Jews were saving Arabs." (the wide, cropped clear of the TED letters)
      "b4": (TED, [(516.86, 520.12), (529.26, 532.80)], (516.86, 532.95), C9(470))}     # "When my own father collapsed a few years ago from a cardiac arrest, one of the first volunteers to arrive to save my father was one of these Muslim volunteers from east Jerusalem who was in the first course to join Hatzalah. And he saved my father. Could you imagine how I felt in that moment?"
BITELANG = {}
CLIPS = {"beer_sit": (UH12, 25.0, 28.6, 1.0, C9(40)),            # Beer listening (mouth closed), 2012
         "murad_sit": (UH12, 13.6, 17.4, 1.0, C9(760)),          # Murad Alian listening
         "vest_ar": (UH12, 20.0, 23.6, 1.0, C9(450)),            # a medic's vest: "مسعف EMT" (Arabic + English)
         "beer_walk": (UH12, 581.0, 585.0, 1.0, C9(200)),          # Beer with Murad on the lawn
         "murad_walk": (UH12, 581.0, 585.0, 1.0, C9(560)),
         "classroom": (UH12, 67.8, 71.1, 1.0, C9(910, 340, 605)),          # the East Jerusalem medics' course, Oct 2012 (right of the instructor's name chip)
         "group": (UH12, 630.1, 633.6, 1.0, C9(330)),            # the East Jerusalem team photo, 2012
         "hug_ej": (UH12, 623.8, 626.2, 1.0, C9(350, 338, 600)), # Beer embraces Sadan Nidal in his new vest (above the burned subtitle)
         "stretcher": (UH12, 51.35, 53.2, 1.0, C9(280)),          # a patient on a board, 2012 film
         "walla_muh": (WALLA, 183.2, 186.0, 1.0, C9(540, 281, 500)),     # Muhammad Asali at the Old City walls (above the Walla mic)
         "walla_home": (WALLA, 68.0, 71.5, 1.0, C9(545, 306, 545)),      # Muhammad at home
         "father": (WALLA, 73.9, 76.4, 1.0, C9(508, 225, 400, 113)),   # FIX 2026-12-06: tighter + lower so the face sits above the low caption (src re-cropped locally; old file src/_orig/)      # his father's photo, held up
         "abutur": (WALLA, 9.3, 11.0, 1.0, C9(199, 192, 341)),          # FIX 2026-12-06: above Walla's burned "Abu Tur / Jerusalem" (re-cropped locally); NOT USED now (white sign under a white caption)           # the Abu Tur sign (Hebrew / Arabic / English)
         "walla_oldcity": (WALLA, 107.0, 109.6, 1.0, C9(560, 306, 545)), # an ambucycle out of an Old City gate past Haredi men
         "walla_ride": (WALLA, 177.0, 181.0, 1.0, C9(500, 306, 545)),    # an East Jerusalem ambucycle by the walls
         "dram_clutch": (DRAMA, 34.0, 36.8, 1.0, H9(860)),       # DRAMATIZATION: a father clutches his chest
         "dram_fall": (DRAMA, 44.0, 45.6, 1.0, H9(1300)),        # DRAMATIZATION: he collapses
         "dram_floor": (DRAMA, 52.5, 54.2, 1.0, H9(600)),        # DRAMATIZATION: on the floor (right of the burned timer)
         "traffic": (DRAMA, 70.4, 72.2, 1.0, H9(980)),           # an ambulance stuck in traffic (right of the burned timer)
         "cpr": (UH23, 61.83, 63.8, 1.0, H9(510)),
         "kippah": (UH23, 84.64, 86.37, 1.0, H9(180)),
         "moto_rider": (UH23, 142.16, 144.0, 1.0, H9(900)),
         "moto_pose": (UH23, 127.56, 129.65, 1.0, H9(290)),
         "moto_box": (UH23, 132.06, 133.70, 1.0, H9(250)),
         "fleet": (UH23, 109.9, 113.45, 1.0, H9(656)),
         "hijab": (UH23, 211.0, 214.0, 1.0, H9(660)),
         "hug": (UH23, 184.4, 187.1, 1.0, H9(470)),
         "home": (UH23, 237.13, 238.76, 1.0, H9(700)),
         "christian": (IMFC, 4.4, 6.6, 1.0, "crop=270:480:885:600"),     # the volunteer IMFC labels "I'm Christian" (label above the crop: it would not fit 9:16)
         "pov": (IMFC, 114.45, 117.45, 1.0, "crop=450:800:771:62"),       # ambucycle POV through a tunnel (inside IMFC's frame)
         "moto_night": (IMFC, 117.6, 119.6, 1.0, "crop=450:800:771:62"),  # an ambucycle in night traffic (inside IMFC's frame)
         "ej_street": (EAST19, 76.5, 80.0, 1.0, "crop=506:900:765:0"),  # an ambucycle on an East Jerusalem street (above the burned subtitle)
         "ted_quiet": (TED, 469.2, 471.8, 1.0, C9(480)),
         "ted_end": (TED, 530.30, 532.95, 1.0, "crop=405:720:'500+245*min(1,t/1.2)':0")}                 # the same take; the crop follows him as he steps across the frame on "Could you imagine"
SEQ = [("c0", .15), ("h2", .15), ("n1", .10), ("n2", .05), ("b1", .20), ("b2", .15), ("n3", .10), ("b3", .30), ("b4", .12), ("n5", .25)]
WHO = {}
TEXT = {
    "c0": "One of the *first volunteers | to arrive | to save my father | was one of these | *Muslim volunteers.",
    "h2": "And it all started | with *another father.",
    "n1": "This is *Eli Beer. | He founded | *United Hatzalah: | volunteer medics | on motorbikes, | across *Israel.",
    "n2": "One day, | two Muslims | from East Jerusalem | asked to *meet him.",
    "b1": "Muhammad Asali | and Murad Alian. | When Muhammad | told me | his personal story, | how his father, | 55 years old, | collapsed at home, | had a cardiac arrest, | and it took | *over an hour | for an ambulance to arrive, | and he saw | his father die | in front of his eyes, | he asked me, | &ldquo;Please start this | in *East Jerusalem.&rdquo;",
    "b2": "And it&rsquo;s not about | saving *Jews. | It&rsquo;s not about | saving *Muslims. | It&rsquo;s not about | saving *Christians. | It&rsquo;s about | saving *people.",
    "n3": "Eli Beer says | he had *one condition: | bring *twenty-five | more people | like you.",
    "b3": "We started | hand in hand, | saving Jews and Arabs. | Arabs were | saving Jews. | Jews were | saving Arabs.",
    "b4": "When my own father | collapsed | a few years ago | from a cardiac arrest&hellip; | And he *saved my father. | Could you imagine | how I felt | in that *moment?",
    "n5": "Muhammad&rsquo;s father | waited *over an hour. | Eli&rsquo;s father | got help | in *minutes, | from the volunteers | Muhammad | *asked for.",
}
CREDIT = {"X": "", "V": ""}
TM = "TEDMED 2013"
BITECREDIT = {"c0": TM, "b1": TM, "b2": TM, "b3": TM, "b4": TM}
UHC, WAL, DRC = "UNITED HATZALAH", "WALLA! TV, 2012", "DRAMATIZATION &middot; UNITED HATZALAH"
PC = {"paper.jpg": ""}
for c_, cr_ in [("beer_sit", UHC + ", 2012"), ("murad_sit", "MURAD ALIAN &middot; " + UHC + ", 2012"), ("vest_ar", UHC + ", 2012"),
                ("beer_walk", UHC + ", 2012"), ("murad_walk", UHC + ", 2012"), ("classroom", "EAST JERUSALEM COURSE, 2012"),
                ("group", "EAST JERUSALEM TEAM, 2012"), ("hug_ej", UHC + ", 2012"), ("stretcher", UHC + ", 2012"),
                ("walla_muh", "MUHAMMAD ASALI &middot; " + WAL), ("walla_home", "MUHAMMAD ASALI &middot; " + WAL),
                ("father", "HIS FATHER &middot; " + WAL), ("abutur", "ABU TUR &middot; " + WAL), ("walla_oldcity", WAL), ("walla_ride", WAL),
                ("dram_clutch", DRC), ("dram_fall", DRC), ("dram_floor", DRC), ("traffic", UHC),
                ("cpr", UHC), ("kippah", UHC), ("moto_rider", UHC), ("moto_pose", UHC), ("moto_box", UHC), ("fleet", UHC),
                ("hijab", UHC), ("hug", UHC), ("home", UHC), ("christian", "THE GOLDEN RULE &middot; IMFC"), ("pov", "THE GOLDEN RULE &middot; IMFC"), ("moto_night", "THE GOLDEN RULE &middot; IMFC"),
                ("ej_street", UHC + ", 2019"), ("ted_quiet", TM), ("ted_end", TM)]:
    PC[f"{c_}.mp4@0"] = cr_
# Bite shots are timed off Groq word starts in the TED source (A:/CLAUDE WORK/hatzalah-medic/tx/ted_420.json) and the RMS profile;
# a b_<seg>_0.mp4@T shot starts T s into the bite, so its picture stays in sync (SNAPCUTS moves cuts onto word onsets, so each @T is set to the snapped start - check _eng.log).
PLAN = [          # FIX 2026-12-06: cold open on Beer, real footage for Muhammad's father, captions off faces (caplow), 5 yellow cards
    ("c0", [(-0.95, "V", "ted_quiet.mp4@0.6", 50, ""), (-2.45, "V", "b_b4_0.mp4@4.25", 50, ""), (1, "V", "vest_ar.mp4@0", 50, "")]),
    ("h2", [(-1.06, "V", "ej_street.mp4@0", 50, ""), (1, "V", "father.mp4@0.1", 50, "caplow")]),
    ("n1", [(-0.22, "V", "ted_quiet.mp4@1.3", 50, "hit"), (-0.22, "V", "beer_sit.mp4@0.5", 50, ""), (-0.22, "V", "b_b4_0.mp4@13.0", 50, ""), (-0.39, "V", "beer_walk.mp4@2.0", 50, ""), (-0.95, "V", "moto_box.mp4@0", 50, ""), (-1.50, "V", "moto_pose.mp4@0", 50, ""),
            (-0.76, "V", "moto_night.mp4@0", 50, ""), (1, "V", "fleet.mp4@0", 50, "flag:il@Israel")]),
    ("n2", [(-0.66, "P", "paper.jpg", 50, "wcard:#FACC27:One_day"), (-0.76, "V", "murad_walk.mp4@0", 50, "caplow"), (-0.62, "V", "walla_oldcity.mp4@1.0", 50, ""), (1, "V", "beer_walk.mp4@0", 50, "")]),
    ("b1", [(-1.55, "V", "walla_home.mp4@0", 50, "hit caplow"), (-0.85, "V", "murad_sit.mp4@0", 50, "hit caplow"), (-2.00, "V", "beer_sit.mp4@1.0", 50, "caplow"),
            (-1.50, "V", "b_b1_0.mp4@4.40", 50, ""),          # GLITCH 2026-12-06: TED cuts wide->close at 4.23; the cut snapped to "how" (21.48 = 4.20) and showed 1 frame of the wide. Now on "his" (21.68 = 4.40), same end; beer_sit caplow so "how his father," (21.52, it now starts on beer_sit) stays in the low slot over the close-up
            (-1.45, "V", "cpr.mp4@0.2", 50, ""), (-1.40, "V", "dram_floor.mp4@0", 50, ""),
            (-1.53, "P", "paper.jpg", 50, "wcard:#FACC27:over_an_hour"), (-0.87, "V", "traffic.mp4@0", 50, ""),
            (-2.30, "V", "father.mp4@0.1", 50, "caplow"), (-1.44, "V", "b_b1_0.mp4@13.45", 50, ""), (1, "V", "ej_street.mp4@1.5", 50, "")]),
    ("b2", [(-1.72, "V", "kippah.mp4@0", 50, ""), (-1.50, "V", "hijab.mp4@0", 50, "caplow"), (-2.03, "V", "christian.mp4@0", 50, "caplow"), (1, "V", "hug.mp4@0", 50, "")]),
    ("n3", [(-1.00, "V", "beer_walk.mp4@1.5", 50, ""), (-0.96, "P", "paper.jpg", 50, "wcard:#FACC27"), (-0.54, "V", "murad_walk.mp4@1.2", 50, "caplow"),
            (1, "V", "group.mp4@0", 50, "count:cap||0..25|_more_people")]),
    ("b3", [(-1.50, "V", "b_b3_0.mp4@0", 50, ""), (-2.16, "V", "hug_ej.mp4@0", 50, ""), (-1.10, "V", "walla_oldcity.mp4@0", 50, ""), (1, "V", "stretcher.mp4@0", 50, "")]),
    ("b4", [(-1.40, "P", "paper.jpg", 50, "wcard:#FACC27"), (-1.00, "V", "home.mp4@0", 50, ""), (-0.86, "V", "moto_rider.mp4@0.7", 50, ""),
            (-1.10, "V", "b_b4_0.mp4@12.40", 50, ""), (1, "V", "ted_end.mp4@0.06", 50, "")]),
    ("n5", [(-0.70, "V", "father.mp4@1.2", 50, "caplow"), (-1.45, "V", "traffic.mp4@0.3", 50, ""), (-0.65, "V", "ted_quiet.mp4@1.6", 50, ""), (-1.00, "P", "paper.jpg", 50, "wcard:#FACC27"),
            (-0.90, "V", "group.mp4@0.8", 50, ""), (1, "V", "walla_home.mp4@1.8", 50, "caplow")]),
    ("end", [(1, "V", "vest_ar.mp4@2.0", 50, "")]),
]
# Sound shape (BUILD-BRIEF UPDATE): full under the hook, boom on the name reveal, thin under the backstory, near drop-out under
# "over an hour ... die", back full on "it's about saving people", a gap before the turn (his father), out under "And he saved my
# father", back bigger for the callback, dead stop on the last word.
MUSIC_CUES = [("thin", "n2", "b1@over"), ("drop", "b1@over", "b1.end"), ("return", "b2", 0), ("level", "n3", -7), ("level", "b3", -3),
              ("gap", "b4", 0.4), ("thin", "b4", "b4@And"), ("cut", "b4@And"), ("return", "n5", -4), ("cut", "n5.end")]
MUSIC_AUTO = True
END_HOLD = 0.6          # FIX 2026-12-06: Founded's tail is ~0.35 s; the 1.8 s silent hold read as dead air
GEO = {}
