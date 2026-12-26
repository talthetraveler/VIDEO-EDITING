# Pakistan_Ex_Jihadist_V2: the recipe of the cut. CUT = (clip, in, out) in seconds; SAY = the captions; see RECIPE.md
F = "A:/CLAUDE WORK/The_Social_Accords/Pakistan_Ex_Jihadist_V1/Footage/"
OFF = {}; src = lambda k: ((F if k != "e" else F.replace("_V1", "_V2")) + k + ".mp4", 0.0)
CUT = [("a", 2.4, 6.35), ("a", 8.72, 18.68), ("a", 41.75, 46.02), ("a", 59.6, 63.02), ("a", 64.72, 84.3), ("a", 94.68, 100.85), ("a", 117.05, 126.98), ("a", 168.0, 169.4), ("a", 169.45, 171.05), ("a", 171.72, 177.35), ("a", 205.95, 209.35), ("b", 2.45, 15.95), ("b", 57.2, 67.95), ("e", 0.0, 2.95)]
ZOOM = {3: (1.12, 0.48, 0.5), 6: (1.1, 0.5, 0.5), 9: (1.12, 0.48, 0.5), 11: (1.1, 0.55, 0.5)}
SAY = {1: "excuse me sorry|are you from Israel?||no I'm from Pakistan",
 2: "wow.|assalamu alaikum||wa alaikum assalam|wa rahmatullah||what are you doing|in Israel?||well I was|a jihadist before|back in the days|in Pakistan||you were a jihadist|in Pakistan?||yeah I was a jihadist",
 3: "you were trained|militant?||yeah yeah.|I was military trained|in Afghanistan",
 4: "to kill|innocent people?||well this is|what they taught me",
 5: "were you taught|to hate Jews?||of course.|Zionist Jews.|of course||really?||yes 100%||were you taught|to hate Indians?||100%||and today|do you have friends|that are Jewish|and Indian?||well I have friends|Jews|and I love the people||I'm Jewish||you're my brother||wait so you were|taught to hate Jews||yes||and now you have friends|that are Jewish?||yes",
 6: "I have lovely friends||really?||yeah.|because I realized|what actually Islam is.|Islam is for humanity",
 7: "there's a lot of hatred|towards Muslims|around the world|because people think|every Muslim|is a terrorist|but at the end of the day|there are amazing|Muslims like you|who are fighting|for humanity man||yes we are fighting|for humanity",
 8: "what's your message|to the world?",
 9: "well my message|to the world is",
 10: "this is not Islam.|and Islam doesn't|teach terrorism.|all Muslims|are not terrorists",
 11: "and still|with differences|we can live together",
 12: "I'm with my new friend|from Pakistan||hello salam alaikum|how are you?||Pakistan is my|favorite country|I traveled there|for like one month||really?||I had to pretend|I was not Jewish|and not Israeli||you have to||exactly||to survive",
 13: "I love Pakistanis||Israelis love|Pakistanis a lot.|because they don't|consider Pakistanis|as enemies||we're not enemies man||no we are not||like that's the thing|we're all humans",
 14: "inshallah||nice to meet you||nice to meet you"}
MUSIC = [("to_build_a_home", "S01", 0, 2.8), ("see_you_again_instrumental", "S05", 1, 25.4), ("purity", "S07", 0, 35), ("see_you_again_instrumental", "S12", 0, 2.0), ("see_you_again_instrumental", "S14", 4, 39.6)]
X = []
for i, (k, a, z) in enumerate(CUT, 1):
    d = round(z - a, 3); m = ZOOM.get(i, (1.0, .5, .5)); X.append((f"S{i:02d}", k, a, d, k, a, [[0, *m], [d, *m]], {}, " / ".join(SAY.get(i, "").split("|")[:2])))
import json, os
CAPS = {"S01": [[3, 6.35, "x"]], "S02": [[8.84, 18.68, "x"]], "S03": [[41.78, 46.02, "x"]], "S04": [[59.66, 63.02, "x"]], "S05": [[64.76, 65.92, "x"], [66.42, 66.7, "x"], [67.16, 68.44, "x"], [69.18, 77.64, "x"], [78.3, 79.5, "x"], [80.1, 84.3, "x"]], "S06": [[94.76, 100.32, "x"]], "S07": [[117.06, 126.98, "x"]], "S08": [[168.02, 169.4, "x"]], "S09": [[169.48, 171.05, "x"]], "S10": [[171.84, 172.4, "x"], [173.02, 177.35, "x"]], "S11": [[206.02, 209.35, "x"]], "S12": [[2.54, 6.04, "x"], [6.6, 15.95, "x"]], "S13": [[57.3, 67.95, "x"]], "S14": [[0.0, 2.0, "x"]]}          # where somebody talks (seconds in the clip); measured from the word times
NOTE, CAPY, SNAP, HIDE, SFX = {}, {k: .667 for k in CAPS}, {}, {}, []
LIFT = [[35.3, 37.1, 1.9], [92.9, 97.5, 1.5]]          # the music comes up on the hug and on the goodbye
