# Mohammed Al Samawi, PODCAST CLIP "Three Jews and one Christian" (his own voice + Jonah's two questions).
# Tal 2026-11-26: find podcasts for the slate people, best moments, no AI voice, fast. Source: Being Jewish with Jonah Platt,
# "He ESCAPED Yemen to Pursue Interfaith Friendship in the USA" (YouTube 6GcgvDlkEH4, 62:29). Moment from the full transcript
# (_podcast-moments-2026-11-26/slate/CLIP-SHEET.md, #2) + the evacuation payoff (2202.6-2214.9). Honesty gate: chronological,
# his meaning kept; "13 days" is the number he says HERE (he says 15 elsewhere) so only 13 goes on screen.
SRC = "C:/Users/taldo/Downloads/videos to edit/system/projects/podcast-slate/raw/6GcgvDlkEH4.mp4"
CROPS = {"t": "crop=500:889:1240:150",        # two-shot: tight on Mohammed (face x ~1480, y ~380; stills 2009/2146/2190/2210)
         "c": "crop=608:1080:770:0"}          # his close-up: face x ~1050-1100 (still 2101 on a grid); was x 1060, which cut his face off the left edge
LEVEL = True
PIECES = [
    (2007.50, 2010.72, "t"),     # So while I was hiding, I actually was hiding in the bathroom
    (2011.26, 2020.84, "t", 0.2),     # because I felt it to be the safest area ... [JONAH] How long are we talking that you're hiding in a bathroom? 13 days.
    (2100.24, 2109.85, "c"),     # And I breathed and then I had this idea, I say like, why don't I post about it on Facebook? Maybe there's someone who can help me out,
    (2109.89, 2112.46, "t"),     # maybe there's someone who can evacuate me
    (2112.50, 2117.56, "c"),     # and I get back to Sana'a, that was my dream. Okay, but the people who respond is people who I met in conferences, from Bosnia to Jordan
    (2118.16, 2123.20, "c"),     # to different other conferences. They don't know each other, the four of them.
    (2145.28, 2148.30, "t", 0.15),     # [JONAH] Three Jews and a Christian? Three Jews and one Christian.
    (2182.34, 2195.84, "t"),     # The four of them, they didn't know anything about Yemen ... But because they believed in me ... they didn't give up.
    (2202.62, 2206.18, "c"),     # And they were able to do eventually a military operation
    (2206.22, 2208.94, "c"),     # and I was evacuated with another 100 Yemeni
    (2209.12, 2211.40, "c", 0.15),     # by the Indian Navy.
    (2213.70, 2214.86, "c", 0.4),     # I crossed the Red Sea.          ("and I sailed actually on bus over" dropped: unclear)
]
FIX = [(16.4, "you", "I"), (22.8, "Salah.", "Sana'a.")]
NAME = (0.4, "MOHAMMED AL SAMAWI", "FROM YEMEN")
HEADLINE = "TAUGHT TO HATE JEWS|3 JEWS AND A CHRISTIAN SAVED HIM"
KEYS = {"bathroom", "13", "facebook", "evacuate", "conferences", "christian", "yemen", "believed", "military", "navy", "sea"}
FACE = "50% 30%"
B = "C:/Users/taldo/Downloads/videos to edit/system/projects/podcast-mohammed/broll/"
S = "C:/Users/taldo/Downloads/videos to edit/system/projects/ai-story-al-samawi/v1/photos/"
AI = "ILLUSTRATION &middot; AI IMAGE"
OVER = [
    (2007.50, 2010.72, "photo", {"img": S + "g_hide.jpg", "tag": AI}),                              # "hiding in the bathroom"
    (2019.40, 2020.84, "count", {"to": 13, "suffix": "", "label": "DAYS IN HIDING"}),              # "13 days."
    (2101.00, 2105.60, "photo", {"img": B + "g_p.jpg", "tag": AI}),                                 # "post about it on Facebook"
    (2112.50, 2114.30, "photo", {"img": S + "sanaa.jpg", "tag": "SANA'A, YEMEN"}),                 # "get back to Sana'a"
    (2145.28, 2148.30, "card", {"key": "CHRISTIAN"}),                                               # "Three Jews and one Christian"
    (2183.90, 2187.60, "photo", {"img": S + "rescuers.jpg", "tag": "WITH HIS FOUR RESCUERS &middot; AISH.COM"}),          # "the four of them ... barely know me"
    (2206.22, 2214.86, "photo", {"img": B + "g_n.jpg", "tag": AI}),                                 # "evacuated ... by the Indian Navy ... the Red Sea"
]
MUSIC = "house"
