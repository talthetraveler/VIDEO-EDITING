# Chiune Sugihara: "A Japanese diplomat. One pen. Thousands of Jewish lives." V1, 2026-11-24. REAL-IMAGE STORY (format B):
# George narrator + two real bites of the Salomon family (a father and son whose family held Sugihara visas). Theme HUMANITY WITHOUT BORDERS.
# Script + fact ledger + sources: script.md. AI-shot placeholder (1): AI-SHOTS.md. g_*.jpg are PLACEHOLDERS: replace before rendering.
# Their words, NOT cleared, credited on screen:
#   lv-Xktd4agQ  "Descendants of man who saved thousands of Jews in WWII meet growing families he saved", CBS News Chicago, 2024
# Every clip is pre-cropped to 9:16 full-bleed (x = 50). Crops measured on stills: the CBS 2 bug sits at x 40-370 / y 580-660 and the
# ticker below y 670 of the 1280x720 frame, so every crop starts right of x 370 or stays above y 670.
CBS = "A:/CLAUDE WORK/sugihara/cbs-lv-Xktd4agQ.mp4"
LOOK = "deploy"
VOICE = "JBFqnCBsd6RMkjVDRZzb"      # George
SPEED = 1.1
L = [("h1", "A Japanese diplomat disobeyed his own government."),
     ("h2", "With one pen, he saved thousands of Jewish lives. This is Chiune Sugihara's story."),
     ("n1", "Kaunas, Lithuania, 1940. One morning, a crowd of Jewish refugees stood at the gate of his consulate."),
     ("n2", "They were fleeing the Nazis, and needed a way out. A Japanese transit visa could take them east."),
     ("n3", "He cabled Tokyo for permission three times. Each time, the answer was no."),
     ("n4", "So he signed the visas by hand, reportedly eighteen hours a day. More than two thousand of them, many for whole families."),
     ("n5", "When he had to leave, his wife Yukiko remembered, he kept writing on the platform, and through the train window."),
     ("n6", "The refugees crossed Siberia and sailed to Japan. Historians estimate about six thousand people were saved."),
     ("n7", "In 1984, Israel's Yad Vashem named him Righteous Among the Nations."),
     ("n8", "Today, the families he saved number in the tens of thousands.")]
# Sound ranges: Groq whisper-large-v3 word timings on the CBS audio (A:/CLAUDE WORK/sugihara/cbs.json).
ON = {"b1": (CBS, [(64.42, 67.95)], (64.42, 67.97), "crop=376:668:842:0"),          # picture dissolves away by 68.3: so the b1 gap is 0.02        # Rick Salomon: "We were blessed, and he dared to do what was right." ("documents." of the reporter ends 64.52 under "We" 64.44: check the head)
      "b2": (CBS, [(206.62, 216.62)], (206.62, 216.80), "crop=376:668:492:0")}     # Mark Salomon: "I have a daughter. She's one years old, and she will live a full life, God willing, and she'll have her own family, and that's all because of Mr. Sugihara." (picture: his family photo to ~212.5, dissolve, then his face)
CLIPS = {"gate": (CBS, 126.30, 132.60, 1.0, "crop=300:533:440:135"),     # archive photo: refugees at the consulate fence, Kaunas 1940 (CBS's rostrum move)
         "yuk": (CBS, 108.00, 111.00, 1.0, "crop=376:668:400:0"),         # archive photo: Chiune and Yukiko Sugihara (the book "Visas for Life" slides in at ~109.5, right edge)
         "list": (CBS, 252.00, 257.80, 1.0, "crop=376:668:452:0"),        # the Sugihara list at the Illinois Holocaust Museum, no. 299 Salomon highlighted
         "pass": (CBS, 202.70, 205.90, 1.0, "crop=376:668:470:0"),        # a passport with a Sugihara visa (museum)
         "fam": (CBS, 322.60, 327.40, 1.0, "crop=376:668:600:0"),         # four generations of visa families on stage, 2024 (a baby in front)
         # 2026-11-24c, no repeated pictures (LESSONS 261). Cut by hand with prep.py's own ffmpeg line so vo/ stays untouched.
         "cert": (CBS, 60.20, 62.15, 1.0, "crop=376:668:600:0"),         # a refugee's Polish certificate, handwritten, Kaunas legation (dissolves to the interview ~62.3)
         "sdesk": (CBS, 159.00, 162.90, 1.0, "crop=376:668:530:0"),       # archive photo: Sugihara at his consular desk (CBS shows it on "three times he was told no. He did it anyway")
         "fstep": (CBS, 102.50, 107.70, 1.0, "crop=376:668:590:0"),       # archive photo: the Sugihara family on the steps (scene cuts 102.34 / 107.84)
         "group": (CBS, 50.80, 53.00, 1.45, "crop=300:533:370:60"),      # archive group photo CBS shows on "saved more than 2,100 Jews" (a second photo slides in at 53.2, right)
         "stage": (CBS, 305.20, 307.32, 1.55, "crop=376:668:400:0"),     # visa families on stage, Chicago 2024: a girl and a man (shot 305.14-307.37)
         "crowd": (CBS, 115.00, 118.00, 1.0, "crop=480:270:400:8")}       # sepia archive photo of refugees CBS shows under Yukiko's "a crowd of people in front of our house"; cropped ABOVE its burned-in quote (y 290+), shown "wide"      # visa families on stage, Chicago 2024: a girl and a man (shot 305.14-307.37)
SEQ = [("h1", .10), ("h2", .30), ("n1", .25), ("n2", .25), ("n3", .30), ("n4", .25), ("n5", .40), ("n6", .30), ("b1", .02),
       ("n7", .25), ("n8", .20), ("b2", .15)]
WHO = {"b1": "RICK SALOMON &middot; HIS FATHER HELD SUGIHARA VISA NO. 299",
       "b2": "MARK SALOMON &middot; RICK&rsquo;S SON"}
TEXT = {
    "h1": "A *Japanese diplomat | !disobeyed his own government.",
    "h2": "With one *pen, | he saved | thousands of | *Jewish lives. | This is | Chiune Sugihara&rsquo;s *story.",
    "n1": "*Kaunas, | Lithuania, | 1940. | One morning, | a crowd of | Jewish *refugees | stood at | the gate | of his *consulate.",
    "n2": "They were | fleeing | the *Nazis, | and needed | a way out. | A Japanese | transit *visa | could take them | east.",
    "n3": "He cabled | *Tokyo | for permission | three times. | Each time, | the answer | was *no.",
    "n4": "So he signed | the visas | by *hand, | reportedly | eighteen hours | a day. | More than | two thousand | of them, | many for | whole *families.",
    "n5": "When he had | to *leave, | his wife | *Yukiko | remembered, | he kept writing | on the platform, | and through | the train *window.",
    "n6": "The refugees | crossed *Siberia | and sailed | to Japan. | Historians | estimate | about | six thousand | people | were saved.",
    "b1": "We were *blessed, | and he dared | to do | what was *right.",
    "n7": "In 1984, | Israel&rsquo;s | *Yad Vashem | named him | *Righteous | Among the Nations.",
    "n8": "Today, | the families | he saved | number in the | *tens of thousands.",
    "b2": "I have a | *daughter. | She&rsquo;s one | years old, | and she will | live a | full *life, | God willing, | and she&rsquo;ll have | her own *family, | and that&rsquo;s all | because of | Mr. *Sugihara.",
}
CBSCR = "CBS NEWS CHICAGO, 2024"
CREDIT = {"X": "", "V": "", "X2": ""}
BITECREDIT = {"b1": CBSCR, "b2": CBSCR}
PC = {"portrait.jpg": "CHIUNE SUGIHARA &middot; PUBLIC DOMAIN, WIKIMEDIA COMMONS",
      "consulate-office.jpg": "HIS CONSULAR OFFICE, NOW SUGIHARA HOUSE MUSEUM, KAUNAS &middot; ADAM JONES, CC BY-SA 2.0",
      "desk.jpg": "HIS DESK, RECREATED AT SUGIHARA HOUSE, KAUNAS &middot; ADAM JONES, CC BY-SA 2.0",
      "house-ext.jpg": "THE FORMER JAPANESE CONSULATE, KAUNAS &middot; BONIO, CC BY-SA 3.0",
      "visa-1940.jpg": "A TRANSIT VISA SIGNED BY SUGIHARA, 22 AUG 1940 &middot; PUBLIC DOMAIN, WIKIMEDIA COMMONS",
      "station.jpg": "KAUNAS RAILWAY STATION TODAY &middot; NENEA HARTIA, CC BY-SA 4.0",
      "israel-1969.jpg": "SUGIHARA (LEFT) AND HIS SON IN ISRAEL, DEC 1969 &middot; CC BY-SA 4.0",
      "yad-vashem-plaque.jpg": "HIS TREE AT YAD VASHEM, JERUSALEM &middot; YOSHI CANOPUS, CC BY-SA 4.0",
      "gate.mp4@0": "REFUGEES AT THE CONSULATE, KAUNAS, 1940 &middot; " + CBSCR,
      "gate.mp4@2.4": "REFUGEES AT THE CONSULATE, KAUNAS, 1940 &middot; " + CBSCR,
      "yuk.mp4@0": "CHIUNE AND YUKIKO SUGIHARA &middot; " + CBSCR,
      "list.mp4@3.0": "THE SUGIHARA LIST, ILLINOIS HOLOCAUST MUSEUM &middot; " + CBSCR,
      "list.mp4@0": "THE SUGIHARA LIST, ILLINOIS HOLOCAUST MUSEUM &middot; " + CBSCR,
      "pass.mp4@0": "A PASSPORT WITH HIS VISA &middot; " + CBSCR,
      "fam.mp4@1.2": "FAMILIES OF VISA HOLDERS, CHICAGO, 2024 &middot; " + CBSCR,
      "fam.mp4@0": "FAMILIES OF VISA HOLDERS, CHICAGO, 2024 &middot; " + CBSCR,
      "cert.mp4@0": "A REFUGEE&rsquo;S TRAVEL PAPERS, POLISH LEGATION IN KAUNAS &middot; " + CBSCR,
      "sdesk.mp4@0": "CHIUNE SUGIHARA AT HIS DESK &middot; " + CBSCR,
      "fstep.mp4@0": "THE SUGIHARA FAMILY &middot; " + CBSCR,
      "group.mp4@0": "REFUGEES SAVED BY HIS VISAS &middot; " + CBSCR,
      "stage.mp4@0": "DESCENDANTS OF VISA HOLDERS, CHICAGO, 2024 &middot; " + CBSCR,
      "crowd.mp4@0": "JEWISH REFUGEES &middot; ARCHIVE PHOTO, " + CBSCR,
      "archives-tokyo.jpg": "HIS TELEGRAM AND VISA LIST, FOREIGN MINISTRY ARCHIVES, TOKYO &middot; CC0, WIKIMEDIA COMMONS"}
# Shares: a negative number is a fixed length in seconds, a positive one shares what is left. x = object-position % (numeric = full-bleed).
PLAN = [
    ("h1", [(.5, "P", "portrait.jpg", 50, ""), (1, "P", "consulate-office.jpg", 30, "")]),
    ("h2", [(.30, "P", "desk.jpg", 45, ""), (-1.9, "V", "cert.mp4@0", 50, ""), (1, "V", "stage.mp4@0", 50, "")]),          # "He kept writing": handwriting on a refugee's papers
    ("n1", [(.40, "P", "paper.jpg", 50, "geo:KAUNAS flash"), (.30, "V", "gate.mp4@0", 50, ""), (.30, "P", "house-ext.jpg", 50, "")]),
    ("n2", [(.45, "V", "crowd.mp4@0", "wide", ""), (.55, "P", "visa-1940.jpg", 22, "z1.3")]),
    ("n3", [(.55, "P", "paper.jpg", 50, "geo:TOKYO"), (.45, "P", "archives-tokyo.jpg", 92, "title:Tokyo's_answer,_three_times|NO")]),
    ("n4", [(.38, "V", "sdesk.mp4@0", 50, "num:18_HRS"), (.34, "V", "list.mp4@3.0", 50, "num:2,100+"), (.28, "V", "pass.mp4@0", 50, "")]),
    ("n5", [(.22, "V", "fstep.mp4@0", 50, ""), (.30, "V", "yuk.mp4@0", 50, ""), (.22, "P", "g_platform.jpg", 50, ""), (.26, "P", "g_trainwindow.jpg", 50, "")]),
    ("n6", [(.58, "X2", "paper.jpg", 50, "flash map:KAUNAS,23.9,54.9;KOBE,135.2,34.7@15,145,22,64"), (.42, "V", "group.mp4@0", 50, "num:~6,000")]),
    ("b1", [(1, "V", "b_b1_0.mp4@0", 50, "")]),
    ("n7", [(.40, "P", "paper.jpg", 50, "geo:JERUSALEM"), (.60, "P", "yad-vashem-plaque.jpg", 70, "")]),
    ("n8", [(1, "V", "fam.mp4@1.2", 50, "")]),
    ("b2", [(1, "V", "b_b2_0.mp4@0", 50, "")]),
    ("end", [(1, "P", "portrait.jpg", 40, "z1.6")]),      # callback: the FIRST picture again, tight on his face, x 40 not 50 (LESSONS 261)
]
GEO = {"KAUNAS": {"box": (5, 45, 42, 64), "view0": (24, 54, 20), "view1": (23.9, 54.9, 3.0), "lines": [],
                  "hl": [("countries.geojson", "NAME", "Lithuania")], "labels": [("KAUNAS", 23.9, 54.6, 76), ("LITHUANIA", 24.0, 55.6, 54)]},
       "TOKYO": {"box": (115, 155, 22, 50), "view0": (138, 37, 18), "view1": (139.7, 35.7, 4.0), "lines": [],
                 "hl": [("countries.geojson", "NAME", "Japan")], "labels": [("TOKYO", 139.7, 35.2, 76), ("JAPAN", 137.5, 37.2, 54)]},
       "JERUSALEM": {"box": (20, 50, 20, 40), "view0": (38, 31, 22), "view1": (35.2, 31.78, 2.2), "lines": [],
                     "hl": [("countries.geojson", "NAME", "Israel")], "labels": [("JERUSALEM", 35.2, 31.6, 70), ("ISRAEL", 34.9, 30.8, 56)]}}
