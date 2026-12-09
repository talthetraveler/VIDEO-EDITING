# Dr. Phil, PODCAST CLIP C3 "Why the world goes after the messenger" (his own voice only). Tal 2026-11-26: "make more podcast clips like
# these". Moment from the full transcript (_podcast-moments-2026-11-26/CLIP-SHEET.md, C3); no overlap with C2 (ends 659) or V2 (812+).
# Honesty gate: his meaning kept. Cut (a) 716.57-720.93 "It wasn't given to one prophet or in some dream" - heard as a dig at another
# faith's revelation, dropping it does not change his claim; (b) 743.35-762.67 his list of sins - elaboration.
# The show's OWN graphics fill half this range (title card 698-700.97, Torah b-roll 706.97-716.68 and 733.87-745.04, AI paintings marked
# "AI-GENERATED" 722.02-733.87): every one is covered by our own material, never shown. Crops stop above its ticker (y > 930).
SRC = "C:/Users/taldo/Downloads/videos to edit/system/projects/podcast-drphil/raw/-pyL58xD8EM.mp4"
CROPS = {"a": "crop=405:720:918:0",          # 700.97-706.97 framing: face x ~1120
         "b": "crop=405:720:843:0"}          # 716.68-722.02 and 762.86-777.84 framing: face x ~1040
LEVEL = True
ZOOM = 0.06
PIECES = [
    (698.90, 700.95, "a"),     # It's not about Israel. It's not about       (show title card: covered)
    (700.97, 706.95, "a"),     # the Jewish people doing anything wrong. It's about what the Jewish people stand for.
    (707.10, 716.62, "a", 0.15),     # As a Christian, I believe God gave the Jewish people the Torah, the Bible that Christianity stems from, and Islam too.   (show b-roll: covered)
    (720.95, 726.95, "b"),     # Scripture tells us it was given to the entire Jewish nation at Mount Sinai.
    (727.47, 733.40, "b", 0.1),     # 600,000 men and their families, and the Jewish people today are their descendants.     (show AI painting: covered)
    (733.93, 743.30, "b", 0.2),     # That Torah, that Bible came directly from God. It provided the moral clarity we all need to survive. And if you don't like what's in it, you blame the Jews.   (show b-roll: covered)
    (762.87, 769.30, "b"),     # There's no Jew in the world walking around saying, we're the chosen people and you need to change your ways.
    (770.10, 777.36, "b"),     # But because the Jews were God's messengers and you don't like God's message, you go after the messenger.
]
FIX = []
NAME = (0.6, "DR. PHIL McGRAW", "THE REAL STORY")
HEADLINE = "\"AS A CHRISTIAN, I BELIEVE...\"|WHY THEY GO AFTER THE JEWS"          # was 3 lines
KEYS = {"israel", "wrong", "christian", "torah", "sinai", "descendants", "god", "blame", "chosen", "messenger"}
FACE = "50% 32%"
B = "C:/Users/taldo/Downloads/videos to edit/system/projects/podcast-drphil/broll/"
I4 = "C:/Users/taldo/Downloads/videos to edit/system/projects/podcast-drphil/v4/img/"
MB = "C:/Users/taldo/Downloads/videos to edit/system/projects/podcast-mosab/broll/"
OVER = [
    (698.90, 700.97, "photo", {"img": I4 + "kotel.jpg", "tag": "WESTERN WALL, JERUSALEM &middot; RADOS&#321;AW BOTEV, CC BY 3.0 PL"}),          # "It's not about Israel."
    (707.10, 710.40, "card", {"key": "CHRISTIAN"}),                                                                    # "As a Christian, I believe God gave the Jewish people"
    (710.40, 712.65, "photo", {"img": B + "torah.jpg", "pos": "50% 50%", "tag": "TORAH SCROLL &middot; JACOB GUCKER, CC0"}),          # "the Torah, the Bible"
    (712.65, 715.25, "photo", {"img": I4 + "church.jpg", "pos": "50% 50%", "tag": "OKLAHOMA &middot; NYTTEND, PUBLIC DOMAIN"}),          # "that Christianity stems from"
    (715.25, 716.62, "photo", {"img": B + "wall_dome.jpg", "pos": "30% 40%", "tag": "JERUSALEM &middot; LEE THOMPSON, CC BY 3.0"}),          # "and Islam too"
    (722.00, 726.95, "photo", {"img": B + "sinai.jpg", "pos": "50% 50%", "tag": "MOUNT SINAI &middot; BERTHOLD WERNER, CC BY-SA 3.0"}),          # "the entire Jewish nation at Mount Sinai"
    (727.47, 730.20, "count", {"to": 600000, "suffix": "", "label": "MEN, AND THEIR FAMILIES"}),                     # "600,000 men and their families"
    (730.20, 733.40, "photo", {"img": MB + "g_shabbat.jpg", "tag": "ILLUSTRATION &middot; AI IMAGE"}),                # "the Jewish people today are their descendants"
    (733.93, 737.40, "photo", {"img": B + "torah2.jpg", "pos": "50% 50%", "tag": "TORAH SCROLLS &middot; DAVIDBENA, CC BY-SA 4.0"}),          # "That Torah, that Bible came directly from God."
    (737.40, 740.55, "card", {"key": "SURVIVE"}),                                                                      # "the moral clarity we all need to survive"
    (740.55, 743.30, "card", {"key": "BLAME", "bg": "#1b1b1f", "fg": "#f2f2f2"}),
    (775.38, 777.36, "card", {"key": "MESSENGER", "bg": "#1b1b1f", "fg": "#f2f2f2"}),                                 # "you go after the messenger" - the show cuts to ITS OWN title card here (775.41): ours covers it                                     # "if you don't like what's in it, you blame the Jews"
]
MUSIC = "house"
