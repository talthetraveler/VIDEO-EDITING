# The Abu Hatzira name: a Jewish rabbinic family in Israel and a Muslim fishing family in Gaza. V1, 2026-12-04.
# REAL-IMAGE STORY (format B), template ai-story-yossi-uzan/v1 ("like Yossi Uzan", LESSONS 2026-12-04). HUMANITY WITHOUT BORDERS.
# Facts + sources + what is family legend: script.md. Footage NOT cleared, credited on screen. No AI shots (every beat has a real picture).
#   BH = BHQkCGxwxTA  Palestine TV "Ahl al-Hara": the Abu Hasira neighbourhood in Gaza (pre-2023). The elder is the family's mukhtar,
#                     "Abu Talal" (lower third), who says "my name is Eid" at 12:30 = Eid Abu Hasira, AFP's interviewee (Oct 2021).
#   GZ = zOzvZWshqf4  Rabbi Ilan Gozal (Ashdod) tells how the Baba Chaki met a Muslim "Yaakov Abu Hatzira" in Gaza (Hebrew).
#   DI = 7WCriMFppc8  Diarna Insights No. 4, the tomb of Rabbi Yaakov Abuhatzeira in Damanhour (photos: Mariella Furrer, Ahmed Beshara, Misr 25).
# Speakers on camera, in sync (Tal 2026-12-04, Flight 1073). Captions translate the Arabic / Hebrew (BITELANG).
W = "A:/CLAUDE WORK/abu-hatzira/"
BH, GZ, DI = W + "BHQkCGxwxTA.mp4", W + "zOzvZWshqf4.mp4", W + "7WCriMFppc8.mp4"
def C(x0): return f"crop=607:1080:{x0}:0"          # 1080p sources (BH)
def D(x0): return f"crop=405:720:{x0}:0"           # 720p sources (DI)
PREP_VF = "scale=-2:1080,setsar=1"
LOOK = "deploy"
VOICE = "JBFqnCBsd6RMkjVDRZzb"      # George
SPEED = 1.1
L = [("h1", "In Israel, tens of thousands pray at the grave of a rabbi named Abuhatzeira."),
     ("h2", "In Gaza, a Muslim family named Abu Hasira says they are the same family. This is their story."),
     ("n1", "Rabbi Yaakov Abuhatzeira was born in Morocco in eighteen-oh-six, and had four sons."),
     ("n2", "He set out for the Holy Land, but died on the way, in Egypt."),
     ("n3", "His grandson, the Baba Sali, is buried in Israel, in Netivot, just miles from Gaza."),
     ("n6", "And in Gaza, the Abu Hasira family says a descendant in Egypt had a vision: go to Gaza."),
     ("n7", "Others say the name came from a Muslim couple's prayer."),
     ("n8", "One family, or one prayer? Historians still argue. But one rabbi's name lives on, on both sides of the border.")]
# Bites. Word timings: Groq whisper-large-v3 (A:/CLAUDE WORK/abu-hatzira/tr/). Every edge on a 20 ms RMS read (script.md).
ON = {"e1": (BH, [(316.72, 320.52), (173.52, 177.30)], (316.72, 320.52), C(950)),     # Arabic: "Back then there was one trade: every Abu Hasira God created went down to the sea and came back from the sea." + "The last fisherman in the Abu Hasira family, at sea, was me." (one source shot 313.80-328.04)
      "gz": (GZ, [(131.00, 141.66)], (131.00, 141.66), "crop=338:600:431:0")}        # Hebrew, quoting the Gaza man: "And my father made a vow at the grave of your tzaddik, and said: if I have a son, I'll name him after you. Just one year passed, and I was born." (phone-number band below y 612 is outside the crop)
BITELANG = {"e1": "ar", "gz": "he"}
CLIPS = {"e1b": (BH, 173.52, 177.30, 1.0, C(850)),       # Eid's second line, in sync (close-up, source shot 160.68 on, lower third gone by 170.7)
         "rest": (BH, 53.12, 58.70, 1.0, C(650)),        # an Abu Hasira fish restaurant: the counter (source shot 53.00-58.80)
         "fish": (BH, 59.00, 64.85, 1.0, C(650)),        # the fish on ice (58.80-64.96)
         "boats": (BH, 17.68, 21.15, 1.0, C(700)),       # drone: Gaza's fishing boats (17.56-21.24); the TV logo top right is outside the crop
         "diwan": (BH, 95.00, 103.80, 1.0, C(250)),      # the family sitting outside the painted "Diwan of the Abu Hasira family" (64.96-103.92)
         "yaakov": (DI, 116.80, 121.20, 1.0, D(437)),    # a painted portrait of Rabbi Yaakov Abuhatzeira (dissolves in at ~115, out at ~122)
         "bspic": (DI, 123.20, 127.80, 1.0, D(470)),     # the Baba Sali (photo, slow push)
         "tomb": (DI, 25.05, 29.80, 1.0, D(437)),        # his tomb in Damanhour, outside (24.87-29.98)
         "pilg": (DI, 99.00, 105.50, 1.0, D(500)),       # pilgrims reading at the tomb in Damanhour (photo, Mariella Furrer)
         "book": (DI, 258.50, 263.30, 1.0, D(437))}      # a prayer book at the tomb (258.35-263.50)
SEQ = [("h1", .05), ("h2", .25), ("n1", .15), ("n2", .15), ("n3", .20), ("n6", .10), ("e1", .25), ("n7", .10), ("gz", .25), ("n8", .20)]
WHO = {"e1": "EID ABU HASIRA &middot; THE FAMILY&rsquo;S ELDER, GAZA", "gz": "RABBI ILAN GOZAL &middot; RETELLING A GAZA MAN&rsquo;S WORDS"}
TEXT = {
    "h1": "In Israel, | tens of thousands | pray | at the grave | of a rabbi | named *Abuhatzeira.",
    "h2": "In Gaza, | a Muslim family | named Abu Hasira | says they are | the *same family. | !This is their story.",
    "n1": "Rabbi | Yaakov Abuhatzeira | was born | in *Morocco | in 1806, | and had | four *sons.",
    "n2": "He set out | for the *Holy Land, | but died | on the way, | in *Egypt.",
    "n3": "His grandson, | the *Baba Sali, | is buried | in Israel, | in *Netivot, | just miles | from Gaza.",
    "e1": "Every Abu Hasira | God created | went down | to the *sea, | and came back | from the sea. | The last fisherman | in the family | at sea | was *me.",
    "n6": "And in Gaza, | the Abu Hasira family | says | a descendant | in Egypt | had a *vision: | go to *Gaza.",
    "n7": "Others say | the name | came from | a Muslim couple&rsquo;s | *prayer.",
    "gz": "And my father | made a vow | at the grave | of your *holy rabbi: | if I have a son, | I&rsquo;ll name him | after you. | Just one year | passed, | and I was *born.",
    "n8": "One family, | or one *prayer? | Historians | still argue. | But one rabbi&rsquo;s name | lives on, | on *both sides | of the border.",
}
PTV = "PALESTINE TV, &lsquo;AHL AL-HARA&rsquo;"
DIA = "DIARNA (YOUTUBE)"
CREDIT = {"X": "", "V": ""}
BITECREDIT = {"e1": PTV, "gz": "RABBI ILAN GOZAL (YOUTUBE)"}
PC = {"bs_hilula.jpg": "THE BABA SALI&rsquo;S GRAVE, NETIVOT &middot; GABRIEL MAIMON / PIKIWIKI, CC BY 2.5",
      "bs_1985a.jpg": "NETIVOT, 1985 &middot; IPPA / NATIONAL LIBRARY OF ISRAEL, CC BY 4.0",
      "bs_ext.jpg": "THE BABA SALI &middot; RAKOON, CC0",
      "bs_portrait.jpg": "THE BABA SALI, A POSTER &middot; JOSEPH NAHAN HIRSCH, CC BY-SA 4.0",
      "tetouan_fete.jpg": "JEWISH FEAST IN TETOUAN, MOROCCO, 1865 &middot; ALFRED DEHODENCQ",
      "gaza_fishermen.jpg": "FISHERMEN IN GAZA &middot; TROCAIRE, CC BY 2.0",
      "gaza_seaport.jpg": "GAZA SEAPORT &middot; MOUNIR KLEIBO, CC BY-SA 4.0",
      "gaza_sunset.jpg": "GAZA BEACH &middot; JABER JEHAD BADWAN, CC BY-SA 4.0",
      "baba_haki.jpg": "RABBI YITZHAK ABUHATZEIRA, THE BABA CHAKI &middot; JAS83, CC BY-SA 4.0",
      "paper.jpg": ""}
for _c, _cr in [("rest", PTV), ("fish", PTV), ("boats", "GAZA &middot; " + PTV), ("diwan", "THE ABU HASIRA FAMILY, GAZA &middot; " + PTV), ("e1b", PTV),
                ("yaakov", "RABBI YAAKOV ABUHATZEIRA &middot; " + DIA), ("bspic", "THE BABA SALI &middot; " + DIA), ("tomb", "HIS TOMB, DAMANHOUR, EGYPT &middot; " + DIA),
                ("pilg", "PILGRIMS AT HIS TOMB, DAMANHOUR &middot; MARIELLA FURRER / DIARNA"), ("book", "A PRAYER BOOK AT HIS TOMB, DAMANHOUR &middot; " + DIA), ("route1", ""), ("route2", "")]:
    PC[f"{_c}.mp4@0"] = _cr
PC["b_gz_0.mp4@5.40"] = "RABBI ILAN GOZAL (YOUTUBE)"
# Picture plan. Shares: negative = fixed seconds, positive = share of what is left. x = object-position %.
PLAN = [
    ("h1", [(.45, "V", "bspic.mp4@0", 50, "cuts:cut_il"), (.55, "P", "bs_hilula.jpg", 50, "")]),          # a face first; Israel flag on "In Israel"
    ("h2", [(.55, "V", "diwan.mp4@0", 50, ""), (.45, "V", "rest.mp4@0", 50, "")]),
    ("n1", [(.40, "P", "tetouan_fete.jpg", 55, "flash cuts:cut_ma"), (.60, "V", "yaakov.mp4@0", 50, "")]),
    ("n2", [(.70, "V", "route1.mp4@0", 50, ""), (.30, "V", "tomb.mp4@0", 50, "cuts:cut_eg")]),          # the journey; Egypt flag on "in Egypt"
    ("n3", [(.30, "P", "bs_portrait.jpg", 50, ""), (.40, "P", "paper.jpg", 50, "geo:NETIVOT"), (.30, "P", "bs_1985a.jpg", 50, "")]),
    ("n6", [(.62, "V", "route2.mp4@0", 50, ""), (.38, "V", "boats.mp4@0", 50, "flash")]),                     # "go to Gaza" = the walk from Damanhur, then the sea
    ("e1", [(-3.80, "V", "b_e1_0.mp4@0", 50, ""), (1, "V", "e1b.mp4@0", 50, "")]),                       # his face for everything he says, in sync
    ("n7", [(1, "P", "gaza_seaport.jpg", 50, "flash")]),                                                   # a man praying by the sea in Gaza, on "a Muslim couple's prayer"
    ("gz", [(-2.60, "V", "b_gz_0.mp4@0", 50, ""), (-2.80, "V", "pilg.mp4@0", 50, ""), (1, "V", "b_gz_0.mp4@5.40", 50, "")]),   # face, then the grave on "at the grave of your holy rabbi", back to him for "I was born"
    ("n8", [(.33, "V", "book.mp4@0", 50, ""), (.34, "P", "bs_ext.jpg", 50, ""), (.33, "P", "gaza_sunset.jpg", 50, "")]),
    ("end", [(1, "V", "bspic.mp4@0", 50, "z1.5")]),          # callback to the FIRST picture, a tight punch-in (LESSONS 261)
]
GEO = {"NETIVOT": {"box": (32.5, 36.5, 29.8, 33.4), "view0": (35.0, 31.6, 5.5), "view1": (34.52, 31.45, 1.3), "lines": [],
                   "hl": [("countries.geojson", "NAME", "Israel")], "labels": [("NETIVOT", 34.74, 31.37, 66), ("GAZA", 34.24, 31.58, 54)]}}
