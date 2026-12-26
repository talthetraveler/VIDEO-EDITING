# Former_Neo_Nazi_V3: the recipe of the cut. CUT = (clip, in, out) in seconds; SAY = the captions; see RECIPE.md
F = "A:/CLAUDE WORK/The_Social_Accords/Former_Neo_Nazi_V2/Footage/"
OFF = {}; src = lambda k: (F + k + ".mp4", 0.0)
CUT = [("a", 34.45, 36.62), ("a", 2.25, 12.45), ("a", 32.5, 36.62), ("a", 49.2, 54.87), ("a", 56.3, 66.1), ("a", 86.75, 98.6), ("a", 101.75, 111.4), ("a", 111.95, 128.75), ("a", 136.05, 142.95), ("c", 1.84, 11.2), ("d", 18.7, 26.75), ("d", 43.7, 58.2)]
ZOOM = {1: (1.15, 0.5, 0.45), 3: (1.15, 0.5, 0.45), 7: (1.12, 0.5, 0.45)}
SAY = {1: "I'm actually|a former neo-Nazi",
 2: "hey man|excuse me sorry|where are you from?||Milwaukee Wisconsin||nice to meet you bro.|I love your jacket||thank you.|I'm all about gratitude.|nothing says it|like Baruch Hashem||I love that man",
 3: "so what are you doing|in Israel?||I'm actually|a former neo-Nazi",
 4: "wait you're a former|neo-Nazi?||I am a former|neo-Nazi||do you mind if|I walk with you|and hear your story?||yeah absolutely",
 5: "tell me your story man||when I was 16 years old|I was like|a really rebellious kid|I just like|to break things|and shock people||yeah||and nothing|shocks people|like a swastika",
 6: "when you're a neo-Nazi|you hate|not only everyone|who doesn't look like you|but everyone|who doesn't think like you.|and you especially|blame Jews|for everything wrong|with the world||wait so you hated Jews|and now you're in Israel?||absolutely",
 7: "the kicker is though|it was the light|that Jewish people|shined upon the world|that helped me get out|of the neo-Nazi movement.|and every day|I'm grateful for that||tell me how did|that happen man",
 8: "I had a boss|and rather than fire me|for wearing a swastika|to work|he was a Jewish man|who had lost family|in the Holocaust|he said|ah he's a good kid|he's just going|through a phase.|and his kindness|like blew my mind",
 9: "his kindness|changed the course|of my life.|and today I help|get other kids out of|neo-Nazi groups",
 10: "so you used to be|a neo-Nazi.|now you are in Israel|and you have friends|that are Jewish|you have friends|that are black|you have friends|that are gay?||absolutely.|and they all|make my life|a much richer experience",
 11: "I'm having the best time|of my life.|and honestly|I'm madly in love|with Israel.|I can't wait|to come back||yo welcome home man||thanks brother||this is your home",
 12: "hate is addictive|but it can|be prevented|and kindness is|much stronger||love wins man||always.|there you go||oh that's what you got?|I love that man.|love wins.|let's go"}
PUSH = {}
X = []
for i, (k, a, z) in enumerate(CUT, 1):
    d = round(z - a, 3); m = ZOOM.get(i, (1.0, .5, .5)); X.append((f"S{i:02d}", k, a, d, k, a, PUSH.get(i, [[0, *m], [d, *m]]), {}, " / ".join(SAY.get(i, "").split("|")[:2])))
import json, os
CAPS = {"S01": [[34.64, 36.28, "x"]], "S02": [[2.52, 4.32, "x"], [5.04, 12.45, "x"]], "S03": [[32.64, 34.06, "x"], [34.64, 36.28, "x"]], "S04": [[49.3, 54.8, "x"]], "S05": [[56.36, 66.1, "x"]], "S06": [[87.02, 98.56, "x"]], "S07": [[102.12, 107.74, "x"], [108.42, 111.3, "x"]], "S08": [[112, 115.16, "x"], [115.86, 125.26, "x"], [126.08, 128.75, "x"]], "S09": [[136.16, 142.95, "x"]], "S10": [[2.82, 11.2, "x"]], "S11": [[18.8, 24.76, "x"], [25.12, 26.62, "x"]], "S12": [[43.82, 53.58, "x"], [55.38, 58.2, "x"]]}          # where somebody talks (seconds in the clip); measured from the word times
NOTE, CAPY, SNAP, HIDE, SFX = {}, {k: .667 for k in CAPS}, {}, {}, []
_t = lambda n: sum(z - a for k, a, z in CUT[:n - 1])
MUSIC = [("purity","S01",0,35),("to_build_a_home","S08",1,2.8),("see_you_again_instrumental","S10",0,14.6)]          # the chorus (40 s in the song) lands where they hug
LIFT = [[_t(11)+4.6, _t(12)-.2, 1.6], [_t(12)+8.2, _t(12)+14.5, 1.6]]
