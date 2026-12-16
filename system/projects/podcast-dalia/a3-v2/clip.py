# A3-V2 (2026-12-15) for Montana's note on "PODCAST CLIP - Dalia Ziada, on October 7 V1" at 0:01: "Her mouth is off timing from
# what she's saying". MEASURED, nothing in the cut changed: (1) cut.mp4 vs the source: picture at 0 frames, sound found at +0.000 s
# (cross-correlation) at 0.5/2/5/9 s; (2) the render vs cut.mp4: the jump cuts land on the same frame (7 of 9 joins; the 2 that
# differ sit under overlays); (3) a 10 fps mouth strip of the source at 113.25-115.85 matches the words ("for" = lip on teeth at
# 1.5-1.6 s). What IS wrong in the Frame.io file: the HyperFrames DRAFT render repeats frames - 43-51% repeated frames where cut.mp4
# has 20-23% (24 fps source), so her mouth moves in jerks and reads as out of sync. Dr Phil (34% vs 1%) and will.i.am (40% vs 20%)
# have the same defect. V2 = the same cut and captions, rendered at -q standard (the renderq2 quality, not draft) and checked for
# repeated frames against cut.mp4 before it is sent. Also picks up the 74% Social Accords wordmark (base.css) and the 1.8 s outro.
# Dalia Ziada, PODCAST CLIP A3 "October 7: I had to tell my people this is wrong" (her own voice only). Tal 2026-11-26: "make more
# podcast clips like these". Source: Here I Am with Shai Davidai, Part 1 (YouTube J1Q-3c8qkvw), CLIP-SHEET.md A3.
# Honesty gate: chronological, her meaning kept. Cut: the filler "Actually, you know, it was at the beginning, it was for me just, okay,",
# "on, you know, Arab-Israeli dialogue and all of this stuff", "you know". TONE: "my fellow Egyptians and fellow Muslims and Arabs were
# celebrating" is her criticising her own people (never "all"); it is the reason she stood up, so it is kept whole and stays on her FACE,
# with no picture of any real celebration. The page never shows a people as the villain.
# Camera (scene cuts 139.72, 146.98, 159.33, 169.04, 173.88, 175.13): close 'c' (face x ~960-1040); wide 'd2' 139.72-146.98 (face x ~320,
# y ~180); wide 'dw' 159.33-169.04 (face x ~300, y ~240); 173.88-175.13 is Shai listening (covered by a card).
SRC = "C:/Users/taldo/Downloads/videos to edit/system/projects/podcast-dalia/raw/J1Q-3c8qkvw.mp4"
CROPS = {"c": "crop=608:1080:730:0",
         "d2": "crop=420:747:110:0",
         "dw": "crop=360:640:160:0"}          # tighter: in 420 wide she sat small at the edge (look-through 2026-11-26)
LEVEL = True
PIECES = [
    (113.25, 124.30, "c"),     # I'm fighting for the end of terrorism, a better Middle East, a calmer Middle East where everyone is living with everyone happily.
    (124.70, 133.70, "c", 0.2),     # And I'm fighting also for justice for the people who were brutalized in their homes, in their pajamas on October 7.
    (138.42, 139.70, "c"),     # I believe in peace.
    (139.74, 144.70, "d2", 0.1),     # I fight for peace. I've been working on Jewish-Muslim dialogue my whole life,
    (148.00, 159.31, "c"),     # But after October 7, after watching the videos ... streets in Egypt and looking at other Arab countries and seeing that my own people,
    (159.35, 169.02, "dw"),     # my fellow Egyptians and fellow Muslims and Arabs were celebrating this just because the people killed are the Jewish people,
    (169.06, 170.48, "c", 0.2),     # are Jewish.
    (171.20, 173.80, "c"),     # So I had to stand up. I had to speak up.
    (174.40, 175.11, "c"),     # I had to tell          (Shai's shot: under the card)
    (175.15, 184.15, "c", 0.4),     # my people that this is not acceptable. This is wrong. So since then, it has become my fight, my own fight, too. It has become personal.
]
FIX = []
NAME = (0.5, "DALIA ZIADA", "EGYPTIAN ACTIVIST")
HEADLINE = "AN EGYPTIAN MUSLIM ON OCTOBER 7|\"I HAD TO TELL MY PEOPLE\""
KEYS = {"terrorism", "happily", "justice", "pajamas", "peace", "dialogue", "videos", "egypt", "stand", "wrong", "fight", "personal"}
FACE = "50% 30%"
B = "C:/Users/taldo/Downloads/videos to edit/system/projects/podcast-dalia/broll/"
R = "C:/Users/taldo/Downloads/videos to edit/system/projects/ai-story-dalia-ziada/v1/photos/"
AI = "ILLUSTRATION &middot; AI IMAGE"
ME = {"box": (-15, 70, 5, 62), "view0": (25, 40, 70), "view1": (40.0, 28.0, 30),
      "hl": [("countries.geojson", "NAME", n) for n in ("Israel", "Egypt", "Jordan", "Lebanon", "Syria", "Iraq", "Saudi Arabia", "Yemen", "Oman",
              "United Arab Emirates", "Kuwait", "Qatar", "Iran", "Turkey")],
      "labels": [("THE MIDDLE EAST", 42.0, 22.0, 64)]}
OVER = [
    (116.40, 120.00, "geo", ME),                                                                                         # "the end of terrorism, a better Middle East"
    (121.50, 124.30, "photo", {"img": "C:/Users/taldo/Downloads/videos to edit/system/projects/podcast-mosab/v5/img/mahane.jpg", "pos": "50% 45%",
                               "tag": "MAHANE YEHUDA MARKET, JERUSALEM &middot; ADAM JONES, CC BY-SA 2.0"}),          # people side by side (the Old City photo was a jewellery stall, nobody in it)
    (124.70, 127.60, "card", {"key": "JUSTICE"}),                                                                        # "And I'm fighting also for justice" (covers Shai's shot 125.17-127.54, missed by the first scene pass)          # "where everyone is living with everyone happily"  # 12-16: from the segment start 124.70, not 125.10 - she flashed on for 0.4 s between the market photo and this card
    (128.20, 133.70, "photo", {"img": R + "g_candles.jpg", "tag": AI}),                                                  # "brutalized in their homes, in their pajamas on October 7"
    (138.42, 141.04, "card", {"key": "PEACE"}),                                                                          # "I believe in peace. I fight for peace." (covers the angle change)
    (141.04, 144.70, "card", {"key": "DIALOGUE", "bg": "#1b1b1f", "fg": "#f2f2f2"}),                                     # "Jewish-Muslim dialogue my whole life"
    (149.10, 152.20, "photo", {"img": R + "g_phone.jpg", "tag": AI}),                                                    # "after watching the videos, after watching what happened to the people"
    (152.70, 156.00, "photo", {"img": R + "tahrir_1.jpg", "pos": "50% 50%", "tag": "CAIRO &middot; MONA, CC BY 2.0"}),          # "going out to the streets in Egypt"
    (172.85, 175.13, "card", {"key": "SPEAK"}),                                                                          # "I had to speak up. I had to tell" (covers Shai's shot)
    (178.70, 182.45, "photo", {"img": R + "g_typing.jpg", "tag": AI}),                                                   # "since then, it has become my fight, my own fight" (she fights by writing)
]
MUSIC = "house"
