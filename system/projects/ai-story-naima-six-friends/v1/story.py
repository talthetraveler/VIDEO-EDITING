# Naima and the six friends, Melbourne - AI story V1, 2026-12-05.
# Six Jewish friends sign up (CRISP, Australia's community refugee sponsorship program) to welcome a refugee family they have never
# met; they are matched with Naima Ali Farah, a Muslim mother from Somalia, and her son Feisal. Facts + sources: script.md.
# ALL footage: ABC "Australian Story" (YouTube 8XkIfUa8xOc, 29:50, "Sky's the Limit", ABC TV 13 Jul 2026) - short excerpts, our own
# narration, credited on every shot. The ABC News article (12 Jul 2026) is the proof clipping. NOT cleared.
# Brief: system/projects/ai-story-kit/BUILD-BRIEF-2026-12-05.md incl. the UPDATE (Tal's level target: full-bleed 9:16 on every shot,
# a picture per noun, red cards for turns and dates, impacts on person intros, music thins/drops/returns, the ending reuses the hook).
# The violent backstory is ONE line (n2) over her face and Mogadishu streets - nothing graphic is shown or said.
S = "A:/CLAUDE WORK/naima-six-friends/abc_8XkIfUa8xOc.mp4"          # 1920x1080 25p; "AUSTRALIAN STORY" bug at x 1518-1822, y 42-95


def C(x0, y0=110):          # full-bleed 9:16 out of the 16:9 frame: 540x960. y0 >= 100 is always under the corner bug;
    return f"crop=540:960:{x0}:{y0}"          # x0 + 540 <= 1515 clears it at any y (burned subtitles sit at y ~940-1050)


PREP_VF = "scale=-2:1080:flags=lanczos,setsar=1"          # keep the 1080p source sharp (540x960 -> 608x1080)
LOOK = "deploy"
NO_GLOW = True
CAPLOOK = "rolefont"          # UPDATE 2 (Tal, evening 2026-12-05): FOUNDED's caption line - one size, y 0.50, function words + dates in serif italic, each word HARD on its onset
CAPBLUR = False          # FOUNDED: no fade, no blur
GRADE = True          # FOUNDED: one warm grade over every picture
IMPACTS = True          # FOUNDED: impact + sub on person intros (WHO chips, "hit" shots), each spoken year, the last word
# GOLD left at the engine default #FACC27 (Social Accords yellow): the engine maps #FACC27 to a story GOLD, and UPDATE 2 wants SA yellow cards
SNAPCUTS = True
PACE = (45, 60)
CUTTICK = -12
END_HOLD = 1.0          # ends on Naima's own voice; the SA outro follows
VOICE = "JBFqnCBsd6RMkjVDRZzb"      # George
SPEED = 1.1
L = [("h1", "Six Jewish friends in Melbourne, Australia, welcomed a Muslim refugee family they had never met."),          # review 2026-12-06: "Muslim" was at 6.5 s; the contradiction now lands by ~3 s
     ("h2", "A mother from Somalia, and her son."),
     ("n1", "Naima had waited nine years as a refugee."),
     ("n2", "Back home, extremists took her arm, for going to school."),
     ("n3", "Before they met, the friends told them: we're a Jewish group. If that's a problem, say so."),
     ("n4", "In June 2025, on a freezing night, they met at the airport."),
     ("n5", "Then, a year of firsts. Their own bedrooms. Windows without bars. An ATM."),
     ("n6", "Her new arm, she named Royal, after the Royal Melbourne Hospital."),
     ("n7", "In Ramadan, they broke the fast together. At Jewish New Year, apples and honey."),
     ("n8", "Now the group plans to sponsor another refugee family, with Naima on the team.")]
# Bites, every one checked against ABC's subtitles, Groq word times (whisper-large-v3) and a 50 ms RMS read of the edges
# (A:/CLAUDE WORK/naima-six-friends/words/, rms.py). The source has ABC's score under the speech, so edges are cut on word dips.
ON = {"frel": (S, [(563.13, 570.26)], (563.13, 570.27), C(450)),          # Feisal: "I don't care about your religion. I don't care about your background. Are you a good person, and can we get along?" (next: Lyn "You know..." 570.45; source cut 570.28)
      "dave": (S, [(640.45, 648.70)], (640.45, 649.00), C(900)),          # Dave Clarke: "And they both just immediately threw themselves into our arms, and they were both crying, and it was amazing." (source cut 646.64 -> the Melbourne-airport group photo)
      "atm": (S, [(698.85, 701.50)], (698.85, 701.60), C(930)),          # Naima: "I was like, why is the wall giving us money?" (next: "Hello?" 701.70; source cuts 699.44 ATM -> her face, 701.64)
      "fturn": (S, [(180.30, 190.25)], (180.30, 190.60), C(420)),          # Feisal: "Every time I see them, I see aunts, I see uncle, I see grandmother. They filled a spot in my heart that was empty." (next speaker 192.24)
      "e3": (S, [(1569.62, 1575.58)], (1569.62, 1576.20), C(780))}          # Naima: "A Jew person and a Muslim person, we are the same. We breathe the same air." (next: "Strength" 1575.75; source cut 1570.64 hug -> her, 1576.28)
BITELANG = {}
CLIPS = {
    # the six friends + Naima + Feisal (hook portraits, reused at the end)
    "p_dan": (S, 205.00, 206.60, 1.0, C(890)),          # Danielle Clayman
    "p_lyn": (S, 502.30, 503.90, 1.0, C(500)),          # Lyn Benson
    "p_kar": (S, 289.00, 291.20, 1.0, C(930)),          # Karen Silberberg
    "p_jen": (S, 753.00, 755.80, 1.0, C(810)),          # Jennifer Balint
    "p_dav": (S, 645.30, 646.55, 1.0, C(870)),          # Dave Clarke (after his name super)
    "p_nic": (S, 763.00, 765.50, 1.0, C(850)),          # Nicole Schlesinger
    "p_nai": (S, 1023.00, 1025.50, 1.0, C(870)),          # Naima
    "p_fei": (S, 481.00, 483.60, 1.0, C(490)),          # Feisal
    "tram": (S, 1173.60, 1176.50, 1.0, C(970)),          # Melbourne tram
    "web": (S, 394.50, 397.90, 1.0, C(950)),          # Community Refugee Sponsorship Australia site: "Everyday Australians are supporting refugees..."
    "vcall": (S, 1070.70, 1073.60, 1.0, C(470)),          # Naima on a phone video call
    "vcall2": (S, 1078.00, 1082.00, 1.0, C(430)),          # the video call again (AUSTRALIA scarf)
    "som": (S, 1014.60, 1019.50, 1.0, C(500)),          # Mogadishu old harbour and lighthouse
    "train": (S, 528.60, 534.50, 1.0, C(690)),          # Naima at a train window, Melbourne
    "selfie": (S, 599.10, 603.90, 1.0, C(680, 60)),          # Naima and Feisal, a selfie
    "photo": (S, 506.60, 511.70, 1.0, C(700, 60)),          # Naima and Feisal, a family photo
    "mog": (S, 808.40, 811.20, 1.0, C(700)),          # Mogadishu market street
    "mog2": (S, 811.40, 815.40, 1.0, C(700)),          # Mogadishu street
    "sad": (S, 1026.00, 1030.00, 1.0, C(970)),          # Naima, eyes down
    "sofa": (S, 545.10, 551.60, 1.0, C(610)),          # three of the friends talking
    "plane": (S, 604.10, 608.10, 1.0, C(590)),          # a plane landing at night
    "arr": (S, 608.30, 610.80, 1.0, C(800)),          # Melbourne airport arrivals
    "welcome": (S, 621.10, 625.70, 1.0, C(930)),          # the friends at the airport: WELCOME NAIMA + FEISAL signs (photo)
    "bed": (S, 1127.00, 1132.90, 1.0, C(640)),          # her bedroom
    "houses": (S, 687.90, 689.40, 1.0, C(690)),          # Melbourne street: low fences, no bars on the windows (EP 704-717)
    "atmb": (S, 696.60, 698.80, 1.0, C(930)),          # the ATM
    "prosth": (S, 1133.20, 1137.10, 1.0, C(770)),          # the prosthetic hand
    "fit": (S, 1099.00, 1105.40, 1.0, C(684, 60)),          # first fitting (her own vertical phone video), before the burned subtitle
    "hosp": (S, 1094.80, 1098.10, 1.0, C(220)),          # Royal Melbourne Hospital sign
    "eid": (S, 1307.80, 1314.50, 1.0, C(770)),          # Nicole visits for Eid: the hug at the door
    "eid2": (S, 1303.00, 1307.50, 1.0, C(500)),          # Feisal opens the door
    "honey": (S, 132.62, 134.14, 1.0, C(800)),          # honey poured for the apples
    "hugk": (S, 129.10, 132.50, 1.0, C(850)),          # hugs in the kitchen ("aunts")
    "hugm": (S, 134.20, 136.20, 1.0, C(760)),          # a hug for Feisal ("uncle")
    "lyn2": (S, 504.00, 506.40, 1.0, C(540)),          # Lyn, the group's "matriarch" ("grandmother")
    "group": (S, 213.95, 218.80, 1.0, C(610)),          # the whole group outside the house
    "awards": (S, 1630.00, 1639.50, 1.0, C(1000)),          # Naima at the community refugee sponsorship awards, Sydney
}
SEQ = [("h1", .05), ("h2", .15), ("n1", .05), ("n2", .25), ("n3", .05), ("frel", .05), ("n4", .05), ("dave", .05), ("n5", .05),
       ("atm", .10), ("n6", .05), ("n7", .05), ("fturn", .15), ("n8", .10), ("e3", .05)]
WHO = {"frel": "FEISAL, NAIMA&rsquo;S SON", "dave": "DAVE CLARKE, VOLUNTEER", "atm": "NAIMA ALI FARAH"}
TEXT = {
    "h1": "*Six Jewish friends | in Melbourne, *Australia, | welcomed a Muslim | refugee family | they had never *met.",
    "h2": "A *mother | from *Somalia, | and her *son.",
    "n1": "Naima had waited | nine years | as a *refugee.",
    "n2": "Back home, | extremists | took her *arm, | for going to *school.",
    "n3": "Before they met, | the friends told them: | we&rsquo;re a Jewish group. | If that&rsquo;s a problem, | say *so.",
    "frel": "I don&rsquo;t care | about your *religion. | I don&rsquo;t care | about your background. | Are you | a good *person, | and can we | get *along?",
    "n4": "In June 2025, | on a freezing night, | they met | at the *airport.",
    "dave": "And they both | just immediately | threw themselves | into our *arms, | and they were | both *crying, | and yeah, | it was *amazing.",
    "n5": "Then, | a year of firsts. | Their own *bedrooms. | Windows | without *bars. | An *ATM.",
    "atm": "I was like, | why is the wall | giving us *money?",
    "n6": "Her new arm, | she named *Royal, | after the Royal | Melbourne Hospital.",
    "n7": "In Ramadan, | they broke | the fast *together. | At Jewish New Year, | apples and *honey.",
    "fturn": "Every time | I see them, | I see *aunts, | I see *uncle, | I see *grandmother. | They filled a spot | in my heart | that was *empty.",
    "n8": "Now the group | plans to sponsor | another refugee *family, | with Naima | on the *team.",
    "e3": "A Jew person | and a Muslim person, | we are the *same. | We breathe | the same *air.",
}
ABC = "ABC &middot; AUSTRALIAN STORY"
CREDIT = {"X": "", "V": ""}
BITECREDIT = {k: ABC for k in ON}
PC = {"paper.jpg": "", "clip_abc.mp4@0": "", "clip_next.mp4@0": ""}
for c_ in CLIPS:
    PC[f"{c_}.mp4@0"] = ABC
PC["atmc.mp4@0"] = ABC          # glitch hunt 2026-12-06: src/atmc.mp4 = the clean first frame of atmb.mp4 with a slow push-in (made locally, A: unplugged)
PLAN = [          # fixed shares (negative = seconds) put each cut on its word (words.json); SNAPCUTS moves the rest onto onsets
    # review 2026-12-06: "caplow" (y 1480) on every close-up that is not a bite - the y 960 line sat on mouths (p_*, sad, selfie, lyn2, p_fei)
    ("h1", [(-0.17, "V", "p_nic.mp4@0", 50, "hit caplow"), (-0.17, "V", "p_lyn.mp4@0", 50, "caplow"), (-0.17, "V", "p_dan.mp4@0", 50, "caplow"),          # "Six Jewish friends": the six, 5 frames each
            (-0.17, "V", "p_kar.mp4@0", 50, "caplow"), (-0.17, "V", "p_jen.mp4@0", 50, "caplow"), (-0.20, "V", "p_dav.mp4@0", 50, "caplow"),
            (-0.93, "V", "tram.mp4@0", 50, "flag:au@Australia"), (-1.50, "V", "clip_abc.mp4@0", 50, "nocap"), (1, "V", "vcall.mp4@0", 50, "")]),          # web.mp4 (Windows taskbar in frame) dropped
    ("h2", [(-0.15, "V", "p_nai.mp4@0", 50, "hit caplow"), (-0.15, "V", "awards.mp4@1.0", 50, ""), (-0.15, "V", "train.mp4@2.0", 50, ""), (-0.15, "V", "fit.mp4@4.5", 50, ""),          # UPDATE 2: 4 portraits of the subject on "A mother"
            (-0.62, "V", "som.mp4@0", 50, "flag:so@Somalia"), (1, "V", "p_fei.mp4@0", 50, "hit caplow")]),
    ("n1", [(-0.80, "V", "train.mp4@0", 50, ""), (-0.64, "P", "paper.jpg", 50, "wcard:#FACC27:nine_years"), (1, "V", "selfie.mp4@0", 50, "caplow")]),
    ("n2", [(-0.58, "V", "mog.mp4@0", 50, ""), (-1.20, "V", "sad.mp4@0", 50, "caplow"), (1, "V", "mog2.mp4@0", 50, "")]),
    ("n3", [(-0.84, "P", "paper.jpg", 50, "wcard:#FACC27:Before_they_met"), (-1.10, "V", "sofa.mp4@0", 50, ""), (-0.61, "V", "p_kar.mp4@0.6", 50, "caplow"),
            (-0.63, "V", "p_jen.mp4@1.4", 50, "caplow"), (-0.88, "V", "vcall2.mp4@1.2", 50, ""), (1, "V", "p_lyn.mp4@0", 50, "caplow")]),
    # frel: the bite file opened on 2 frames of ABC's previous close-up (source cut at 0.067). Glitch hunt 2026-12-06: the p_lyn cover put the
    # FEISAL chip on Lyn's face for 4 frames -> src/b_frel_0.mp4 now holds its first clean frame over those 2 (original in src/_orig/), bite from 0;
    # photo.mp4 (two faces filling the frame under the caption) -> the friends on the sofa
    ("frel", [(-2.45, "V", "b_frel_0.mp4@0", 50, ""), (-1.95, "V", "sofa.mp4@3.0", 50, ""), (1, "V", "b_frel_0.mp4@4.4", 50, "")]),
    # arr.mp4 0.3-0.7 s is a dark foreground pass (luma 23) -> the clean tail from 1.85 s; welcome = the signs, so the caption goes low
    # glitch hunt 2026-12-06: arr's first frame (1.86 after the snap) still had the dark pass leaving the left edge -> in at 1.95, shot 0.46 s (on "met")
    ("n4", [(-1.38, "P", "paper.jpg", 50, "wcard:#FACC27:In_June_2025"), (-1.20, "V", "plane.mp4@1.0", 50, ""), (-0.42, "V", "arr.mp4@1.95", 50, "caplow"),
            (1, "V", "welcome.mp4@0", 50, "caplow")]),
    ("dave", [(-2.40, "V", "b_dave_0.mp4@0", 50, ""), (-2.00, "V", "welcome.mp4@2.0", 50, "caplow"), (1, "V", "b_dave_0.mp4@4.40", 50, "")]),
    # glitch hunt 2026-12-06: atmb.mp4 is clean only 0.00-0.20 s (blurred passes 0.23-1.65 and 1.67-2.1, measured frame by frame) -> atmc.mp4,
    # its clean first frame with a slow push-in, runs on into the atm bite and hides the bite's first 0.63 s (a stranger at the ATM under NAIMA's chip)
    ("n5", [(-1.42, "P", "paper.jpg", 50, "wcard:#FACC27:a_year_of_firsts"), (-1.62, "V", "bed.mp4@0", 50, ""), (-1.45, "V", "houses.mp4@0", 50, ""),
            (1, "V", "atmc.mp4@0", 50, "")]),          # houses ends 0.33 s after the "ATM" onset so SNAPCUTS leaves this cut (and the in-point) alone
    ("atm", [(-0.78, "V", "atmc.mp4@0.90", 50, ""), (1, "V", "b_atm_0.mp4@0.78", 50, "")]),          # her face from "is" (bite source cut at 0.63)
    ("n6", [(-0.68, "V", "prosth.mp4@0", 50, ""), (-0.98, "V", "fit.mp4@0", 50, ""), (-1.34, "V", "hosp.mp4@0", 50, "caplow"), (1, "V", "fit.mp4@3.5", 50, "")]),
    # n7: the "Jewish New Year" card sat over "apples and honey" and that caption never showed -> the card starts on "At" and ends before "apples"
    ("n7", [(-0.78, "P", "paper.jpg", 50, "wcard:#FACC27:In_Ramadan"), (-0.76, "V", "eid2.mp4@0", 50, ""), (-0.62, "V", "eid.mp4@0", 50, ""),
            (-1.58, "P", "paper.jpg", 50, "wcard:#FACC27:At_Jewish_New_Year"), (-1.25, "V", "honey.mp4@0", 50, ""), (1, "V", "hugk.mp4@2.9", 50, "")]),
    # glitch hunt 2026-12-06: hugk 0.7-1.1 s is a blurred pass -> aunts from 1.2; the bite ran 0.37 s past ABC's cut (66.93) into a blurred hand
    # -> his face ends 66.65 (after "empty."), the tail is his hug (hugm 1.1-1.75)
    ("fturn", [(-2.10, "V", "b_fturn_0.mp4@0", 50, ""), (-1.30, "V", "hugk.mp4@1.2", 50, ""), (-1.00, "V", "hugm.mp4@0", 50, ""),
               (-1.50, "V", "lyn2.mp4@0", 50, "caplow"), (-3.55, "V", "b_fturn_0.mp4@5.90", 50, ""), (1, "V", "hugm.mp4@1.1", 50, "")]),
    ("n8", [(-0.36, "P", "paper.jpg", 50, "wcard:#FACC27:Now"), (-0.16, "V", "p_nic.mp4@0.5", 50, "caplow"), (-0.16, "V", "p_lyn.mp4@0.5", 50, "caplow"),          # "the group": the hook's six again
            (-0.16, "V", "p_dan.mp4@0.5", 50, "caplow"), (-0.16, "V", "p_kar.mp4@1.0", 50, "caplow"), (-0.16, "V", "p_jen.mp4@1.0", 50, "caplow"),
            (-0.18, "V", "p_dav.mp4@0.3", 50, "caplow"), (-1.78, "V", "clip_next.mp4@0", 50, "nocap"), (1, "V", "awards.mp4@0", 50, "")]),
    # e3: 6 s on one shot -> her on camera first and last, a cutaway over "we are the same."
    # glitch hunt 2026-12-06: fturn now uses hugk 1.2-2.5, so "we are the same" gets Naima and Nicole face to face (eid 3.5-4.74) instead of the same hug again
    ("e3", [(-2.46, "V", "b_e3_0.mp4@0", 50, ""), (-1.24, "V", "eid.mp4@3.5", 50, ""), (1, "V", "b_e3_0.mp4@3.70", 50, "")]),
    ("end", [(1, "V", "group.mp4@0", 50, "")]),          # the hook's group again
]
MUSIC_CUES = [("thin", "n1", "n2.slot"), ("level", "n2", -10), ("gap", "n3", 0.4),
              ("return", "n3", -2), ("level", "frel", -3), ("level", "n4", -3), ("level", "dave", -3), ("level", "n5", -5),
              ("level", "atm", -3), ("level", "n6", -2), ("level", "fturn", -4), ("level", "n8", -2), ("level", "e3", -3),
              ("cut", "e3.end")]
MUSIC_AUTO = False          # UPDATE 2 / FOUNDED: hits only on person intros, dates and the end (IMPACTS), not under every card
GEO = {}
