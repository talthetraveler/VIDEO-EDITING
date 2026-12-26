# Religious_Jew_and_Muslim_V2: the recipe of the cut. CUT = (clip, in, out) in seconds; SAY = the captions; see RECIPE.md
F = "A:/CLAUDE WORK/The_Social_Accords/Religious_Jew_and_Muslim_V1/Footage/"
OFF = {}; src = lambda k: (F + k + ".mp4", 0.0)
CUT = [("a", 7.95, 9.95), ("a", 10.48, 11.9), ("a", 12.05, 13.4), ("a", 14.2, 16.8), ("a", 17.3, 18.95), ("a", 20.4, 24.1), ("a", 116.85, 118.75), ("a", 119.15, 125.95), ("a", 126.15, 128.2), ("a", 128.58, 131.55), ("a", 134.4, 139.33), ("a", 33.74, 40.05), ("a", 40.38, 44.4), ("a", 44.55, 49.5), ("a", 52.58, 57.5), ("a", 57.65, 66.8), ("a", 83.78, 86.1), ("a", 205.62, 210.2), ("a", 210.2, 213.4)]
ZOOM = {1: (1.9, 0.71, 0.545), 2: (1.9, 0.27, 0.47), 4: (1.9, 0.71, 0.545), 5: (1.9, 0.71, 0.545), 6: (1.9, 0.27, 0.47), 8: (1.9, 0.75, 0.53), 10: (1.9, 0.27, 0.46), 11: (1.55, 0.30, 0.44), 12: (1.9, 0.71, 0.545), 13: (1.9, 0.71, 0.545), 14: (1.9, 0.27, 0.47), 16: (1.9, 0.71, 0.545), 17: (1.9, 0.27, 0.47), 18: (1.9, 0.27, 0.47)}
SAY = {1: "I am a|religious Jew",
 2: "I'm a religious|Muslim",
 3: "what makes you|guys similar?",
 4: "I would say that|we believe|in one God",
 5: "we believe|in justice",
 6: "we are the children|of Abraham.|and that|will unite us",
 7: "what is your favorite part|about his religion?",
 8: "I'm very happy|that there is|a religion|who spreads|the unity of God|in the world",
 9: "what is your favorite part|about his religion?",
 10: "the recognition of us|Ishmael",
 11: "they recognize us.|they recognize|my prophet.|they recognize Islam.|they recognize|the Quran",
 12: "in the Bible|it is said that|Abraham will be|a blessing.|he will establish|a nation",
 13: "that will be|a blessing|for all the nations|of the world",
 14: "prophet Muhammad|said that Moses|is my brother.|therefore|the Jews are|your brothers",
 15: "people think|Muslims and Jews|cannot live together.|what would be|your message|to these people?",
 16: "we believe that|we are one family.|and the problems|inside of family|can be solved|very easily|if you want",
 17: "but the differences|have united us",
 18: "we have to make|a peace.|we have to make|a collaboration.|we make a partnership|together"}
WHIP = {2: -1, 11: 0, 14: -1, 18: 0}
CARDS = [(3, 6, "WHAT MAKES YOU SIMILAR?"), (7, 8, "YOUR FAVORITE PART\nOF HIS RELIGION?"), (9, 11, "YOUR FAVORITE PART\nOF HIS RELIGION?"), (12, 14, "WHAT DOES YOUR RELIGION\nTEACH ABOUT LOVE?"), (15, 16, "YOUR MESSAGE\nTO THE WORLD?")]
X = []
for i, (k, a, z) in enumerate(CUT, 1):
    d = round(z - a, 3); m = ZOOM.get(i, (1.0, .5, .5)); X.append((f"S{i:02d}", k, a, d, k, a, [[0, *m], [d, *m]], {"wi": WHIP.get(i, 0), "wo": WHIP.get(i + 1, 0)}, " / ".join(SAY.get(i, "").split("|")[:2])))
import json, os
CAPS = {"S01": [[7.98, 9.82, "x"]], "S02": [[10.64, 11.9, "x"]], "S03": [[12.18, 13.4, "x"]], "S04": [[14.28, 16.8, "x"]], "S05": [[17.4, 18.66, "x"]], "S06": [[20.52, 21.7, "x"], [22.66, 23.9, "x"]], "S07": [[116.93, 118.75, "x"]], "S08": [[119.41, 125.61, "x"]], "S09": [[126.25, 128.2, "x"]], "S10": [[128.75, 130.35, "x"], [131.03, 131.55, "x"]], "S11": [[134.49, 139.03, "x"]], "S12": [[33.82, 40.05, "x"]], "S13": [[40.38, 44.4, "x"]], "S14": [[44.64, 49.48, "x"]], "S15": [[52.78, 57.5, "x"]], "S16": [[57.82, 66.8, "x"]], "S17": [[84.06, 86.1, "x"]], "S18": [[205.91, 210.2, "x"]], "S19": [[211.11, 211.89, "x"]]}          # where somebody talks (seconds in the clip); measured from the word times
NOTE, CAPY, SNAP, HIDE, SFX = {}, {k: .667 for k in CAPS}, {}, {}, [(f"S{i:02d}", -.14, "swish", .10) for i, w in WHIP.items() if w]
_t = lambda n: sum(z - a for k, a, z in CUT[:n - 1])
MUSIC = [("to_build_a_home","S01",0,2.8),("purity","S12",0,35),("see_you_again_instrumental","S16",1,24.0)]          # the song opens up on the handshake at the end
LIFT = [[_t(19), _t(20)-.1, 1.8]]
