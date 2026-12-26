# Trumpet_Player_V2: the recipe of the cut. CUT = (clip, in, out) in seconds; SAY = the captions; see RECIPE.md
F = "A:/CLAUDE WORK/The_Social_Accords/Trumpet_Player_V1/Footage/"
OFF = {}; src = lambda k: ((F.replace("_V1", "_V2") if k in "wp" else F) + k + ".mp4", 0.0)          # w and p: the trumpet with the strangers' voices taken out
CUT = [("w", 0.08, 3.68), ("a", 1.2, 9.15), ("a", 74.55, 78.25), ("a", 86.2, 88.9), ("a", 89.8, 94.35), ("a", 98.05, 104.98), ("a", 106.18, 108.6), ("a", 108.6, 116.55), ("a", 117.6, 122.6), ("a", 122.6, 127.6), ("a", 127.95, 134.75), ("a", 135.15, 144.75), ("a", 145.1, 146.6), ("a", 147.45, 155.15), ("a", 162.55, 170.2), ("b", 29.38, 37.75), ("a", 41.08, 48.85), ("a", 49.35, 52.48), ("p", 0.15, 3.45)]
_A, _B = (1.45, 0.55, 0.4), (1.62, 0.52, 0.36)
ZOOM = {**{i: _A for i in (2, 4, 6, 8, 10, 12, 14, 17)}, **{i: _B for i in (3, 5, 7, 9, 11, 13, 15, 18)}, 16: (1.7, 0.62, 0.4)}
HEB = {2: "1.30-3.05 I'm Aharon Cohen | 3.60-5.90 I was born in 1950. | 6.00-6.80 in the city | 6.80-7.55 of Bukhara | 8.10-8.95 in Uzbekistan",
 3: "74.66-76.70 what's the hardest thing | 76.70-78.00 you've been through?", 4: "86.30-87.50 I came to Israel. | 87.55-88.55 it was very hard", 5: "89.95-93.90 I came in 1991",
 6: "98.25-99.60 in Bukhara I was | 99.60-100.75 a trumpet teacher. | 101.55-103.10 at the university. | 103.10-104.85 I ran an orchestra", 7: "106.30-106.90 in Bukhara | 106.95-108.25 I was the conductor",
 8: "108.70-109.30 I came here | 109.35-110.40 I didn't know the language. | 110.45-111.20 I didn't know anything. | 111.65-113.10 I took a broom | 113.10-114.05 in the street. | 115.10-116.15 my heart was crying",
 9: "117.70-118.40 you know | 118.60-119.75 after being a teacher | 119.80-121.00 what respect I had | 121.00-122.20 in Bukhara", 10: "122.80-125.50 here when you start | 126.00-127.15 nobody knows you",
 11: "128.15-129.10 I worked a year | 129.10-130.10 with a broom. | 130.50-131.40 a year and a half | 131.40-134.35 cleaning a kitchen",
 12: "135.30-136.00 it was all hard. | 136.00-136.70 I did it. | 136.85-139.20 then I saw a man | 139.25-140.10 playing music. | 140.50-141.40 I said | 141.50-142.70 I can play too. | 142.85-143.70 I took my trumpet | 143.70-144.45 and went out",
 13: "145.25-145.75 the broom? | 145.75-146.25 I don't want it", 14: "147.75-149.65 it's not my profession. | 150.25-152.10 if you love your work | 152.70-154.25 it's not work. | 154.40-154.90 it's fun",
 15: "162.70-164.40 and until today I play. | 165.40-166.60 this is my profession. | 167.00-168.10 I love it. | 168.20-170.05 I started at 13",
 16: "29.50-31.40 I have | 31.40-33.05 three children | 33.65-34.35 and grandchildren. | 34.75-36.30 even great grandchildren. | 36.75-37.40 I'm a great grandfather",
 17: "41.20-42.10 what makes you happy? || 43.10-43.85 now? || 44.60-46.00 no, what makes you happy? | 46.10-46.85 are you happy? || 47.25-48.50 I'm always happy", 18: "49.40-50.65 I'm happy. | 50.90-51.60 I'm in the land | 51.60-52.25 of the Jews"}
import re as _re
SAY = {i: _re.sub(r"\s*\|\s*", "|", _re.sub(r"[\d.]+-[\d.]+ ", "", t)) for i, t in HEB.items()}
PUSH = {16: [[0, 1.7, .62, .4], [2.6, 1.7, .62, .405], [3.9, 1.7, .62, .45], [5.2, 1.7, .62, .50], [6.4, 1.7, .62, .52], [8.35, 1.7, .62, .52]], 1: [[0, 1.0, .45, .5], [3.6, 1.12, .43, .44]], 19: [[0, 1.9, .42, .35], [3.3, 2.0, .42, .345]]}
SIGN = {"S01": [(0, .35, .55, .475, .595), (.45, .345, .57, .485, .612), (.91, .31, .58, .475, .645), (1.36, .265, .6, .455, .675), (1.82, .22, .635, .45, .73), (2.27, .16, .665, .445, .785), (2.73, .115, .68, .45, .82), (3.18, .08, .71, .44, .855), (3.7, .04, .73, .44, .90)]}
X = []
for i, (k, a, z) in enumerate(CUT, 1):
    d = round(z - a, 3); m = ZOOM.get(i, (1.0, .5, .5)); X.append((f"S{i:02d}", k, a, d, k, a, PUSH.get(i, [[0, *m], [d, *m]]), {}, " / ".join(SAY.get(i, "").split("|")[:2])))
import json, os
CAPS = {"S01": [], "S02": [[1.3, 3.05, "x"], [3.6, 7.55, "x"], [8.1, 8.95, "x"]], "S03": [[74.66, 78.0, "x"]], "S04": [[86.3, 88.55, "x"]], "S05": [[89.95, 93.9, "x"]], "S06": [[98.25, 100.75, "x"], [101.55, 104.85, "x"]], "S07": [[106.3, 108.25, "x"]], "S08": [[108.7, 111.2, "x"], [111.65, 114.05, "x"], [115.1, 116.15, "x"]], "S09": [[117.7, 122.2, "x"]], "S10": [[122.8, 125.5, "x"], [126.0, 127.15, "x"]], "S11": [[128.15, 130.1, "x"], [130.5, 134.35, "x"]], "S12": [[135.3, 140.1, "x"], [140.5, 144.45, "x"]], "S13": [[145.25, 146.25, "x"]], "S14": [[147.75, 149.65, "x"], [150.25, 152.1, "x"], [152.7, 154.9, "x"]], "S15": [[162.7, 164.4, "x"], [165.4, 166.6, "x"], [167.0, 170.05, "x"]], "S16": [[29.5, 33.05, "x"], [33.65, 34.35, "x"], [34.75, 36.3, "x"], [36.75, 37.4, "x"]], "S17": [[41.2, 42.1, "x"], [43.1, 43.85, "x"], [44.6, 46.85, "x"], [47.25, 48.5, "x"]], "S18": [[49.4, 52.25, "x"]], "S19": []}          # where somebody talks (seconds in the clip); measured from the word times
_t = lambda n: sum(z - a for k, a, z in CUT[:n - 1])
MUSIC = [("purity","S01",0,35),("to_build_a_home","S08",0,2.8),("see_you_again_instrumental","S12",1,33.7)]          # the song opens up on "I can play too, I took my trumpet"
LIFT = [[0, 3.3, .06], [_t(19)+.1, _t(20)-.1, .06]]          # his own trumpet is the music here
NOTE, CAPY, SNAP, HIDE, SFX = {}, {k: .76 if k == 'S15' else .735 for k in CAPS}, {}, {}, []
