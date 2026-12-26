# Druze_Peace_Leader_V2: the recipe of the cut. CUT = (clip, in, out) in seconds; SAY = the captions; see RECIPE.md
F = "A:/CLAUDE WORK/The_Social_Accords/Druze_Peace_Leader_V1/Footage/"
OFF = {}; src = lambda k: (F + k + ".mp4", 0.0)
CUT = [("a", 0.62, 8.5), ("a", 16.8, 23.45), ("a", 38.45, 45.75), ("a", 50.95, 57.95), ("a", 58.35, 67.55), ("b", 0.95, 15.68), ("b", 26.4, 37.2), ("b", 42.6, 50.0), ("b", 51.85, 53.6), ("b", 53.6, 55.72), ("b", 66.0, 69.72), ("b", 69.72, 74.55), ("b", 79.95, 84.6), ("a", 121.08, 129.75), ("a", 130.6, 137.42), ("a", 149.0, 158.1), ("b", 84.75, 87.2)]
ZOOM = {2: (1.12, 0.48, 0.5), 4: (1.12, 0.48, 0.5), 15: (1.12, 0.48, 0.5)}
SAY = {1: "wait so you are a Druze|living in Israel?||I'm Druze|who was born in Israel.|I was born here.|this is my village.|this is my homeland",
 2: "actually I studied|my religion|in the south of Lebanon|since 1985||wait so you studied|in Lebanon?", 3: "I met my wife|in the south of Lebanon.|I married from Lebanon|and we live together|here in Israel",
 4: "and my wife today|is not able|to visit her parents|because the border|is closed since 2000|until now", 5: "wait so your wife|hasn't been able|to go back to Lebanon|to see her family?||26 years.|26 years my wife|did not meet|her parents||wow",
 6: "so I'm Jewish|you're Druze|and your mission|is to bring peace|to the world.|how are you doing it?||first of all|it's my dream.|I always|always I preach|for peace for love|and for mutual respect|in the world",
 7: "I see here|you've met people|from all the religions?||yes all the|religious leaders|around the world.|I meet and I fly|every month|to meet to discuss|and to preach for peace|and for love",
 8: "so you met Pope Francis?||yes I met Pope Francis|three times|in the Vatican|and he invited me|to discuss with him", 9: "and who is this?", 10: "Shlomo Amar.|Rabbi Shlomo Amar", 11: "and the patriarch|here in Jerusalem",
 12: "the mufti of Jordan|Sheikh Abdul Karim|Khasawneh|is the mufti of Jordan", 13: "so you meet Muslims|Jews Christians|everything?||all the leaders",
 14: "if we can really succeed|to raise our children|to love each other|and to respect|each other|we can achieve|the real peace", 15: "people think|Muslims and Jews|are not similar.|what would you|tell them?||they are similar.|and they are brothers|and they are cousins",
 16: "we believe in one God.|one father|for all of us||whether you|call it Allah|or I call it Hashem|at the end|of the day man||the same|the same God", 17: "man you're the best||thank you|thank you"}
VID = {10: "p1", 11: "p3"}
X = []
for i, (k, a, z) in enumerate(CUT, 1):
    d = round(z - a, 3); m = ZOOM.get(i, (1.0, .5, .5)); v = VID.get(i); X.append((f"S{i:02d}", v or k, 0.2 if v else a, d, k, a, ([[0, 1.0, .5, .5], [d, 1.07, .5, .42]] if v else [[0, *m], [d, *m]]), {}, " / ".join(SAY.get(i, "").split("|")[:2])))
import json, os
CAPS = {"S01": [[0.68, 8.5, "x"]], "S02": [[16.9, 23.45, "x"]], "S03": [[38.86, 45.75, "x"]], "S04": [[51.28, 57.95, "x"]], "S05": [[58.36, 62.66, "x"], [63.02, 67.22, "x"]], "S06": [[1.1, 15.68, "x"]], "S07": [[26.56, 37.2, "x"]], "S08": [[42.66, 50.0, "x"]], "S09": [[51.94, 53.6, "x"]], "S10": [[53.82, 55.52, "x"]], "S11": [[66.3, 69.72, "x"]], "S12": [[69.96, 74.55, "x"]], "S13": [[80.06, 84.6, "x"]], "S14": [[121.26, 129.52, "x"]], "S15": [[130.66, 137.42, "x"]], "S16": [[149.12, 158.1, "x"]], "S17": [[85.46, 87.2, "x"]]}          # where somebody talks (seconds in the clip); measured from the word times
NOTE, CAPY, SNAP, HIDE, SFX = {}, {k: .667 for k in CAPS}, {}, {}, []
_t = lambda n: sum(z - a for k, a, z in CUT[:n - 1])
MUSIC = [("to_build_a_home","S01",0,2.8),("purity","S06",0,35),("see_you_again_instrumental","S14",1,27.5)]          # the song opens up on "they are brothers, they are cousins"
LIFT = [[_t(5)+6.9, _t(6)-.1, 1.5], [_t(17)+.8, _t(18), 1.7]]
