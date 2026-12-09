# Dalia Ziada, PODCAST CLIP A1 (her own voice only). Tal 2026-11-26: "Dalia, Mosab, Dr. Phil ... a different type of editing style
# you're doing now. A-roll, B-rolls, without any AI voice ... choosing the podcast clip ... make it way more fast-paced."
# Source: Here I Am with Shai Davidai, Part 1 (YouTube J1Q-3c8qkvw). Moment picked from the full transcript
# (_podcast-moments-2026-11-26/CLIP-SHEET.md, A1). Honesty gate: chronological, her meaning kept; cut for pace: "which I couldn't
# understand at that time why they are doing that, but okay", "You know, there is something wrong. I took a step back and",
# "everything, to educate myself".
# Engine: ai-story-kit/podcast.py with LEVEL (zoom track, big word every ~1.6 s, blur-ins) - the 2026-11-26 level studies.
SRC = "C:/Users/taldo/Downloads/videos to edit/system/projects/podcast-dalia/raw/J1Q-3c8qkvw.mp4"
CROPS = {"c": "crop=608:1080:730:0",          # her close-up (face at x~1040, stills 280/345/463/563)
         "d": "crop=420:747:130:20"}          # the wide two-shot: tight on her (face at x~340, y~200; source cuts 447.99, 459.71, 558.18)
LEVEL = True
PIECES = [
    (279.34, 285.40, "c"),     # I grew up in a society that has been telling me all the time that Israel is our historical enemy.
    (345.40, 352.30, "c"),     # I was just like all the other students joining the protests that were happening on my campus against Israel.
    (439.44, 447.97, "c"),
    (447.99, 450.95, "d"),     # I was 18 years old. I joined. And after about like two months participating in these protests, the people organizing the protest decided to make a show by burning some flags.
    (450.95, 455.62, "d"),     # So they started by burning the Israeli flag and then the American flag,
    (459.30, 461.90, "c", 0.15),     # And then they burning the Egyptian flag.
    (462.12, 468.30, "c", 0.2),     # And this was the moment, was literally the moment I got out of the ideological box.
    (547.30, 550.25, "d"),     # And I took a step back and I said, something's wrong here.
    (553.35, 555.10, "d"),     # I decided to educate myself about
    (556.95, 558.16, "d"),
    (558.20, 565.10, "c", 0.3),     # Israel, about even Islam once again, about Judaism, and I fell in love with Judaism.
]
NAME = (0.6, "DALIA ZIADA", "EGYPTIAN ACTIVIST")
HEADLINE = "SHE PROTESTED ISRAEL AT 18|THEN SHE FELL IN LOVE WITH JUDAISM"
KEYS = {"enemy", "18", "flags", "israeli", "american", "egyptian", "box", "judaism"}
FACE = "50% 30%"
R = "C:/Users/taldo/Downloads/videos to edit/system/projects/ai-story-dalia-ziada/v1/photos/"
AI = "ILLUSTRATION &middot; AI IMAGE"
OVER = [
    (283.30, 285.40, "photo", {"img": R + "g_classroom.jpg", "tag": AI}),                     # "Israel is our historical enemy" - a classroom
    (347.70, 352.30, "photo", {"img": R + "g_march2000.jpg", "tag": AI}),                     # "students joining the protests ... on my campus"
    (439.44, 441.30, "photo", {"img": R + "g_freshman.jpg", "tag": AI}),                      # "I was 18 years old"
    (447.99, 450.95, "photo", {"img": R + "mb_rally.jpg", "tag": "MUSLIM BROTHERHOOD RALLY, CAIRO 2012 &middot; VOA, PUBLIC DOMAIN"}),          # "the people organizing the protest" (her story: the Muslim Brotherhood)
    (450.95, 453.90, "photo", {"img": R + "il_flag_cairo.jpg", "pos": "59% 50%", "tag": "ISRAELI EMBASSY, CAIRO 2011 &middot; GIGI IBRAHIM, CC BY 2.0"}),
    (453.90, 455.62, "photo", {"img": R + "g_usflag.jpg", "tag": AI}),                        # "and then the American flag"
    (459.30, 461.90, "photo", {"img": R + "g_egflag.jpg", "tag": AI}),                        # "the Egyptian flag"
    (465.90, 468.30, "card", {"key": "BOX"}),                                                  # "I got out of the ideological box"
    (553.35, 555.10, "photo", {"img": R + "g_books.jpg", "tag": AI}),                         # "I decided to educate myself"
    (556.95, 562.70, "card", {"key": "JUDAISM"}),          # spans the camera change at 558.18 (covered)                                              # "Israel, about even Islam once again, about Judaism"
]
MUSIC = "house"
