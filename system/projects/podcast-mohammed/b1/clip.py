# Mohammed Al Samawi, PODCAST CLIP B "Abraham ran after him" (his own voice only). Tal 2026-11-26: "make more podcast clips like these".
# Source: Being Jewish with Jonah Platt, YouTube 6GcgvDlkEH4 - his closing answer (_podcast-moments-2026-11-26/slate/CLIP-SHEET.md, #5).
# Honesty gate: he tells it as a traditional STORY ("It says one day..."), a folk parable (Sa'di, Jewish retellings), NOT a Quran or Torah
# verse - no caption, headline or picture labels it scripture. Removed: "he loves hospitality ... opening his house every day" (3618-3632)
# and "he come inside and they start chatting ... eating, and before eating" (3636.5-3641.4): small, no change of meaning.
# No face is ever given to Abraham, the stranger or God: places, bread, fire, sky, a card. Real photos are credited; AI ones say so.
# Camera (scene cuts 3625.02, 3632.33, 3653.48, 3679.04, 3705.30): close 'c' (face x ~1080-1160), two-shot 't' 3653.48-3679.04 (him x ~1680).
SRC = "C:/Users/taldo/Downloads/videos to edit/system/projects/podcast-slate/raw/6GcgvDlkEH4.mp4"
CROPS = {"c": "crop=608:1080:820:0",
         "t": "crop=500:889:1420:20"}
LEVEL = True
PIECES = [
    (3613.98, 3618.75, "c", 0.15),     # But also there's a story of Ibrahim that I really love, and that's why I created Abrahamic House.
    (3632.36, 3636.56, "c"),     # And one day he saw someone. He said, like, come, come with me, like, you know, let's break the bread together.
    (3641.42, 3653.30, "c"),     # Abraham said, let's pray to God. And the man said, like, okay. So he go to the fire and he start pray to the fire. And Abraham was angry ... Oh, I worship fire.
    (3653.50, 3678.95, "t"),     # Abraham was like, how could I bring someone to my home who doesn't believe in God and give him food. Get away from my house ... you rejected to give him food
    (3679.44, 3705.40, "c", 0.4),     # Abraham realized God doesn't want you to denounce someone because he's different ... share meals together.
]
FIX = [(26.9, "giving", "give him")]          # he says "and give him food"
NAME = (0.4, "MOHAMMED AL SAMAWI", "FROM YEMEN")
HEADLINE = "THE STORY THAT MADE HIM|OPEN HIS HOUSE TO EVERYONE"
KEYS = {"ibrahim", "abraham", "abrahamic", "bread", "god", "fire", "angry", "house", "food", "different", "street", "meals"}
FACE = "50% 30%"
B = "C:/Users/taldo/Downloads/videos to edit/system/projects/podcast-mohammed/broll/"
AI = "ILLUSTRATION &middot; AI IMAGE"
OVER = [
    (3616.70, 3618.75, "card", {"key": "ABRAHAMIC"}),                                                                   # "that's why I created Abrahamic House"
    (3632.36, 3636.56, "photo", {"img": B + "bread.jpg", "pos": "50% 40%", "tag": "BEDOUINS MAKING BREAD &middot; FLORIAN PRISCHL, CC BY-SA 3.0"}),          # "let's break the bread together"
    (3644.90, 3647.50, "card", {"key": "FIRE", "bg": "#4a2209", "fg": "#ffb347"}),          # ember brown: the first #160c06 counted as a BLACK screen (blackcheck 12.7-15.2 s)                                      # "So he go to the fire and he start pray to the fire"
    (3660.40, 3662.30, "card", {"key": "HOUSE", "bg": "#1b1b1f", "fg": "#f2f2f2"}),                                     # "Get away from my house."
    (3662.70, 3665.60, "photo", {"img": B + "wadirum.jpg", "pos": "50% 50%", "tag": "THE DESERT &middot; IRINA ALEXANDRA S., CC BY-SA 4.0"}),          # "the man left the house"
    (3665.60, 3668.75, "photo", {"img": "C:/Users/taldo/Downloads/videos to edit/system/projects/podcast-rick/broll/g_sky.jpg", "tag": AI}),          # "And God talked to Abraham. He said, how dare you?"
    (3668.75, 3671.60, "count", {"to": 50, "suffix": "", "label": "YEARS, AND MORE"}),                                  # "not worshiping me for 50 years and more"
    (3683.30, 3687.60, "card", {"key": "DIFFERENT"}),                                                                   # "to denounce someone because he's different from you, doesn't believe the same way"
    (3692.60, 3694.25, "card", {"key": "AGAIN"}),          # "inviting him again to the house" (the tent photo was a NIGHT shot, two-thirds black sky: dropped)
    (3701.00, 3705.40, "photo", {"img": "C:/Users/taldo/Downloads/videos to edit/system/projects/podcast-luai-ahmed/broll/g_family.jpg", "tag": AI}),          # "live in the house in a way that we can share meals together"
]
MUSIC = "house"
