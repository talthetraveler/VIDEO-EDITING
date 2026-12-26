# Rabbi_Lost_Wallet_V2: the recipe of the cut. CUT = (clip, in, out) in seconds; SAY = the captions; see RECIPE.md
F = "A:/CLAUDE WORK/The_Social_Accords/Rabbi_Lost_Wallet_V1/Footage/"
OFF = {}; src = lambda k: (F + k + ".mp4", 0.0)
w = "wallet"
CUT = [(w, 1.45, 8.70), (w, 15.92, 19.55), (w, 22.30, 23.95), (w, 26.45, 32.15), (w, 73.48, 78.75), (w, 79.65, 86.12), (w, 137.85, 139.10), (w, 145.55, 150.95), (w, 161.40, 165.65), (w, 232.30, 238.0), (w, 262.95, 273.40), (w, 280.20, 288.2),
       (w, 307.83, 310.9), (w, 339.35, 357.60), (w, 359.20, 365.05), (w, 397.45, 403.08)]
WIDE, IN = (1.0, .5, .5), (1.15, .5, .42)
ZOOM = {4: IN, 6: IN, 8: IN, 10: IN, 12: IN, 15: IN}
SAY = {1: "excuse me sorry|I lost my wallet|and I don't have money|for the bus|and I was wondering|if you could help me|by any chance", 2: "how much is it?||I think it's around|like 20 shekels||20 shekels?", 3: "I can give you", 4: "but you can do|give it to charity|after that okay?||what do you mean?||you can give me|50 shekels?",
 5: "now I give you|I can give you|the money and go away|but I want you|to give it to others", 6: "so I'm giving you|and you'll be|my messenger|to put it to|another guy.|and that's how|we spread the goodness|in this world", 7: "but why did you|help me?", 8: "I see you as a Jew|and as a Jew|you're my brother",
 9: "if I wasn't Jewish|would you help me?||I do|I do", 10: "so if I see you|you ask me|I can give you|20 shekels.|this is maybe|my mission in my life", 11: "you have friends that are|Muslim and Christian?||definitely.|I have my best friends|in my phone||what do you mean?||they invited me|to their weddings|after they finished|this degree||and they're Muslim?||yes||really?||yes",
 12: "because if you show|respect to people|they'll show respect|back to you.|and I believe|that every man|is a creature of God.|so there's no way|I can hate anybody", 13: "the goodness|is stronger|than the bad",
 14: "well actually rabbi|I actually do have|money for the bus|and I want to give you|also money|for you to go do|some charity yourself|and then you could|go spread the light|to other people|who need it||wow amazing||I was doing|a social experiment|I just wanted to see||I was going|to do volunteering|so I put in there|the money||you volunteer?||yes",
 15: "we have a charity center|that we are|distributing food", 16: "alright rabbi|thank you so much||thank you|bye bye"}
NUM = {"20": "twenty", "50": "fifty"}
X = []
for i, (k, a, z) in enumerate(CUT, 1):
    d = round(z - a, 3); m = ZOOM.get(i, WIDE); X.append((f"S{i:02d}", k, a, d, k, a, [[0, *m], [d, *m]], {}, " / ".join(SAY.get(i, "").split("|")[:2])))
import json, os
_W = json.load(open(os.environ["TEMP"].replace("\\", "/") + "/claude/sa/new/w.json", encoding="utf8"))["words"]
CAPS = {}
for i, (k, a, z) in enumerate(CUT, 1):
    L = []
    for q in [q for q in _W if a - .05 <= q["start"] < z - .05]:
        s, e = max(a, q["start"]), min(z, max(q["end"], q["start"] + .12))
        if L and s - L[-1][1] < .35: L[-1][1] = max(e, L[-1][1])
        else: L.append([s, e])
    CAPS[f"S{i:02d}"] = [(round(s, 2), round(e, 2), "x") for s, e in L if e > s]
NOTE, CAPY, SNAP, HIDE, SFX = {}, {k: .667 for k in CAPS}, {}, {}, []
_t = lambda n: sum(z - a for k, a, z in CUT[:n - 1])
MUSIC = [("to_build_a_home","S01",0,2.8),("purity","S07",0,35),("see_you_again_instrumental","S14",1,25.0)]          # the song opens up on "you volunteer? yes"
LIFT = [[_t(16)+3.0, _t(16)+5.6, 1.6]]
