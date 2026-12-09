# Dr. Phil, "The real reason the world blames Jews for everything" (Dr. Phil Envoy / The Real Story, YouTube -pyL58xD8EM, 1.05M views).
# PODCAST CLIP in the DiploAct look (formats/podcast-clip.md section 0). Tal's PDF reference 03 (reel Dfalj6StPWT, 29K) used the
# opening of the episode; this cut runs his opening line into the episode's ending, so it pays itself off ("as that boy ...").
# His show had its own B-roll at these moments (blue text cards, an AI globe); Tal: "we're just gonna have to create our own
# B-rolls with our own animations, kind of how he did." Every picture below is real (Commons) or a frame of his own photos.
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
NAME = (0.45, "DR. PHIL McGRAW", "THE REAL STORY")
KEYS = {"christian", "homeless", "jew", "globe", "israel", "history", "boy", "wrong", "perfect", "standing"}
OVER = [
    (28.96, 31.90, "still", {"img": R + "teen.jpg"}),                       # his own teenage portrait (from the episode), framed on his face
    (34.75, 38.80, "map", {"label": "ISRAEL"}),                             # "couldn't have found it on a globe"
    (812.98, 820.80, "kinetic", {"head": "THE JEWISH PEOPLE SURVIVED", "items": [
        (814.62, "ROME", R + "rome.jpg", "ARCH OF TITUS, ROME, 81 CE"),
        (815.48, "THE CRUSADES", R + "crusades.png", "SIEGE OF JERUSALEM, 1099"),
        (816.40, "THE EXPULSIONS", R + "expulsion.jpg", "EMILIO SALA, THE EXPULSION OF THE JEWS, 1889"),
        (817.70, "THE POGROMS", R + "pogrom.jpg", "KISHINEFF MASSACRE, 1903"),
        (819.20, "THE HOLOCAUST", R + "yadvashem.jpg", "HALL OF NAMES, YAD VASHEM · DAVID SHANKBONE, CC BY-SA 3.0")]}),
    (824.72, 826.40, "punch", {"img": R + "kotel.jpg", "tag": "WESTERN WALL, JERUSALEM · RADOSŁAW BOTEV, CC BY 3.0 PL",
                               "words": [(824.85, "The Jews are"), (825.25, "not going"), (825.70, "anywhere.")]}),
    (840.85, 842.94, "still", {"img": R + "teen.jpg"}),                     # covers the show's text card
    (850.98, 854.95, "map", {"label": "ISRAEL", "big": True}),              # "the country too small to write its name on"
]
FLASH = (38.80, [R + "rome.jpg", R + "crusades.png", R + "expulsion.jpg", R + "pogrom.jpg", R + "yadvashem.jpg", R + "kotel.jpg", R + "teen.jpg"])
MUSIC = []
FIX = []          # the re-transcription of the frame-exact cut heard both words right
MUSIC = [(0, -60), (16.6, -60), (17.2, 3), (18.6, -1), (33.3, -1), (33.7, -60), (35.2, -60), (35.9, -1), (58.5, -1), (60.6, -60), (66.6, -60)]
