# Rawan Osman, PODCAST CLIP "The storekeeper's smile" (her own voice only). Tal 2026-11-26: "Yes, build them" (the slate clips).
# Source: Touro University, "Rawan Osman: I Was Taught to Hate Jews - Then I Met One" (YouTube z4SMHDf1YUQ, 47:15), a webcam inside
# a branded frame. Moment from the full transcript (_podcast-moments-2026-11-26/slate/CLIP-SHEET.md, #3). Honesty gate: her return
# to her room and her plan to lie about her wallet (1071-1119) are cut; "I went to pay" implies she came back, which she did.
# Nothing after 23:00 of this talk is ever used (political). No face is invented for the storekeeper: hands only.
SRC = "C:/Users/taldo/Downloads/videos to edit/system/projects/podcast-slate/raw/z4SMHDf1YUQ.mp4"
CROPS = {"w": "crop=436:776:670:84"}          # inside the webcam box (x 264-1656, y 77-864): her face x ~890, y ~380
LEVEL = True
ZOOM = 0.08
PIECES = [
    (1044.52, 1057.88, "w"),     # When I turned and I saw four religious Jewish men ... I had my first and last panic attack.
    (1062.40, 1070.62, "w", 0.2),     # I just left my shopping and my bag that had my passport and my wallet, and I stormed out of the store.
    (1119.78, 1124.92, "w", 0.2),     # I went to pay and the storekeeper asked me, where do you come from?
    (1142.70, 1154.64, "w"),     # I told him I'm half Syrian, half Lebanese, and he asked me pleasantly how long have you lived in the neighborhood ... I had just arrived today.
    (1155.64, 1156.62, "w", 0.2),     # And he smiled.
    (1158.36, 1170.78, "w"),     # He smiled and he continued talking. It was small talk. He helped me with my bags. And I knew from his smile that he understood exactly what happened earlier.
    (1172.12, 1178.98, "w", 0.3),     # And yet, instead of being offended, he allowed me to save face.
    (1183.24, 1190.90, "w", 0.4),     # That gentleman, on that afternoon, converted me from an enemy to an ally.
]
FIX = [(7.6, "pears", "peyot")]
NAME = (0.4, "RAWAN OSMAN", "RAISED IN SYRIA AND LEBANON")
HEADLINE = "RAISED TO HATE JEWS|ONE SHOPKEEPER CHANGED HER"
KEYS = {"jewish", "panic", "passport", "wallet", "store", "syrian", "lebanese", "smiled", "bags", "face", "enemy", "ally"}
FACE = "50% 35%"
B = "C:/Users/taldo/Downloads/videos to edit/system/projects/podcast-rawan/broll/"
AI = "ILLUSTRATION &middot; AI IMAGE"
OVER = [
    (1045.30, 1052.80, "photo", {"img": B + "g_men.jpg", "tag": AI}),                     # "four religious Jewish men ... black hats"
    (1062.40, 1068.60, "photo", {"img": B + "g_basket.jpg", "tag": AI}),                  # "I just left my shopping and my bag ... passport ... wallet"
    (1119.78, 1122.40, "photo", {"img": B + "synagogue.jpg", "tag": "STRASBOURG &middot; AVISHAI TEICHER, CC BY-SA 4.0"}),          # back in the Jewish quarter of Strasbourg
    (1161.60, 1166.00, "photo", {"img": B + "g_bags.jpg", "tag": AI}),                    # "small talk. He helped me with my bags"
    (1186.60, 1190.90, "card", {"key": "ALLY"}),                                           # "from an enemy to an ally"
]
MUSIC = "house"
