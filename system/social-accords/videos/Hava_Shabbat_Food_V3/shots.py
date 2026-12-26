# Hava_Shabbat_Food_V3: the recipe of the cut. CUT = (clip, in, out) in seconds; SAY = the captions; see RECIPE.md
F = "A:/CLAUDE WORK/The_Social_Accords/Hava_Shabbat_Food_V1/Footage/"
OFF = {}; src = lambda k: (F + k + ".mov", 0.0)
CUT = [("0304", .90, 12.46), ("0305", 6.77, 14.64), ("0307", .0, 3.99), ("0307", 10.96, 24.33), ("0307", 70.12, 76.99), ("0307", 78.53, 80.97), ("0307", 92.22, 107.87), ("0308", 48.31, 56.92), ("0311", 3.09, 9.61),
       ("0315", 1.01, 5.02), ("0314", 1.02, 4.20), ("0317", 9.89, 12.42), ("0317", 16.62, 22.14), ("0317", 22.29, 23.94), ("0317", 25.44, 35.70), ("0317", 40.35, 46.40), ("0317", 47.45, 49.97), ("0317", 50.62, 52.61),
       ("0320", 4.76, 11.23), ("0323", .88, 7.95), ("0323", 16.50, 22.43), ("0323", 37.13, 43.20), ("0324", 10.55, 21.55)]
REEL = [0, 11.57, 19.44, 23.45, 36.81, 43.67, 46.10, 61.75, 70.17, 76.69, 80.70, 83.88, 86.40, 91.92, 93.57, 103.83, 109.88, 112.40, 114.39, 120.86, 127.93, 133.86, 140.03, 147.50]
ZOOM = {}                       # shot number -> (zoom, cx, cy); everything else is the full natural frame
SAY = {1: "Hi excuse me sorry|random question|where are you going?||I'm going to|take food for family|for Shabbat||what do you mean?||every Shabbat|we give families food|they wait for us",
 2: "wait you take|this motorbike?||of course||how old are you?||I'm 78||I think you're 50|let me help you|put this inside|here I'll help you",
 3: "and where are you from?||I'm from Yemen|but I was born in Israel", 4: "why do you do this?||because my parents|teach me to help people|because they suffer|in Yemen|I'm excited||what?||I'm excited||why are you excited?|what happened?",
 5: "and they came to Israel|and they suffer|because they didn't|have any language|they don't know Hebrew", 6: "they didn't have|any money?||no money",
 7: "why do you|help people?||because I grew up|in a family|and I saw|what it is|to be poor|and that's what|gives me the strength|to help people|in Israel|and that's what|I'm doing 40 years",
 8: "by any chance|can I come with you|and we can|deliver food|to someone in need?||yes you can come|and see it by yourself||I can come?||yeah", 9: "so this is|your Ferrari?||yes||how fast|do you drive?||no no no|I'm taking it easy",
 12: "hi how are you?|this is for you||yes thanks|very much", 13: "where are you from?||Israel||no but your family's|from where?||Yemen||oh you're from|Yemen also?||yeah", 14: "and what makes|you happy?",
 15: "people are good|to each other|helping each other||and what's your dream?||that everyone|will help each other|in Israel||and all over the world?||all over the world|of course", 16: "and what is|your message|to anyone|that has hate|inside of them?||hate doesn't help",
 17: "if you have a problem|solve the problem", 18: "hate doesn't solve|the problem", 19: "nice to meet you|I wish you success|and happiness|Shabbat shalom|she is like|an angel",
 20: "listen|I wanted to give you|this for Shabbat|and say thank you|so much|for letting me join you|with all my heart", 21: "you heard the story|when you're poor|you feel what it's|like to be hungry",
 22: "what is the hardest|thing you've|been through?||oh it's not easy", 23: "but we try to go on|and to put it aside|and to be happy|and to think positive|and that's it|that's life.|voila||you're amazing||so nice to meet you|thank you very much|thank you"}
X = []
for i, (k, a, z) in enumerate(CUT, 1):
    d = round(z - a, 3); m = ZOOM.get(i, (1.0, .5, .5)); X.append((f"S{i:02d}", k, a, d, k, a, [[0, *m], [d, *m]], {}, " / ".join(SAY.get(i, "ride").split("|")[:2])))
import json, os
_W = json.load(open(os.environ["TEMP"].replace("\\", "/") + "/claude/sa/pic/colour-ref-Dfkjpa7vk9u.json", encoding="utf8"))["words"]
CAPS = {}                       # where somebody talks, in clip seconds (for levelling the voices)
for i, (k, a, z) in enumerate(CUT, 1):
    w = [q for q in _W if REEL[i - 1] - .05 <= q["start"] < REEL[i] - .05]; o = a - REEL[i - 1]; L = []
    for q in w:
        s, e = max(a, q["start"] + o), min(z, max(q["end"], q["start"] + .12) + o)
        if L and s - L[-1][1] < .35: L[-1][1] = max(e, L[-1][1])
        else: L.append([s, e])
    CAPS[f"S{i:02d}"] = [(round(s, 2), round(e, 2), "x") for s, e in L if e > s]
NOTE, CAPY, SNAP, HIDE, SFX = {}, {k: .667 for k in CAPS}, {}, {}, []
CAPS["S23"] += [(18.1, 19.9, "x"), (20.1, 21.35, "x")]          # the hug: not in the posted reel's words
_t = lambda n: sum(z - a for k, a, z in CUT[:n - 1])
MUSIC = [("to_build_a_home","S01",0,2.8),("purity","S07",0,35),("see_you_again_instrumental","S12",0,2.0),("purity","S20",1,108)]
LIFT = [[_t(10), _t(12)-.1, 1.8], [_t(23)+7.6, _t(24)-.1, 1.6]]          # the music comes up on the ride and on the hug
