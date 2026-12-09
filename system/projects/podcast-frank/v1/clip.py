# Frank Meeink, PODCAST CLIP "Smart people can fake being dumb" (his own voice only). Tal 2026-11-26: find podcasts online for the
# slate people, choose the best moments, no AI voice, fast. Source: JLI, "How I Went From Being A Neo-Nazi To a Faithful Jew"
# (YouTube HjFjQxk5at4, 30:57). Moment picked from the full transcript (_podcast-moments-2026-11-26/slate/CLIP-SHEET.md, #1).
# Honesty gate: his meaning kept; he calls this "the final day", the clip only claims the day he got tired of his hate. No face is
# ever invented for Keith (his Jewish boss): hands and backs only.
SRC = "C:/Users/taldo/Downloads/videos to edit/system/projects/podcast-slate/raw/HjFjQxk5at4.mp4"
CROPS = {"c": "crop=608:1080:470:0"}          # face x 700-840 on every angle (stills 965/1080/1095/1110/1122/1175); the JLI logo (x~1760) is out
LEVEL = True
PIECES = [
    (963.40, 967.76, "c", 0.15),     # He says, as soon as I said I'll take the job, he goes, but I got to tell you, the dude that owns the company, he's a Jew.
    (1076.90, 1087.50, "c"),     # And one day I broke something and I went to Keith and I said ... I have a broken ego. It's why I'm in the neo-Nazis. But I secretly think I'm stupid.
    (1088.32, 1093.90, "c"),     # And so I broke something and I was like, oh, I'm so stupid, Keith. I'm so stupid. I'm so sorry.
    (1094.22, 1100.10, "c"),     # And he came over to me and he gripped me up and he said, stop saying you're stupid, you idiot. Clean it up and let's go.
    (1106.82, 1111.14, "c"),     # he says, Frank, I hate when you say you're stupid. He's like, you're one of the smartest people I ever met.
    (1118.16, 1127.02, "c", 0.2),     # And he told me these words ... Frank, smart people can fake being dumb, but dumb people can't fake being smart. You just are.
    (1169.72, 1171.24, "c"),     # And I remember I'm just walking home.
    (1171.90, 1184.60, "c"),     # As I'm walking home ... dude, you're so wrong ... Like we're always making exceptions for our hate.
    (1185.04, 1186.52, "c", 0.4),     # And I just got tired of it.
]
FIX = [(3.10, "to", "the"), (3.22, "do", "dude"), (3.36, "that.", "that owns the company,")]          # whisper on the cut heard "the dude that owns the company" as "to do that." (the full-episode transcript has it right)
NAME = (0.4, "FRANK MEEINK", "FORMER NEO-NAZI")
HEADLINE = "HE WAS A NEO-NAZI|HIS JEWISH BOSS CHANGED HIM"
KEYS = {"jew", "stupid", "idiot", "smartest", "dumb", "smart", "wrong", "hate", "tired"}
FACE = "50% 30%"
B = "C:/Users/taldo/Downloads/videos to edit/system/projects/podcast-frank/broll/"
AI = "ILLUSTRATION &middot; AI IMAGE"
OVER = [
    (1077.40, 1080.40, "photo", {"img": B + "g_marble.jpg", "tag": AI}),          # "one day I broke something"
    (1083.20, 1087.50, "photo", {"img": B + "g_neck.jpg", "tag": AI}),            # "a broken ego. It's why I'm in the neo-Nazis"
    (1094.22, 1098.40, "photo", {"img": B + "g_shoulder.jpg", "tag": AI}),        # "he came over to me and he gripped me up"
    (1121.60, 1127.02, "card", {"key": "DUMB"}),                                   # "smart people can fake being dumb ..."
    (1169.72, 1175.60, "photo", {"img": B + "g_walk.jpg", "tag": AI}),            # "I'm just walking home"
    (1180.90, 1184.60, "card", {"key": "HATE", "bg": "#1b1b1f", "fg": "#f2f2f2"}),          # "making exceptions for our hate"
]
MUSIC = "house"
