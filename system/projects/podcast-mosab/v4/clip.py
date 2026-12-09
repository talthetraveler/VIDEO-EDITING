# Mosab Hassan Yousef, PODCAST CLIP B1 "It's not a political alliance, it's a family" (his own voice only).
# Tal 2026-11-26: podcast clips, best moments, no AI voice, fast. Moment from the full transcript
# (_podcast-moments-2026-11-26/CLIP-SHEET.md, B1) - the ONE passage of this episode that passes the page's tone test (most of it is
# anti-Muslim / anti-Palestinian; the host opens with a disclaimer). Honesty gate: cut "in Gaza," (he means the communities next to
# Gaza) and "These people who contribute to the American treasury, they have a saying" (1662.4-1668.6, next to a contrast with
# Muslims we do not want). Not used before (v3 = "Israel is my home", the story = the cold open).
SRC = "C:/Users/taldo/Downloads/videos to edit/system/projects/podcast-mosab/raw/qGjfN5iXPNw.mp4"
CROPS = {"f": "crop=608:1080:640:0",          # close-up on him (face x 840-1010, stills 1640/1678); the Birthright logo (x>1515) is out
         "d": "crop=480:853:1030:100",        # the wide stage: tight on him (x ~1270, y ~360, still 1628/1650)
         "s": "crop=608:1080:905:0"}          # the blue side angle (face x ~1296, still 1665); crop ends at 1513, before the logo
LEVEL = True
PIECES = [
    (1623.86, 1631.56, "d"),     # The relationship between American Jews and Israel is not a political alliance.
    (1633.32, 1634.92, "f", 0.15),     # It's a family. It's a family.
    (1638.24, 1646.10, "f"),     # When jihadists slaughtered and wiped out 22 Jewish communities,
    (1649.30, 1652.06, "d"),     # to the Jewish community in the United States,
    (1652.20, 1657.30, "f"),     # this was an attack against their family, against their cousins, against their blood.
    (1657.62, 1662.22, "d", 0.1),     # Were you expecting from the Jews in the United States to just watch and do nothing about it?
    (1668.56, 1676.48, "s"),     # They can say to their government, we want you to help our cousins who are facing terrorist annihilation.
    (1676.52, 1679.50, "f", 0.3),     # It's as legitimate as the universe.
]
NAME = (0.4, "MOSAB HASSAN YOUSEF", "SON OF A HAMAS CO-FOUNDER")
HEADLINE = "IT'S NOT A POLITICAL ALLIANCE|IT'S A FAMILY"
KEYS = {"israel", "family", "communities", "cousins", "blood", "nothing", "government", "universe"}
FACE = "50% 30%"
B = "C:/Users/taldo/Downloads/videos to edit/system/projects/podcast-mosab/broll/"
AI = "ILLUSTRATION &middot; AI IMAGE"
OVER = [
    (1625.10, 1629.20, "photo", {"img": B + "g_rally.jpg", "tag": AI}),                     # "American Jews and Israel"
    (1633.32, 1634.92, "card", {"key": "FAMILY"}),                                           # "It's a family. It's a family."
    (1642.40, 1646.10, "photo", {"img": "C:/Users/taldo/Downloads/videos to edit/system/projects/ai-story-dalia-ziada/v1/photos/g_candles.jpg", "tag": AI}),          # "22 Jewish communities" - memorial candles
    (1653.70, 1657.30, "photo", {"img": B + "g_shabbat.jpg", "tag": AI}),                   # "their family, their cousins, their blood"
    (1668.56, 1671.20, "photo", {"img": B + "capitol.jpg", "tag": "U.S. CAPITOL &middot; PUBLIC DOMAIN"}),          # "to their government"
]
MUSIC = "house"
