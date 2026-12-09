# V2 (2026-11-23 night), Tal's notes on v1: the boy photo full screen while he talks and the show's own B/W photo made no
# sense, a little flash at 7-8 s, the 46 s photo blurry, 26 s expulsions need shots, a split for 'which side of history',
# a map for Texas and Oklahoma, a little picture at 'that boy'. Captions now centred and popping (podcast.py).
# Dr. Phil, "The real reason the world blames Jews for everything" (Dr. Phil Envoy / The Real Story, YouTube -pyL58xD8EM, 1.05M views).
# PODCAST CLIP in the DiploAct look (formats/podcast-clip.md section 0). Tal's PDF reference 03 (reel Dfalj6StPWT, 29K) used the
# opening of the episode; this cut runs his opening line into the episode's ending, so it pays itself off ("as that boy ...").
# His show had its own B-roll at these moments (blue text cards, an AI globe); Tal: "we're just gonna have to create our own
# B-rolls with our own animations, kind of how he did." Every picture below is real (Commons) or a frame of his own photos.
LEVEL = True          # 2026-11-26: rebuilt in the new podcast level (Tal: "fix the other ones and re-upload them")
SRC = "A:/CLAUDE WORK/drphil/src.mp4"
R = "A:/CLAUDE WORK/drphil/raw/"
CROPS = {"w": "crop=516:918:817:0",          # wide camera, face centred at x 1075; the show's bottom bar starts at y 929, so it is cropped off
         "c": "crop=516:918:962:0"}          # close camera, face at x 1220
PIECES = [
    (21.06, 24.72, "w"),           # I grew up as a poor Christian kid in Texas and Oklahoma
    (25.22, 26.93, "w"),           # who seldom got off the block.
    (27.38, 38.80, "w", 0.95),     # I was homeless at 14 ... and a flashlight.   + flash montage
    (126.40, 132.80, "c"),         # Now, I did eventually find Israel on the globe and learn about the country and the Jewish people.
    (812.98, 822.45, "w"),         # The Jewish people survived Rome ... and they survived October 7th.
    (824.72, 826.40, "w"),         # The Jews are not going anywhere.
    (828.45, 832.15, "w"),         # The question isn't whether the Jewish people will survive this. They will.
    (833.82, 839.05, "w"),         # The question is, which side of history the rest of us want to be standing on when it's over?
    (839.62, 844.30, "w"),         # And I would think it's fairly clear where I'm standing,
    (844.44, 847.35, "w"),         # because as that boy that had never met a Jew,
    (848.65, 857.75, "w"),         # that grew up in Texas and Oklahoma ... I was busy learning right from wrong.
    (860.73, 862.62, "w"),         # And I am far from perfect,
    (864.23, 866.40, "w"),         # but I still recognize
    (867.88, 869.55, "w"),         # where I should be standing.
]
R2 = "A:/CLAUDE WORK/drphil/raw2/"
NAME = (0.45, "DR. PHIL McGRAW", "THE REAL STORY")
KEYS = {"christian", "homeless", "jew", "globe", "israel", "history", "boy", "wrong", "perfect", "standing"}
TXOK = {"box": (-128, -60, 15, 52), "view0": (-97, 38, 62), "view1": (-98.5, 33.4, 17), "lines": ["us_states.geojson"],
        "hl": [("us_states.geojson", "name", "Texas"), ("us_states.geojson", "name", "Oklahoma")],
        "labels": [("OKLAHOMA", -97.4, 35.6, 58), ("TEXAS", -99.3, 31.0, 84)]}
ISR = {"box": (-15, 70, 5, 62), "view0": (25, 40, 70), "view1": (35.0, 31.5, 5.2),
       "hl": [("countries.geojson", "NAME", "Israel")], "labels": [("ISRAEL", 35.3, 33.35, 80)]}          # label ABOVE the country: below it the captions sit
ISR_BIG = dict(ISR, labels=[("ISRAEL", 35.0, 28.95, 150)], view1=(35.0, 31.2, 4.6))          # big label under the captions
OVER = [
    (21.06, 21.50, "still", {"img": R2 + "f_open.jpg"}),                    # the cut's first 9 frames (0.30 s) are the show's blue title card, then its WIPE runs 3 more frames (seen 2026-11-26 as a black band): the still covers both
    (23.30, 26.93, "geo", TXOK),                                            # "in Texas and Oklahoma who seldom got off the block"
    (27.38, 31.90, "punch", {"img": R2 + "church.jpg", "pos": "50% 50%", "tag": "OKLAHOMA &middot; NYTTEND, PUBLIC DOMAIN",
                             "words": [(27.72, "Homeless"), (28.16, "at 14,"), (28.86, "never"), (30.62, "met a Jew.")]}),
    (34.75, 38.80, "geo", ISR),                                             # "couldn't have found it on a globe"
    (812.98, 820.80, "kinetic", {"head": "THE JEWISH PEOPLE SURVIVED", "items": [
        (814.62, "ROME", R + "rome.jpg", "ARCH OF TITUS, ROME, 81 CE"),
        (815.48, "THE CRUSADES", R + "crusades.png", "SIEGE OF JERUSALEM, 1099"),
        (816.40, "THE EXPULSIONS", R2 + "keller1614.jpg", "JEWS EXPELLED FROM FRANKFURT, 1614 &middot; GEORG KELLER, PUBLIC DOMAIN"),
        (817.70, "THE POGROMS", R + "pogrom.jpg", "KISHINEFF MASSACRE, 1903"),
        (819.20, "THE HOLOCAUST", R + "yadvashem.jpg", "HALL OF NAMES, YAD VASHEM &middot; DAVID SHANKBONE, CC BY-SA 3.0")]}),
    (824.72, 826.40, "punch", {"img": R + "kotel.jpg", "tag": "WESTERN WALL, JERUSALEM &middot; RADOS&#321;AW BOTEV, CC BY 3.0 PL",
                               "words": [(824.85, "The Jews are"), (825.25, "not going"), (825.70, "anywhere.")]}),
    (834.40, 839.05, "sides", {"left": (R2 + "kristall.jpg", "HATE &amp;<br>VIOLENCE"), "right": (R2 + "menorah.jpg", "LIGHT &amp;<br>HOPE"),
                               "at_left": 834.68, "at_right": 835.48, "at_light": 837.76,
                               "tagL": "THE DAY AFTER KRISTALLNACHT, 1938, PUBLIC DOMAIN", "tagR": "HANUKKAH MENORAH &middot; GATORFAN252525, CC BY-SA 4.0"}),
    (840.85, 842.94, "inset", {"img": R2 + "mcgraw2025.jpg", "bg": R2 + "f_open.jpg", "w": 560, "ratio": 1.15, "pos": "50% 22%", "top": 250,
                               "tag": "PHIL McGRAW, 2025 &middot; THE WHITE HOUSE, PUBLIC DOMAIN"}),          # was a blurry photo
    (844.44, 847.35, "inset", {"img": R2 + "boy.jpg", "bg": R2 + "f_open.jpg", "w": 520, "ratio": 1.05, "pos": "50% 35%", "at": 845.24,
                               "top": 360, "cap": "THAT BOY"}),          # "as that boy that had never met a Jew": the little picture
    (850.98, 854.95, "geo", ISR_BIG),                                       # "the country too small to write its name on"
]
FLASH = (38.80, [R + "rome.jpg", R + "crusades.png", R2 + "keller1614.jpg", R + "pogrom.jpg", R + "yadvashem.jpg", R + "kotel.jpg", R2 + "menorah.jpg"])
FIX = []

MUSIC = "house"          # house levels: ~12 dB under in the hook, ~19 under after, silent before each punch line and under the last line
