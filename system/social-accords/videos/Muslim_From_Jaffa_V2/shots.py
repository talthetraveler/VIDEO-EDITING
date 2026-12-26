# Muslim_From_Jaffa_V2: the recipe of the cut. CUT = (clip, in, out) in seconds; SAY = the captions; see RECIPE.md
F = "A:/CLAUDE WORK/The_Social_Accords/Muslim_From_Jaffa_V1/Footage/"
OFF = {}; src = lambda k: (F + k + ".mp4", 0.0)
CUT = [("a", 1.42, 3.28), ("a", 3.28, 4.98), ("a", 5.05, 6.78), ("a", 6.78, 8.04), ("a", 9.47, 10.75), ("a", 11.05, 14.2), ("a", 17.65, 21.0), ("a", 50.46, 53.5), ("a", 53.57, 57.07), ("e", 0.0, 3.35), ("e", 3.5, 6.33), ("e", 9.35, 12.0), ("a", 22.72, 25.55), ("a", 25.92, 28.3), ("a", 28.3, 29.58), ("a", 34.98, 36.2), ("a", 36.52, 38.35), ("a", 38.35, 40.5), ("a", 41.92, 43.2), ("a", 81.8, 87.8), ("a", 95.22, 99.42), ("c", 2.95, 5.6), ("c", 6.52, 8.8), ("f", 14.25, 18.72), ("i", 0.0, 2.9)]
ZOOM = {1: (1.75, 0.63, 0.49), 2: (1.75, 0.33, 0.5), 3: (1.75, 0.63, 0.49), 4: (1.75, 0.33, 0.5), 5: (1.75, 0.63, 0.49), 6: (1.75, 0.33, 0.5), 7: (1.75, 0.33, 0.5), 8: (1.75, 0.63, 0.49), 9: (1.75, 0.33, 0.5), 10: (1.6, 0.68, 0.335), 11: (1.6, 0.31, 0.335), 12: (1.6, 0.31, 0.335), 13: (1.12, 0.5, 0.47), 14: (1.12, 0.5, 0.47), 15: (1.4, 0.46, 0.5), 16: (1.75, 0.33, 0.5), 17: (1.12, 0.5, 0.47), 19: (1.12, 0.5, 0.47), 20: (1.6, 0.31, 0.43), 21: (1.6, 0.31, 0.43), 22: (1.6, 0.68, 0.5), 23: (1.6, 0.24, 0.5)}
SAY = {1: "excuse me|hey are you Jewish?", 2: "no I'm Muslim||you're Muslim?||yeah", 3: "do you think|Jews and Muslims|are similar?", 4: "of course|we're cousins", 5: "what do we have|in common?",
 6: "I think we are both|like to give", 7: "worshiping|the same God.|one God", 8: "what about giving|to charity?|we have something|called tzedaka.|what do you guys have?", 9: "we have a zakat|it's very similar",
 10: "in Judaism|we also have Abraham|we have Moses.|you guys have those also?", 11: "of course.|they are the same for us|they are also for us", 12: "we respect them|as we respect|our prophet Muhammad",
 13: "do you guys fast?|we fast a couple times|a year", 14: "30 days|you on Kippur||yes sir", 15: "we live together|actually here", 16: "I'm from Jaffa", 17: "so we live|all together there", 18: "we have mosques|we have synagogues|we have all this stuff",
 19: "for us it was never|an issue", 20: "I was never thinking|he's Jewish|I'm Muslim|he's Christian.|so it was like|we're human beings", 21: "you can worship|whatever you want.|I respect you|that's it",
 22: "what can we do|to bring more kindness|and positivity|to the world?", 23: "just you have to|interview more people|like me", 24: "I have a coffee shop|over there|you can come and visit|welcome guys||awesome thank you so much", 25: "salam brother"}
VID = {17: ("p1",), 18: ("p2",)}
WHIP = {2: -1, 3: 1, 4: -1, 9: -1, 11: -1}        # shot: which way the camera swipes INTO it (-1 = to the man on the left)
CARDS = [(5, 7, "WHAT DO WE HAVE\nIN COMMON?"), (8, 9, "DO YOU BOTH\nGIVE TO CHARITY?"), (10, 12, "ABRAHAM AND MOSES?"), (13, 14, "DO YOU FAST?"), (22, 23, "HOW DO WE BRING\nMORE KINDNESS?")]
X = []
for i, (k, a, z) in enumerate(CUT, 1):
    d = round(z - a, 3); m = ZOOM.get(i, (1.0, .5, .5)); v = VID.get(i); q = {"wi": WHIP.get(i, 0), "wo": WHIP.get(i + 1, 0)}
    X.append((f"S{i:02d}", v[0] if v else k, 0.2 if v else a, d, k, a, [[0, 1.0, .5, .5], [d, 1.05, .5, .5]] if v else [[0, *m], [d, m[0] * 1.03, m[1], m[2]]], q, " / ".join(SAY.get(i, "").split("|")[:2])))
import json, os
CAPS = {"S01": [[1.68, 3.28, "x"]], "S02": [[3.6, 4.98, "x"]], "S03": [[5.32, 6.78, "x"]], "S04": [[7.08, 8.04, "x"]], "S05": [[9.47, 10.75, "x"]], "S06": [[11.34, 14.2, "x"]], "S07": [[17.68, 21.0, "x"]], "S08": [[50.76, 53.5, "x"]], "S09": [[53.84, 57.07, "x"]], "S10": [[0.0, 3.35, "x"]], "S11": [[3.66, 6.33, "x"]], "S12": [[9.35, 12.0, "x"]], "S13": [[22.92, 25.55, "x"]], "S14": [[26.26, 28.3, "x"]], "S15": [[28.46, 29.58, "x"]], "S16": [[35.24, 36.2, "x"]], "S17": [[36.82, 38.35, "x"]], "S18": [[38.38, 40.5, "x"]], "S19": [[42.12, 43.2, "x"]], "S20": [[81.86, 87.8, "x"]], "S21": [[95.34, 98.98, "x"]], "S22": [[3.2, 5.48, "x"]], "S23": [[6.6, 8.8, "x"]], "S24": [[14.42, 18.72, "x"]], "S25": [[0.0, 1.44, "x"]]}          # where somebody talks (seconds in the clip); measured from the word times
NOTE, CAPY, SNAP, HIDE, SFX = {}, {k: .667 for k in CAPS}, {}, {}, [(f"S{i:02d}", -.14, "swish", .10) for i in WHIP] + [("S17", -.05, "pop", .08), ("S18", -.05, "pop", .08)]
_t = lambda n: sum(z - a for k, a, z in CUT[:n - 1])
MUSIC = [("purity","S01",0,35),("see_you_again_instrumental","S16",1,24.5)]          # the song opens up on "you can worship whatever you want, I respect you"
LIFT = [[_t(25), _t(26)-.1, 1.7]]
