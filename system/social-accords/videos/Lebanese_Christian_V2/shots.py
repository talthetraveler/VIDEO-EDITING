# Lebanese_Christian_V2: the recipe of the cut. CUT = (clip, in, out) in seconds; SAY = the captions; see RECIPE.md
F = "A:/CLAUDE WORK/The_Social_Accords/Lebanese_Christian_V1/Footage/"
OFF = {}; src = lambda k: (F + k + ".mp4", 0.0)
CUT = [("a", 0, 12.6), ("a", 14.77, 31.5), ("a", 33.1, 62.42), ("a", 62.42, 71.8), ("a", 76.62, 112.45)]
ZOOM = {3: (1.12, 0.48, 0.5)}
SAY = {1: "assalamu alaikum.|nice to meet you|brother||where are you from?||from Lebanon||you are from Lebanon?|are you Muslim?||Christian||you are a Christian|from Lebanon?|you live in Israel?||I just moved|when I was|7 years old",
 2: "why did you move|from Lebanon|to Israel?||Hezbollah|make problems|for the Christian people||Hezbollah was|making you problems?|what happened?||all the time|they attack|some people|from my family||why did you decide|to move to Israel?||this is more safe.|this is a place|that cares about|the Christian|people here",
 3: "as a Christian|you feel safe|in Israel?||for sure|one million percent.|you can be gay|you can do|what you want||I see you have|a gay pride flag||always.|I mean the only place|in the Middle East|you can find that|is here.|I love people.|I love peace.|I love everyone|who is born||what's your|dream man?||I dream peace|for all the world|and all the children|born for smile|and to die|with smile.|when innocent|people die|it hurts|my heart man.|and I just wish|for a world where we|can live in|peace man",
 4: "it doesn't matter|if you're Israeli|or Palestinian|you should just|live in peace man||you need one peace|for all the world.|and you need|to care about everyone|and to be|a big family",
 5: "they fight|in the world|about just|religion and land.|you can ignore|these two things|and be a brother|with everyone.|we have the|same blood.|we're all the|same people.|look we're the same||my brother||yeah I love you.|I have a lot|of friends|Muslim Druze|Jewish everywhere.|but for|my family|and for my religion|this is the place|to be safe here|my brother||I'm so happy you know|because on social media|there's so much hate|and negativity|but actually|seeing you|and seeing how|happy you are in Israel|it makes me happy|brother||shukran||what's your name?||Ashraf||Ashraf?||yeah||assalamu alaikum||you're the best"}
X = []
for i, (k, a, z) in enumerate(CUT, 1):
    d = round(z - a, 3); m = ZOOM.get(i, (1.0, .5, .5)); X.append((f"S{i:02d}", k, a, d, k, a, [[0, *m], [d, *m]], {}, " / ".join(SAY.get(i, "").split("|")[:2])))
import json, os
CAPS = {"S01": [[0, 0.84, "x"], [1.5, 12.6, "x"]], "S02": [[14.92, 31.5, "x"]], "S03": [[33.18, 49.48, "x"], [49.88, 62.36, "x"]], "S04": [[62.44, 71.66, "x"]], "S05": [[76.66, 112.45, "x"]]}          # where somebody talks (seconds in the clip); measured from the word times
NOTE, CAPY, SNAP, HIDE, SFX = {}, {k: .667 for k in CAPS}, {}, {}, []
_t = lambda n: sum(z - a for k, a, z in CUT[:n - 1])
MUSIC = [("see_you_again_instrumental","S01",0,2.0),("to_build_a_home","S03",0,2.8),("purity","S05",1,100)]
LIFT = [[_t(5)+32.0, _t(5)+35.8, 1.6]]
