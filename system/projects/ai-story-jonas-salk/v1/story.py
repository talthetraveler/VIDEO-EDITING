# JONAS SALK - "Could you patent the sun?" The Story You Never Knew (series ep.), AI explainer V1, 2026-12-06.
# Built to system/projects/ai-story-kit/BUILD-BRIEF-2026-12-05.md incl. UPDATE, UPDATE 2 (rolefont, SA yellow cards, GRADE, IMPACTS,
# 4 portraits on the name) and UPDATE 3 (series, glitch gate). Fact ledger + every source: script.md (this folder).
# Footage + research: C:/Users/taldo/claude-work/jonas-salk/ (dl/ = archive.org downloads, raw/ = Wikimedia Commons stills, tx/ = transcripts).
# THE BITE: Salk on CBS "See It Now" with Edward R. Murrow (1955), taken from Retro Report's "Could You Patent the Sun?"
# (archive.org youtube-279IFDWbVPc, 854x480). Retro Report cuts his answer in two with his son Peter's commentary between the halves;
# we use both halves in their original order (m1, then m2 after a 0.45 s pause on Salk's own silent close-up from the same tape).
# Everything else is real 1950s film: Castle Films "News Parade of 1955", National Foundation for Infantile Paralysis (March of
# Dimes) films "More Can Be Done", "Unconditional Surrender", "Epidemic's Children", "Remember Me", "The Concept", a 1955 "Quicky
# Quiz" TV short (all Periscope Film uploads on archive.org, burned "PF#" timecode at y ~450-480: every crop stops at y 440), and
# Library of Congress Harris & Ewing photos of the dimes at the White House (public domain). ZERO AI pictures.
S_ = "C:/Users/taldo/claude-work/jonas-salk/dl/"
R = S_ + "retro.mp4"          # Retro Report "Could You Patent the Sun?" (854x480, 29.97); RETROREPORT logo bottom right (x>745, y>435)
CA = S_ + "castle_380.mp4"    # Castle Films "News Parade of the Year 1955" from 6:20 (960x540, 4:3 inside, picture x 120-840)
Q = S_ + "quiz.mov"           # "Quicky Quiz" #4 (c. 1955): Salk at his desk, kids' shots, the POLIO VACCINE VOLUNTEER pin
MO = S_ + "more.mov"          # "More Can Be Done" (NFIP, c. 1954): Salk close-up, iron lungs
U = S_ + "uncond.mov"         # "Unconditional Surrender" (NFIP / March of Dimes, c. 1956): POLIO PIONEER 1954 button, Randy Kerr, braces, Salk injecting, vials, playground
E = S_ + "epid.mov"           # "Epidemic's Children" (NFIP, c. 1949): ambulance, the letter "Polio ..."
RM = S_ + "remember.mov"      # "Remember Me" (March of Dimes, after 1955): pool, marquee "THEATRE CLOSED TO HELP COMBAT POLIO"
K = S_ + "concept.mov"        # "The Concept" (NFIP, c. 1951-52): iron-lung ward
def P9(x, y=0): return f"crop=248:440:{x}:{y}"          # 9:16 out of a Periscope 960x540 frame, above the burned PF# timecode
def R9(x, h=480): return f"crop={round(h * 9 / 16)}:{h}:{x}:0"          # 9:16 out of Retro Report's 854x480 frame
PS = "crop=720:405:120:30"          # 16:9 strip out of a Periscope 4:3 picture (above the timecode)
RS = "crop=752:423:51:6"            # 16:9 strip out of Retro Report's kinescope frame, clear of its logo (x 697-810, y 437-455)
PREP_VF = "scale=-2:1280:flags=lanczos,setsar=1"
LOOK = "deploy"
NO_GLOW = True
GOLD = "#FACC27"          # UPDATE 2: Social Accords yellow cards stay SA yellow
CAPLOOK = "rolefont"      # UPDATE 2 (Tal): FOUNDED's caption line
CAPBLUR = False
GRADE = True
IMPACTS = True
SNAPCUTS = True
PACE = (45, 60)
VOICE = "JBFqnCBsd6RMkjVDRZzb"      # George
SPEED = 1.1
END_HOLD = 0.6
L = [("h1", "This man helped save millions of lives,"),
     ("h2", "but he never patented his most important invention:"),
     ("h3", "the polio vaccine."),
     ("n1", "In 1952, polio struck nearly 58,000 Americans."),
     ("n2", "Over 21,000 were left paralyzed. Some could only breathe inside an iron lung."),
     ("n3", "Beaches and theaters closed. Parents kept their children home."),
     ("n4", "Meet Jonas Salk, born in New York to a Jewish immigrant family."),
     ("n5", "In Pittsburgh, he built a vaccine from killed polio virus."),
     ("n6", "It was paid for by the March of Dimes: millions of Americans mailing in their coins."),
     ("n7", "In 1954, 1.8 million children joined the trial. They were called Polio Pioneers."),
     ("n8", "On April 12, 1955, the results came in: safe, effective, and potent."),
     ("n9", "Then, on CBS, Edward R. Murrow asked him:"),
     ("n10", "By 1957, American cases fell under 6,000."),
     ("n11", "Today, wild polio survives in just two countries."),
     ("n12", "Not bad for an invention that belongs to the people.")]
# Bites (Retro Report time). Edges from a 30 ms RMS read + two Groq passes (tx/r80.json):
#   m1: Murrow's question starts 96.44 (over Peter Salk's last frame - the picture cuts to Murrow at 96.97), Salk's "patent." ends ~101.56,
#       Peter's "If you look..." starts 102.14 -> sound 96.30-101.95. Picture = the full kinescope frame as a 16:9 strip (Murrow close
#       96.97-98.67, two-shot 98.67-100.54, Salk close 100.54-102.44).
#   m2: Peter's "He said," ends 114.23 (floor -45 dB 114.30-114.71), Salk's "Could" starts 114.74, "sun?" ends ~115.60, his laugh/breath
#       to 116.70, silence from 116.84, Peter again 117.26 -> sound 114.55-116.85. Picture = Salk's close-up 113.75-117.29, as a strip too:
#       a 9:16 crop put his mouth at 75% of the height, right under the rolefont low bite slot (1480).
ON = {"m1": (R, [(96.30, 101.95)], (96.30, 102.40), RS),          # MURROW: "Who owns the patent on this vaccine?" SALK: "Well, the people, I would say. There is no patent."
      "m2": (R, [(114.55, 116.85)], (114.55, 117.25), RS)}          # SALK: "Could you patent the sun?"
BITELANG = {}
CLIPS = {
    # --- Retro Report (archive tape inside its own kinescope look) ---
    "r_banner": (R, 2.60, 3.65, 1.0, RS),          # storefront banner VICTORY OVER POLIO
    "r_inject": (R, 6.15, 8.95, 1.0, R9(120)),          # Salk gives a girl the shot
    "r_title": (R, 9.25, 12.95, 1.0, RS),          # newsreel title: NATION-WIDE TESTS PROVE DR. SALK'S VACCINE A SUCCESS (News of the Day)
    "r_lab": (R, 13.20, 17.40, 1.0, R9(400)),          # Salk portrait in the lab
    "r_duo": (R, 19.10, 20.65, 1.0, R9(200)),          # Salk with a colleague, lab coats
    "r_line": (R, 66.75, 67.95, 1.0, R9(290)),          # mothers and children in line, 1955
    "r_boxes": (R, 68.20, 70.95, 1.0, RS),          # vaccine boxes
    "r_girl": (R, 71.20, 73.00, 1.0, R9(330)),          # a girl gets her shot, smiling
    "r_ecu": (R, 73.30, 78.60, 1.0, RS),          # Salk, extreme close-up (strip: as a 9:16 crop every caption sat on his face)
    "r_hl1": (R, 78.85, 79.50, 1.0, RS),          # Detroit Times: OFFICIAL: SERUM OK
    "r_hl2": (R, 79.75, 82.10, 1.0, RS),          # Detroit Times: POLIO TEST 90% EFFECTIVE
    "r_hl3": (R, 85.40, 87.90, 1.0, RS),          # Herald-Express: POLIO SERUM SUCCESS: 80-90 PCT. EFFECTIVE
    "r_murrow": (R, 88.60, 91.80, 1.0, RS),          # Edward R. Murrow at the CBS control desk
    "r_think": (R, 108.15, 110.65, 1.0, RS),          # Salk's silent close-up from the same tape (the pause before "Could you patent the sun?")
    # --- Castle Films, News Parade of 1955 ---
    "c_press": (CA, 25.85, 27.45, 1.0, PS),          # the press room typing the news, 12 April 1955
    "c_cams": (CA, 27.75, 29.15, 1.0, PS),          # newsreel cameras
    "c_salk": (CA, 33.40, 39.00, 1.0, P9(330)),          # Salk speaks, 1955
    "c_line": (CA, 39.35, 41.85, 1.0, P9(330)),          # parents and children line up
    "c_wait": (CA, 42.15, 44.10, 1.0, P9(330)),          # children waiting
    "c_baby": (CA, 44.35, 46.10, 1.0, P9(330)),          # a mother and her baby
    "c_boy": (CA, 56.20, 59.65, 1.0, P9(220)),          # a boy gets his shot
    "c_girl": (CA, 59.95, 62.50, 1.0, P9(300)),          # a girl gets her shot
    # --- Quicky Quiz ---
    "q_salk": (Q, 16.55, 19.70, 1.0, P9(310)),          # Salk at his desk
    "q_duo": (Q, 19.95, 22.80, 1.0, P9(330)),          # Salk with a colleague
    "q_boy": (Q, 26.95, 31.85, 1.0, P9(330)),          # a boy's shot
    "q_pin": (Q, 32.10, 34.00, 1.0, PS),          # POLIO VACCINE VOLUNTEER pin
    "q_girl": (Q, 34.25, 36.45, 1.0, P9(330)),          # a girl's shot
    # --- More Can Be Done ---
    "m_salk": (MO, 50.80, 57.00, 1.0, P9(356)),          # Salk close-up
    "m_girl": (MO, 62.60, 70.90, 1.0, P9(330)),          # a girl smiling at her shot
    "m_lung1": (MO, 124.50, 128.70, 1.0, P9(250)),          # a nurse at an iron lung, the patient's head outside
    "m_lung2": (MO, 198.30, 200.55, 1.0, P9(330)),          # nurse at the iron lung
    "m_lung3": (MO, 200.85, 203.00, 1.0, P9(330)),          # a boy in an iron lung, mirror above his face
    "m_lung4": (MO, 363.40, 365.85, 1.0, P9(520)),          # a mother with her child in an iron lung
    "m_crutch": (MO, 438.50, 444.50, 1.0, P9(330)),          # a boy on crutches
    # --- Unconditional Surrender ---
    "u_pin": (U, 79.10, 80.80, 1.0, PS),          # the POLIO PIONEER 1954 button
    "u_kerr": (U, 84.70, 90.20, 1.0, P9(330)),          # Randy Kerr gets the first shot of the 1954 trial
    "u_kerrface": (U, 90.60, 92.90, 1.0, P9(356)),          # Randy Kerr smiling
    "u_braces": (U, 108.50, 119.50, 1.0, P9(330)),          # empty leg braces and wheelchairs
    "u_salkinj": (U, 125.80, 134.80, 1.0, P9(300)),          # Salk injecting children
    "u_bottle": (U, 819.20, 820.90, 1.0, P9(341)),          # a vial: POLIOMYELITIS VACCINE
    "u_bottles": (U, 822.10, 825.20, 1.0, PS),          # a row of vials
    "u_merry": (U, 829.10, 831.90, 1.0, P9(330)),          # children on a merry-go-round
    "u_slide": (U, 835.10, 836.70, 1.0, P9(330)),          # a girl on the playground, sky behind
    "u_ball": (U, 845.20, 850.00, 1.0, P9(330)),          # children playing ball
    "u_laugh": (U, 850.60, 853.30, 1.0, P9(330)),          # a boy laughing
    # --- Epidemic's Children / Remember Me / The Concept ---
    "e_amb": (E, 73.80, 76.40, 1.0, P9(370)),          # a child carried on a stretcher from an ambulance
    "e_env": (E, 582.50, 592.90, 1.0, P9(330)),          # a letter addressed "Polio ..." (the mail-in appeal)
    "rm_pool": (RM, 108.10, 110.95, 1.0, P9(330)),          # an empty pool
    "rm_pool2": (RM, 111.20, 114.40, 1.0, P9(330)),
    "rm_sign": (RM, 114.65, 117.05, 1.0, PS),          # sign: BEACHES TEMPORARILY CLOSED
    "rm_swing": (RM, 130.00, 135.00, 1.0, P9(330)),          # empty playground
    "rm_marq": (RM, 141.00, 143.60, 1.0, PS),          # THEATRE CLOSED TO HELP COMBAT POLIO
    "k_ward": (K, 486.00, 489.50, 1.0, PS),          # an iron-lung ward
    "k_salk": (K, 504.50, 514.20, 1.0, P9(330)),          # Salk (The Concept)
}
SEQ = [("h1", .03), ("h2", .03), ("h3", .20), ("n1", .08), ("n2", .10), ("n3", .15), ("n4", .08), ("n5", .08), ("n6", .10), ("n7", .10),
       ("n8", .15), ("n9", .10), ("m1", .45), ("m2", .25), ("n10", .08), ("n11", .08), ("n12", .05)]
WHO = {"m1": "SEE IT NOW &middot; CBS, 1955", "m2": "DR. JONAS SALK"}          # m1 holds Murrow AND Salk: a neutral chip
TEXT = {
    "h1": "This man | helped save | *millions of lives,",
    "h2": "but he never | *patented | his most important | invention:",
    "h3": "the *polio vaccine.",
    "n1": "In 1952, | polio struck | nearly 58,000 | *Americans.",
    "n2": "Over 21,000 | were left | *paralyzed. | Some could only | breathe inside | an *iron lung.",
    "n3": "Beaches and theaters | *closed. | Parents kept | their children | *home.",
    "n4": "Meet | *Jonas Salk, | born in New York | to a Jewish | immigrant *family.",
    "n5": "In Pittsburgh, | he built | a vaccine | from killed | *polio virus.",
    "n6": "It was paid for | by the | *March of Dimes: | millions of Americans | mailing in | their *coins.",
    "n7": "In 1954, | 1.8 million | *children | joined the trial. | They were called | *Polio Pioneers.",
    "n8": "On April 12, | 1955, | the results | came in: | *safe, effective, | and *potent.",
    "n9": "Then, on CBS, | *Edward R. Murrow | asked him:",
    "m1": "Who owns | the patent | on this vaccine? | Well, | the people, | I would say. | There is | no *patent.",
    "m2": "Could you | patent | the *sun?",
    "n10": "By 1957, | American cases | fell under | *6,000.",
    "n11": "Today, | wild polio | survives | in just | two countries.",
    "n12": "Not bad | for an invention | that belongs | to the *people.",
}
RR, CF, QQ, NF = "ARCHIVE &middot; VIA RETRO REPORT", "CASTLE FILMS, 1955", "QUICKY QUIZ, c. 1955", "MARCH OF DIMES FILM"
LC = "HARRIS &amp; EWING &middot; LIBRARY OF CONGRESS"
CREDIT = {"X": "", "V": ""}
BITECREDIT = {"m1": "SEE IT NOW, CBS 1955 &middot; VIA RETRO REPORT", "m2": "SEE IT NOW, CBS 1955 &middot; VIA RETRO REPORT"}
PC = {"paper.jpg": "", "dimes1.jpg": LC + ", 1939", "dimes2.jpg": LC + ", 1938", "dimes3.jpg": LC + ", 1939", "dimes4.jpg": LC + ", 1938",
      "salk_candid.jpg": "DR. JONAS SALK, 1959 &middot; SAS", "salk_1988.jpg": "DR. JONAS SALK, 1988 &middot; CDC"}
for c_ in CLIPS:
    PC[f"{c_}.mp4@0"] = RR if c_.startswith("r_") else CF if c_.startswith("c_") else QQ if c_.startswith("q_") else NF
Y = "wcard:#FACC27"          # UPDATE 2: Social Accords yellow cards (no text: the running caption carries on, dark, at 2x)
# Shares: negative = seconds (cuts placed just before the word onsets in words.json); SNAPCUTS then lands them on the onsets.
# Strips (16:9 on black: headlines, the TV tape, wide scenes) all carry "caplow" so the caption sits UNDER the strip, never on its text.
PLAN = [
    ("h1", [(-0.26, "V", "r_lab.mp4@0.4", 50, "hit caplow"), (-0.26, "V", "c_salk.mp4@2.0", 50, "caplow"),          # "This man": two portraits
            (-0.50, "V", "c_boy.mp4@0.3", 50, "caplow"), (1, "V", "u_merry.mp4@0.3", 50, "")]),          # "helped save" a boy's shot / "millions of lives" children at play
    ("h2", [(-0.94, "V", "r_ecu.mp4@1.0", "strip", "caplow"), (-1.00, "V", "u_salkinj.mp4@0.5", 50, ""), (1, "V", "r_duo.mp4@0.1", 50, "caplow")]),
    ("h3", [(-1.00, "V", "u_bottle.mp4@0", 50, "caplow"), (1, "V", "r_girl.mp4@0.2", 50, "caplow")]),          # the vial POLIOMYELITIS VACCINE, a girl's shot
    ("n1", [(-1.16, "P", "paper.jpg", 50, Y), (-0.68, "V", "e_amb.mp4@0.1", 50, "caplow"),
            (-1.04, "V", "c_wait.mp4@0", 50, "caplow count:cap||0..58,000"), (1, "V", "c_line.mp4@1.25", 50, "caplow flag:us@Americans")]),          # c_wait is only 1.93 s (overrun fix)
    ("n2", [(-1.40, "V", "u_braces.mp4@0.2", 50, "count:cap||0..21,000"), (-0.78, "V", "m_crutch.mp4@0.5", 50, "caplow"),
            (-1.12, "V", "m_lung1.mp4@0.3", 50, "caplow"), (-0.90, "V", "k_ward.mp4@0.5", "strip", "caplow"), (1, "V", "m_lung4.mp4@0.3", 50, "")]),
    ("n3", [(1, "V", "rm_sign.mp4@0.3", "strip", "caplow"), (1, "V", "rm_marq.mp4@0.3", "strip", "caplow"), (1, "V", "rm_pool2.mp4@0.5", 50, ""),
            (1, "V", "rm_swing.mp4@1.0", 50, "")]),          # GLITCH GATE: c_baby dropped (the caption sat on the baby's face)
    ("n4", [(-0.27, "V", "q_salk.mp4@0.4", 50, "hit caplow"), (-0.27, "V", "c_salk.mp4@0.6", 50, "caplow"), (-0.27, "P", "salk_1988.jpg", 45, "caplow"),
            (-0.29, "P", "salk_candid.jpg", 50, "caplow"),          # UPDATE 2: 4 portraits of the subject on the name
            (-0.86, "V", "q_duo.mp4@0.4", 50, "caplow"), (1, "P", "paper.jpg", 50, Y)]),          # GLITCH GATE: the card starts ON "to" (it overlapped "to a Jewish" by 0.08 s)
    ("n5", [(-0.64, "V", "q_duo.mp4@1.5", 50, "caplow"), (-0.56, "V", "r_duo.mp4@0.6", 50, "caplow"), (-0.64, "V", "q_salk.mp4@1.5", 50, "caplow"),
            (1, "V", "u_bottles.mp4@0.2", "strip", "caplow")]),
    ("n6", [(-0.88, "V", "e_env.mp4@4.0", 50, "nocap"), (-1.04, "P", "dimes2.jpg", 50, ""), (-1.06, "P", "dimes3.jpg", 65, ""),
            (-0.80, "P", "dimes1.jpg", 35, ""), (1, "P", "dimes4.jpg", 22, "")]),
    ("n7", [(-1.16, "P", "paper.jpg", 50, Y), (-1.20, "V", "c_line.mp4@0", 50, "count:cap||0..1.8|_million"),
            (-1.18, "V", "u_kerr.mp4@1.70", 50, "caplow"),          # GLITCH GATE: the source has damaged white/negative frames at file 0.60, 1.17-1.20, 1.57 and a jump at 3.17: clean 1.63-3.13 only
            (-0.50, "V", "q_pin.mp4@0.1", "strip", "caplow"), (-1.00, "V", "u_pin.mp4@0", "strip", "caplow"),
            (1, "V", "q_boy.mp4@2.0", 50, "caplow")]),          # GLITCH GATE: Randy Kerr's face (u_kerrface) filled the frame under the caption
    ("n8", [(-0.84, "P", "paper.jpg", 50, Y), (-1.08, "V", "c_press.mp4@0.2", "strip", "caplow"), (-0.72, "V", "c_cams.mp4@0.2", "strip", "caplow"),
            (-0.66, "V", "r_hl1.mp4@0", "strip", "caplow"), (-1.00, "V", "r_hl2.mp4@0.3", "strip", "caplow"), (1, "V", "r_hl3.mp4@0.3", "strip", "caplow")]),
    ("n9", [(-1.20, "V", "r_title.mp4@0.5", "strip", "caplow"), (1, "V", "r_murrow.mp4@0.2", "strip", "hit caplow")]),
    # m1: Murrow's voice starts over the CBS desk (the bite file's first 0.67 s is Peter Salk in colour), then ONE shot of the tape from
    # "this" to "patent." (its own camera cuts at file 2.37 Murrow -> two-shot and 4.23 -> Salk: cutting there would snap onto a word and
    # flash the other angle). The 0.45 s pause: Salk's still close-up (r_ecu). m2: his answer, the real tape.
    ("m1", [(-0.92, "V", "r_murrow.mp4@2.26", "strip", "caplow"), (-4.73, "V", "b_m1_0.mp4@0.92", "strip", ""), (1, "V", "r_ecu.mp4@3.0", "strip", "caplow")]),
    ("m2", [(1, "V", "b_m2_0.mp4@0", "strip", "")]),
    ("n10", [(-1.26, "P", "paper.jpg", 50, Y), (-0.84, "V", "c_boy.mp4@2.0", 50, "caplow"),
             (-1.00, "V", "r_banner.mp4@0", "strip", "caplow count:cap||58,000..6,000||1.95"), (1, "V", "u_ball.mp4@0.5", 50, "")]),
    ("n11", [(-0.58, "P", "paper.jpg", 50, Y), (-1.02, "V", "u_merry.mp4@1.5", 50, ""), (1, "V", "u_ball.mp4@2.5", 50, "")]),
    ("n12", [(-0.72, "V", "u_salkinj.mp4@3.0", 50, ""), (-0.86, "V", "r_girl.mp4@0.9", 50, "caplow"), (1, "V", "r_lab.mp4@2.0", 50, "caplow")]),          # the ending reuses the hook's pictures
    ("end", [(1, "V", "r_lab.mp4@3.2", 50, "")]),
]
# Sound shape (UPDATE: FOUNDED): full under the hook, thinned under the epidemic, a boom on the name, building through the trial,
# a riser into "safe, effective, and potent", the music CUT before Murrow so the question and Salk's answer play dry, back for the
# payoff, dead stop on the last word.
MUSIC_CUES = [("thin", "n1", "n3.end"), ("boom", "n4@Jonas"), ("level", "n4", -4), ("level", "n7", -2), ("riser", "n8@safe", 1.2),
              ("return", "n8@safe", 2), ("cut", "n9.end"), ("return", "n10", -1), ("cut", "n12.end")]
MUSIC_AUTO = True
GEO = {}
