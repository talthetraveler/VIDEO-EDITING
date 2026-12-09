# V1 2026-11-24. Luai Ahmed, "I Hated Jews. Then I Met Them" (StandWithUs conference, Las Vegas; YouTube B95GLmguSZM).
# PODCAST CLIP (formats/podcast-clip.md). Shape: who he was -> the visit that changed it -> what he learned -> his message.
# His chant/imams lines (48-57), the Oct 7 celebration line (102-110) and every "radical Islam" passage are left out: Social Accords
# never blames a people or a faith; the clip keeps his own turn and his own message in his own words.
# One conference stage, two cameras: wide (bright blue wall) and a dark close side angle (41-47.5, 145.1-151.3, 613-618).
# Face x measured on stills (work/csheet.jpg) in the 1280x720 source; full-height 9:16 crop is 405 px wide.
LEVEL = True          # 2026-11-26: rebuilt in the new podcast level (Tal: "fix the other ones and re-upload them")
SRC = "A:/CLAUDE WORK/luai/src.mp4"
P = "C:/Users/taldo/Downloads/videos to edit/system/projects/carousels/luai-ahmed/photos/"
CROPS = {"d1": "crop=405:720:430:0",     # dark close angle, face x ~600-670
         "d2": "crop=405:720:350:0",     # dark close angle 145-151: face drifts 420 -> 590, so centred on ~550
         "d3": "crop=405:720:420:0",     # dark close angle 613-618, profile, face x ~560-640
         "w": "crop=405:720:430:0",      # wide stage, face x ~600-680
         "w2": "crop=405:720:340:0"}     # wide stage 125.5-130.5: he steps left, face x ~480-600
PIECES = [
    (41.62, 47.80, "d1"),      # I used to be a hardcore anti-Zionist. I used to be deeply anti-Semitic.
    (111.55, 115.05, "w"),     # I decided to visit Israel for the first time.
    (115.55, 124.95, "w"),     # And once I did visit Israel and spent quite some time there, I learned that the Jewish community and Israelis were desperate for peace.
    (125.50, 130.55, "w2"),    # That the vast majority of Jews and Israelis do not want war with us.
    (130.74, 131.98, "w"),     # They want peace,
    (136.65, 143.85, "w"),     # That is something that no one had ever told me, until I went to Israel myself to see the truth.
    (145.10, 151.35, "d2"),    # I then took it upon myself to try to hammer this newfound truth to my friends and family members.
    (613.04, 617.88, "d3"),    # And today I stand here as a Yemeni who was taught to hate Jews,
    (623.45, 626.95, "w"),     # Jews and Israel are not our enemies.
]
NAME = (0.4, "LUAI AHMED", "STANDWITHUS CONFERENCE &middot; LAS VEGAS")
HEADLINE = "TAUGHT TO HATE JEWS IN YEMEN|THEN HE WENT TO ISRAEL"
KEYS = {"israel", "peace", "truth", "enemies", "yemeni", "hammer"}
LB = "C:/Users/taldo/Downloads/videos to edit/system/projects/podcast-luai-ahmed/broll/"
AI_ = "ILLUSTRATION &middot; AI IMAGE"
OVER = [
    (42.20, 47.80, "photo", {"img": LB + "g_laptop.jpg", "tag": AI_}),          # "I used to be a hardcore anti-Zionist ... deeply anti-Semitic" (2026-11-26: more B-roll for the new level)
    (125.50, 130.55, "photo", {"img": LB + "g_beach.jpg", "tag": AI_}),         # "the vast majority of Jews and Israelis do not want war with us"
    (145.10, 150.75, "photo", {"img": LB + "g_family.jpg", "tag": AI_}),        # "hammer this newfound truth to my friends and family members"
    (623.45, 626.95, "card", {"key": "ENEMIES"}),                                 # "Jews and Israel are not our enemies"
    (112.50, 114.95, "photo", {"img": LB + "bgu1.jpg", "pos": "16% 45%",
                               "tag": "ARRIVALS, BEN GURION AIRPORT &middot; DJAMPA, CC BY-SA 4.0"}),          # "I decided to visit Israel for the first time" - Tal 2026-11-26: not a little picture of him, show the arrival ("it should actually explain")
    (140.15, 143.85, "photo", {"img": LB + "rothschild.jpg", "pos": "62% 50%",
                               "tag": "ROTHSCHILD BOULEVARD, TEL AVIV &middot; RAKOON, CC0"}),          # "until I went to Israel myself to see the truth" - ordinary life there
    (116.88, 119.66, "geo", {"box": (-15, 70, 5, 62), "view0": (25, 40, 70), "view1": (35.0, 31.5, 5.2),
                             "hl": [("countries.geojson", "NAME", "Israel")], "labels": [("ISRAEL", 33.4, 32.5, 80)]}),          # "Israel and spent quite some time there"
    (614.86, 616.50, "geo", {"box": (-15, 70, 5, 62), "view0": (25, 40, 70), "view1": (47.0, 16.0, 3.6),
                             "hl": [("countries.geojson", "NAME", "Yemen")], "labels": [("YEMEN", 47.5, 15.6, 80)]}),          # "a Yemeni"
]
FIX = []
MUSIC = "house"
