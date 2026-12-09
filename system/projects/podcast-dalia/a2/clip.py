# Dalia Ziada, PODCAST CLIP A2 "Egypt's movie stars were Jewish" (her own voice only). Tal 2026-11-26: "make more podcast clips like these".
# Source: Here I Am with Shai Davidai, Part 1 (YouTube J1Q-3c8qkvw). Moment from the full transcript (_podcast-moments-2026-11-26/
# CLIP-SHEET.md, A2). Honesty gate: chronological, her argument unchanged. Cut for pace: the Morocco/Kuwait aside (1538.4-1548.7), Nasser's
# background, the Six-Day War. ALSO cut: "And nobody looked down at them or asked them to leave or anything" (1485.7-1490.6) - her own
# simplification; historians record riots in 1945/1948 before Nasser, so the clip does not repeat it. Camera: close 'c' (face x ~1040),
# wide 'd'; a sponsor banner (Iron Dome coffee, y 740-1000) runs 1551-1565 -> crop 's' stops above it (y 0-720).
SRC = "C:/Users/taldo/Downloads/videos to edit/system/projects/podcast-dalia/raw/J1Q-3c8qkvw.mp4"
CROPS = {"c": "crop=608:1080:730:0",          # her close-up (as A1)
         "s": "crop=405:720:832:0",           # same angle, stops above the sponsor banner; also frames Shai's close-up (1560.64-1563.06)
         "d": "crop=420:747:130:20"}          # the wide two-shot (1656.36-1663.70): tight on her, as A1
LEVEL = True
PIECES = [
    (1480.62, 1482.42, "c"),     # Movie stars, businessmen,          ("Movie" starts 1480.74 by energy; before it is the tail of "conflict")
    (1483.80, 1486.00, "c"),     # the elite in the society were Jewish people.       (an "And" starts 1486.04)
    (1492.46, 1500.85, "c", 0.15),     # Under the king, in 1920s up to 50s.   (she says "This was under the king. Under the king," - the repeat is the clean start) And then when Gamal Abdel Nasser came in the 1950s, he established the pan-Arabism movement
    (1535.38, 1538.58, "c"),     # You know, Arabs are not the same. Actually, we're very, very different.
    (1551.30, 1560.62, "s"),     # and to unify them under one umbrella, you have to find a common enemy and tell them that this is your enemy and we have to come together to fight against.
    (1560.66, 1563.04, "s"),     # And from there came the idea of pointing at      (Shai listening)
    (1563.08, 1564.85, "s", 0.25),     # Israel as an enemy.
    (1656.38, 1663.68, "d"),     # eventually the pan-Arabism movement had to die because they realized that, okay, we cannot, Israel is not going anywhere.
    (1663.72, 1680.40, "c", 0.4),     # We cannot get rid of Israel and we have to coexist with Israel. And then in the 1970s ... peace treaty between Egypt and Israel
]
FIX = []          # words.json hand-fixed 2026-11-26: Groq dropped "people. Under the king," (3.6-4.5 s, present in the audio by energy) - also "Ban Arabism" -> "pan-Arabism" merged; rebuilding PIECES loses both
NAME = (0.5, "DALIA ZIADA", "EGYPTIAN ACTIVIST")
HEADLINE = "EGYPT'S MOVIE STARS WERE JEWISH|SO WHO MADE ISRAEL THE ENEMY?"
KEYS = {"stars", "jewish", "king", "nasser", "different", "umbrella", "enemy", "anywhere", "coexist", "peace"}          # not "1970s": the big-word style prints it "1970S"
FACE = "50% 30%"
B = "C:/Users/taldo/Downloads/videos to edit/system/projects/podcast-dalia/broll/"
R = "C:/Users/taldo/Downloads/videos to edit/system/projects/ai-story-dalia-ziada/v1/photos/"
AI = "ILLUSTRATION &middot; AI IMAGE"
MENA = {"box": (-20, 65, 5, 45), "view0": (20, 28, 60), "view1": (20, 27, 42),
        "hl": [("countries.geojson", "NAME", n) for n in ("Morocco", "Algeria", "Tunisia", "Libya", "Egypt", "Sudan", "Jordan", "Syria", "Iraq", "Saudi Arabia", "Yemen", "Oman", "United Arab Emirates", "Kuwait", "Lebanon", "Qatar", "Mauritania")],
        "labels": [("MOROCCO", -7.0, 34.5, 60), ("KUWAIT", 48.0, 31.5, 60)]}
PEACE = {"box": (-15, 70, 5, 62), "view0": (25, 40, 70), "view1": (33.6, 29.6, 10),          # centred so Egypt, Israel and Jordan all sit inside the 9:16 frame, clear of the headline
         "hl": [("countries.geojson", "NAME", n) for n in ("Israel", "Egypt", "Jordan")],
         "labels": [("EGYPT", 30.6, 27.6, 64), ("JORDAN", 36.9, 30.6, 50), ("ISRAEL", 32.9, 31.9, 44)]}
OVER = [
    (1480.62, 1481.72, "photo", {"img": B + "mourad.jpg", "pos": "50% 30%", "tag": "LAILA MOURAD, EGYPT'S BIGGEST STAR, BORN JEWISH &middot; PUBLIC DOMAIN"}),          # "Movie stars,"
    (1481.72, 1486.00, "photo", {"img": B + "g_cafe.jpg", "tag": AI}),                                                    # "businessmen, the elite in the society were Jewish people"
    (1492.46, 1494.10, "photo", {"img": B + "farouk.jpg", "pos": "50% 25%", "tag": "KING FAROUK I OF EGYPT &middot; RIAD SHEHATA, PUBLIC DOMAIN"}),          # "This was under the king"
    (1494.10, 1497.30, "photo", {"img": B + "nasser.jpg", "pos": "35% 35%", "tag": "GAMAL ABDEL NASSER, 1955 &middot; PUBLIC DOMAIN"}),          # "And then when Gamal Abdel Nasser came"
    (1535.38, 1538.58, "geo", MENA),                                                                                       # "Arabs are not the same ... very, very different"
    (1554.30, 1557.60, "card", {"key": "ENEMY", "bg": "#1b1b1f", "fg": "#f2f2f2"}),                                        # "find a common enemy and tell them that this is your enemy"
    (1560.30, 1564.85, "photo", {"img": R + "il_flag_cairo.jpg", "pos": "59% 50%", "tag": "ISRAELI EMBASSY, CAIRO 2011 &middot; GIGI IBRAHIM, CC BY 2.0"}),          # "pointing at Israel as an enemy" (covers Shai + the sponsor)
    (1665.10, 1668.40, "card", {"key": "COEXIST"}),                                                                        # "we have to coexist with Israel"
    (1668.40, 1676.60, "geo", PEACE),                                                                                      # "in the 1970s ... rapprochement ... Egypt and Jordan"
    (1676.60, 1680.40, "inset", {"img": B + "camp_david.jpg", "bg": B + "camp_david.jpg", "w": 760, "ratio": 0.75, "pos": "50% 40%", "top": 420,
                                 "tag": "SADAT, CARTER AND BEGIN, 26 MARCH 1979 &middot; WARREN K. LEFFLER, PUBLIC DOMAIN"}),          # "peace treaty between Egypt and Israel"
]
MUSIC = "house"
