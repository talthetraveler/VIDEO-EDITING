# SHOAH TESTIMONIES - "The Story You Never Knew" (Tal's series): Spielberg's Shoah Foundation and the survivors you can still talk to.
# AI story V1, 2026-12-06. Built to system/projects/ai-story-kit/BUILD-BRIEF-2026-12-05.md incl. UPDATE 1-3 (FOUNDED look: rolefont
# captions, SA yellow cards, GRADE, IMPACTS, SNAPCUTS, 45-60 cuts/min, glitch gate). Facts + sources: script.md (this folder).
# Footage + research: C:/Users/taldo/claude-work/shoah-testimonies/ (clips/ = Dailymotion downloads, tx/ = Groq word timings,
# sheets/ + st*/ = contact sheets used to pick every range and crop). YouTube is blocked, so everything is from Dailymotion news uploads.
# Tone: warm, memory, teaching against hate. NO camp imagery, no Schindler's List film clips, no politics. Hook line is Tal's.
# RIGHTS: news/press material (Mashable, i24NEWS, AFP, Fast Company, IBTimes, National World/Sheffield DocFest, ODN/UN, Celebrity Wire),
# credited on every shot, NOT cleared. Photos: Wikimedia Commons (CC BY-SA).
C_ = "C:/Users/taldo/claude-work/shoah-testimonies/clips/"
MSH = C_ + "x73zoox.mp4"      # Mashable 2019 "converse with Holocaust survivors" 1920x1080 29.97: 'Mashable' bug top right (x>1770, y<75),
                              # 'USC SHOAH FOUNDATION' label top left (x<480, y<100) on B-roll, burned subtitles at y ~930-975
I24 = C_ + "x6h1bk9.mp4"      # i24NEWS 2018 "Holocaust holograms keep stories alive" (Illinois Holocaust Museum, Skokie) 1920x1080, banner y>845
AFP = C_ + "x66qp80.mp4"      # AFP 2017 "Des survivants de l'Holocauste pour l'eternite en hologrammes" 1280x720, French subtitles y>605
FCO = C_ + "x69hphp.mp4"      # Fast Company 2017 "speak with Holocaust survivors face-to-face" 1920x1080, FC logo bottom left
IBT = C_ + "x60rog4.mp4"      # IBTimes 2017, Museum of Jewish Heritage NYC installation 1280x720 (burned text on most shots)
SHF = C_ + "x7dck1p.mp4"      # National World 2019, Pinchas Gutter at Sheffield DocFest 640x360
UN = C_ + "x1ahu1i.mp4"       # ODN 2014: Spielberg at the UN Holocaust remembrance 1280x720
GALA = C_ + "x1u69uj.mp4"     # Celebrity Wire 2014: USC Shoah Foundation gala, Spielberg at the podium 1280x720
def M(x, y=20): return f"crop=478:850:{x}:{y}"          # Mashable 9:16 window above the burned subtitles (2-line subtitles start at y 880)
def MT(x): return f"crop=427:760:{x}:110"               # Mashable window under the top-left label / top-right bug
def I(x): return f"crop=472:840:{x}:0"                  # i24 window above the banner
def A(x): return f"crop=316:560:{x}:0"                  # AFP window above the subtitles + name super
def F(x): return f"crop=540:960:{x}:0"                  # Fast Company window above the FC logo
def B(x): return f"crop=405:720:{x}:0"                  # 720p 9:16
def SH(x): return f"crop=202:360:{x}:0"                 # Sheffield 360p 9:16
PREP_VF = "scale=-2:1280:flags=lanczos,setsar=1"
LOOK = "deploy"
NO_GLOW = True
GOLD = "#FACC27"          # UPDATE 2: Social Accords yellow cards stay yellow (the engine maps #FACC27 to GOLD)
CAPLOOK = "rolefont"      # UPDATE 2: FOUNDED's caption line
CAPBLUR = False           # FOUNDED: each word hard on its onset
GRADE = True
IMPACTS = True
SNAPCUTS = True
PACE = (45, 60)
VOICE = "JBFqnCBsd6RMkjVDRZzb"      # George
SPEED = 1.1
L = [("h1", "What if, 100 years from now, you could still have a conversation with a Holocaust survivor?"),
     ("h2", "This is not a video call. Every answer is his own, recorded years ago."),
     ("h3", "And it started with Steven Spielberg."),
     ("n1", "In 1993, while he filmed Schindler's List in Poland, Holocaust survivors came to the set to tell him their stories."),
     ("n2", "So in 1994, he started a foundation to film them. Nearly fifty-two thousand testimonies, in fifty-six countries and thirty-two languages."),
     ("n4", "But a video can't hear your question."),
     ("n5", "So the foundation brought survivors back, into a dome of cameras and lights, for five days."),
     ("n6", "Survivor Pinkas Gutter lost his parents and his twin sister in the Holocaust. He answered about a thousand questions."),
     ("n7", "Today, in museums around the world, you ask out loud, and the software finds his real answer."),
     ("n9", "100 years from now, a child will ask him a question. And Pinchas will still answer.")]
# Bites: (source, [sound ranges], (picture range), crop). Edges from Groq word times (tx/*.json) + a 20 ms RMS read (rms.py), each cut
# re-transcribed on its own to prove no clipped word (chk/). Source cuts from cuts.py (frame diff) are noted per bite.
ON = {"c0": (MSH, [(6.36, 8.20)], (6.36, 8.45), M(707)),          # Pinchas (his DiT recording): "I believe you have some questions for me." (next: a question at 8.70; Mashable cut 8.48)
      "sp": (UN, [(68.40, 74.10), (76.76, 79.86)], (68.40, 80.85), "crop=360:640:460:0"),          # Spielberg, UN 2014: "Survivors and witnesses often say that their dearest hope, ... to be heard, and to be believed, and to be understood." ("the hope that helped keep them alive, was" cut out: pause 73.9-75.1; next word "So" 79.98). Source cut close -> wide at 69.28
      "q1": (MSH, [(105.78, 107.00)], (105.78, 107.40), "crop=495:880:1080:20"),          # Stephen Smith (USC SF) asks Pinchas's recording: "How did you survive?" (shot 105.47-107.8, then a fade to black)
      "c1": (MSH, [(119.16, 121.80)], (119.16, 121.95), M(707)),          # Pinchas: "It was all done purely by instinct." (shot 109.47-122.02)
      "pg": (MSH, [(179.30, 188.05)], (179.30, 188.60), M(707))}          # Pinchas: "I can't forgive, I can't forget, but I'm not a person who can ever hate anything." (next "because" 188.08; picture 179.30-180.51 is a camp photo -> B-roll over it; Pinchas shot 180.51-188.72)
BITELANG = {}
CLIPS = {
    # --- hook: people talking to recorded survivors ---
    "y_pin": (IBT, 0.15, 3.75, 1.0, B(700)),          # NYC: a visitor faces life-size Pinchas (no burned text in 0-3.84)
    "f_man": (FCO, 7.80, 10.20, 1.0, F(440)),         # Fast Company editor asks at the mic
    "f_fritz": (FCO, 18.20, 21.60, 1.0, F(900)),      # Fritzie Fritzshall's recording answers
    "i_holo": (I24, 64.50, 69.50, 1.0, I(820)),       # Illinois: a survivor's recording on the holographic stage
    "s_blue": (SHF, 4.60, 9.80, 1.0, SH(200)),        # Sheffield DocFest 2019: visitors with Pinchas
    "m_gscr": (MSH, 154.25, 156.10, 1.0, MT(300)),     # Pinchas on a screen, a girl watching
    "m_smith": (MSH, 8.60, 10.40, 1.0, M(1117, 20)),  # Pinchas's screen (Stephen Smith beside it)
    "m_dome2": (MSH, 68.95, 70.25, 1.0, MT(330)),     # a survivor inside the dome of cameras
    "m_dome": (MSH, 44.72, 46.95, 1.0, M(620)),       # the green dome
    "m_rig": (MSH, 122.07, 126.38, 1.0, M(760)),      # cameras, a monitor, a survivor in the dome
    # --- Spielberg portraits ---
    "i_spiel": (I24, 128.10, 129.40, 1.0, I(800)),    # Spielberg (AFI photo, in the i24 report)
    "g_spiel": (GALA, 8.60, 9.50, 1.0, B(330)),       # Spielberg at the USC Shoah Foundation podium, 2014 gala
    "u_close": (UN, 47.00, 60.00, 1.0, B(380)),       # Spielberg at the UN, 2014 (close-up)
    # --- the archive ---
    "a_aaron": (AFP, 17.00, 22.00, 1.0, "crop=276:490:737:0"),      # survivor Aaron Elster (his recording beside him, out of frame), Illinois
    "a_sam": (AFP, 67.00, 71.00, 1.0, "crop=276:490:702:0"),        # survivor Sam Harris, Illinois
    "m_tv": (MSH, 32.88, 34.35, 1.0, "crop=320:569:1190:110"),       # testimonies on monitors
    "m_four": (MSH, 34.45, 35.52, 1.0, MT(1100)),     # four testimonies
    "m_grid": (MSH, 35.62, 36.80, 1.0, M(700)),       # a grid of testimonies
    "m_wall": (MSH, 23.20, 24.90, 1.0, "crop=427:760:1250:110"),          # the wall of survivors' faces ("Every survivor has a story to tell")
    # --- the dome + the survivors who came back ---
    "m_trio": (MSH, 284.50, 289.50, 1.0, M(707)),     # three recorded survivors side by side
    "m_dome3": (MSH, 204.05, 206.90, 1.0, M(560)),    # the dome at night
    "m_studio": (MSH, 48.90, 52.70, 1.0, M(707)),     # the studio
    "m_eva": (MSH, 126.48, 129.58, 1.0, M(560)),      # a survivor in the green screen with a producer
    # --- Pinchas ---
    "s_pclose": (SHF, 0.30, 4.40, 1.0, SH(219)),      # Pinchas close (Sheffield)
    "p_med": (MSH, 6.36, 8.45, 1.0, M(707)),          # Pinchas, the hook shot (ending)
    # --- today, in museums ---
    "a_ext": (AFP, 2.20, 4.90, 1.0, "crop=1060:596:0:0"),          # Illinois Holocaust Museum, Skokie (building sign)
    "i_aud": (I24, 73.00, 75.90, 1.0, I(700)),        # the audience in the holographic theater
    "y_gal": (IBT, 23.20, 26.30, 1.0, B(250)),        # visitors in the New York gallery
    "m_mic": (MSH, 78.62, 81.40, 1.0, M(820)),        # a boy asks into the microphone
    "m_boy": (MSH, 56.77, 59.15, 1.0, M(660)),       # a boy at the microphone
    "m_tech": (MSH, 213.05, 215.30, 1.0, M(900)),     # the software team
    "m_crowd": (MSH, 278.65, 281.28, 1.0, M(707)),    # an audience watching Pinchas on a screen
    "m_listen": (MSH, 220.57, 223.08, 1.0, M(780)),   # two young women listening
    "m_kids3": (MSH, 133.72, 136.32, 1.0, M(500)),    # a survivor with children
    "m_teens": (MSH, 147.26, 149.28, 1.0, M(707)),    # teenagers (iWitness)
}
SEQ = [("c0", .15), ("h1", .05), ("h2", .05), ("h3", .10), ("n1", .05), ("n2", .15), ("sp", .15), ("n4", .25), ("n5", .05),
       ("n6", .10), ("n7", .10), ("q1", .10), ("c1", .12), ("pg", .25), ("n9", .15)]
WHO = {"c0": "PINCHAS GUTTER &middot; SURVIVOR", "sp": "STEVEN SPIELBERG &middot; UN, 2014", "q1": "USC SHOAH FOUNDATION"}
TEXT = {
    "c0": "I believe | you have some questions | for me.",
    "h1": "What if, | 100 years from now, | you could still | have a conversation | with a Holocaust survivor?",
    "h2": "This is not | a video call. | Every answer | is his own, | recorded years ago.",
    "h3": "And it started | with Steven Spielberg.",
    "n1": "In 1993, | while he filmed | Schindler&rsquo;s List | in Poland, | Holocaust survivors | came to the set | to tell him | their stories.",
    "n2": "So in 1994, | he started a foundation | to film them. | Nearly 52,000 | testimonies, | in 56 countries | and 32 languages.",
    "sp": "Survivors and witnesses | often say | that their dearest hope&hellip; | to be heard, | and to be believed, | and to be understood.",
    "n4": "But a video | can&rsquo;t hear | your question.",
    "n5": "So the foundation | brought survivors back, | into a dome | of cameras and lights, | for five days.",
    "n6": "Survivor | Pinchas Gutter | lost his parents | and his twin sister | in the Holocaust. | He answered | about a thousand | questions.",
    "n7": "Today, | in museums | around the world, | you ask out loud, | and the software | finds his | real answer.",
    "q1": "How did you | survive?",
    "c1": "It was all done | purely by instinct.",
    "pg": "I can&rsquo;t forgive, | I can&rsquo;t forget, | but I&rsquo;m not a person | who can ever | hate anything.",
    "n9": "100 years from now, | a child will ask him | a question. | And Pinchas | will still answer.",
}
CREDIT = {"X": "", "V": ""}
MS_, I2_, AF_, FC_, IB_, SF_ = "MASHABLE / USC SHOAH FOUNDATION", "i24NEWS, 2018", "AFP, 2017", "FAST COMPANY, 2017", "IBTIMES, 2017", "SHEFFIELD DOCFEST 2019 / NATIONAL WORLD"
BITECREDIT = {"c0": MS_, "sp": "ODN / UNITED NATIONS, 2014", "q1": MS_, "c1": MS_, "pg": MS_}
PC = {"paper.jpg": "", "pinchas_syn.jpg": "PHOTO: YOSSI ZELIGER / CC BY-SA 3.0", "spielberg_gpo.jpg": "PHOTO: AVI OHAYON / GPO, 1994"}
for c_ in CLIPS:
    PC[f"{c_}.mp4@0"] = {"MSH": MS_, "I24": I2_, "AFP": AF_, "FCO": FC_, "IBT": IB_, "SHF": SF_, "UN": "ODN / UNITED NATIONS, 2014",
                         "GALA": "CELEBRITY WIRE, 2014"}[next(k for k, v in [("MSH", MSH), ("I24", I24), ("AFP", AFP), ("FCO", FCO), ("IBT", IBT), ("SHF", SHF), ("UN", UN), ("GALA", GALA)] if v == CLIPS[c_][0])]
Y_ = "wcard:#FACC27"          # UPDATE 2: Social Accords yellow cards
PLAN = [
    ("c0", [(1, "V", "b_c0_0.mp4@0", 50, "")]),
    ("h1", [(-0.95, "V", "y_pin.mp4@0.3", 50, ""), (-0.75, "V", "f_man.mp4@0.2", 50, "caplow"), (-0.70, "V", "f_fritz.mp4@0.3", 50, "caplow"),
            (-0.85, "V", "i_holo.mp4@0.5", 50, ""), (-0.75, "V", "s_blue.mp4@0.5", 50, ""), (1, "V", "m_gscr.mp4@0", 50, "")]),
    ("h2", [(-1.10, "V", "m_smith.mp4@0", 50, ""), (-0.90, "V", "s_pclose.mp4@2.2", 50, "caplow"), (-0.95, "V", "m_dome2.mp4@0", 50, ""),
            (1, "V", "m_rig.mp4@0.4", 50, "")]),
    ("h3", [(-1.00, "V", "m_trio.mp4@0.1", 50, ""), (-0.22, "P", "spielberg_gpo.jpg", 50, "hit caplow"), (-0.22, "V", "i_spiel.mp4@0.2", 50, "caplow"),
            (-0.22, "V", "g_spiel.mp4@0.1", 50, ""), (1, "V", "u_close.mp4@0.5", 50, "caplow")]),
    ("n1", [(-0.85, "P", "paper.jpg", 50, Y_), (-1.50, "P", "spielberg_gpo.jpg", 50, "caplow"), (-1.20, "V", "u_close.mp4@4.0", 50, "caplow flag:pl@Poland@230,1270"),
            (-1.60, "V", "a_aaron.mp4@0.3", 50, "caplow"), (-1.05, "V", "m_four.mp4@0", 50, ""), (1, "V", "a_sam.mp4@0.2", 50, "caplow")]),
    ("n2", [(-0.75, "P", "paper.jpg", 50, Y_), (-0.70, "V", "g_spiel.mp4@0", 50, ""), (-1.10, "V", "m_tv.mp4@0", 50, "caplow"), (-0.95, "V", "u_close.mp4@8.0", 50, "caplow"),
            (-1.20, "V", "m_grid.mp4@0", 50, "count:cap||0..52,000|_testimonies|2.0"), (-1.65, "V", "m_wall.mp4@0", 50, ""), (1, "P", "paper.jpg", 50, Y_)]),
    ("sp", [(-0.86, "V", "b_sp_0.mp4@0", 50, ""), (-1.30, "V", "m_kids3.mp4@0", 50, ""), (-1.40, "V", "m_trio.mp4@1.5", 50, ""),
            (-1.40, "V", "m_listen.mp4@0", 50, "caplow"), (-1.25, "V", "i_aud.mp4@1.6", 50, ""), (-1.20, "V", "m_teens.mp4@0", 50, ""), (1, "V", "b_sp_0.mp4@10.07", 50, "")]),
    ("n4", [(-1.20, "V", "m_tv.mp4@0.2", 50, "caplow"), (1, "P", "paper.jpg", 50, Y_)]),
    ("n5", [(-1.40, "V", "m_trio.mp4@3.4", 50, ""), (-1.00, "V", "m_dome3.mp4@0", 50, ""), (-0.95, "V", "m_studio.mp4@0.5", 50, ""),
            (-0.90, "V", "m_eva.mp4@0.3", 50, ""), (1, "P", "paper.jpg", 50, Y_)]),
    ("n6", [(-0.40, "V", "s_pclose.mp4@0.5", 50, "hit caplow"), (-0.22, "V", "y_pin.mp4@0.6", 50, ""), (-0.22, "V", "m_smith.mp4@0.6", 50, ""),
            (-0.30, "V", "p_med.mp4@1.2", 50, ""), (-2.20, "P", "pinchas_syn.jpg", 62, "caplow"), (-1.10, "V", "m_dome2.mp4@0.0", 50, ""),
            (1, "V", "m_rig.mp4@1.05", 50, "count:cap||0..1,000|_questions")]),
    ("n7", [(-0.90, "V", "a_ext.mp4@0.3", "strip", ""), (-0.80, "V", "i_aud.mp4@0", 50, ""), (-0.80, "V", "y_gal.mp4@0.3", 50, ""),
            (-1.00, "V", "m_mic.mp4@0", 50, "caplow"), (-0.80, "V", "m_boy.mp4@0.3", 50, "caplow"), (-0.90, "V", "m_tech.mp4@0.2", 50, ""), (1, "V", "m_crowd.mp4@0", 50, "")]),
    ("q1", [(1, "V", "b_q1_0.mp4@0", 50, "")]),
    ("c1", [(1, "V", "b_c1_0.mp4@0", 50, "")]),
    ("pg", [(-1.55, "V", "m_gscr.mp4@0.2", 50, ""), (-1.45, "V", "b_pg_0.mp4@1.55", 50, ""), (-1.00, "V", "m_crowd.mp4@1.0", 50, ""),
            (-1.00, "V", "m_listen.mp4@1.4", 50, "caplow"), (1, "V", "b_pg_0.mp4@5.00", 50, "")]),
    ("n9", [(-1.10, "V", "m_kids3.mp4@1.2", 50, ""), (-1.00, "V", "y_pin.mp4@1.5", 50, ""), (-1.10, "V", "f_fritz.mp4@1.5", 50, "caplow"), (1, "V", "m_gscr.mp4@0.05", 50, "")]),
    ("end", [(1, "V", "p_med.mp4@0.6", 50, "")]),          # the ending reuses the hook's own picture
]
# Sound shape (FOUNDED): full under the hook, boom on Spielberg, thin under the backstory, sub under the counters (MUSIC_AUTO),
# near drop-out under the obstacle ("But a video can't hear your question"), back full on the turn (the dome), low under Pinchas's
# bites, back for the callback, dead stop on the last word.
MUSIC_CUES = [("boom", "h3@Spielberg"), ("thin", "n1", "n2.end"), ("level", "sp", -6), ("gap", "n4", 0.4), ("drop", "n4", "n5"),
              ("return", "n5", -3), ("level", "q1", -6), ("level", "n7", -3), ("level", "n9", -8), ("cut", "n9.end")]
MUSIC_AUTO = True
END_HOLD = 0.6
GEO = {}
