# iCloud POV walk-ups, 2026-11-20. Tal: "go to my icloud ... POV videos ... edit my style ... captions like this"
# (reference Df0i--RRLjG, formats/pov-walk-up.md). Source: iCloud album PPL ON STREET, the 11 iPhone walk-ups that
# were on neither Frame.io nor the 2026-09-29 israel-batch. Originals in A:/CLAUDE WORK/icloud/pov/raw (read-only).
#
#   python make.py            -> writes projects/pov-<name>/edit.json for every video below
#   python make.py ghana      -> one video
#
# A beat is found by the first and last words of its line in the WhisperX-aligned transcript, then tidy_beats
# puts the cut on the measured audio (0.12 s before the first word, ~0.42 s after the last).
import json, os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "scripts"))
from tidy_beats import tidy

T = "C:/Users/taldo/Downloads/videos to edit/system/projects/_frameio/cache/transcripts/"
ID = {"7370": "local-b6e4bcb7c5479f47", "5837": "local-05b034ddb52afe9f", "5043": "local-ec0eb48f2d6e1895",
      "3617": "local-394b5d2b7224cdea", "0978": "local-91080bbe9f1b8fe0", "1071": "local-8d5908abc581c686",
      "1158": "local-e867c765abaeb279", "3183": "local-be9ee337887fb068"}
norm = lambda s: re.sub(r"[^a-z0-9']", "", s.lower())
_W = {}

def words(clip):
    if clip not in _W:
        _W[clip] = json.load(open(T + ID[clip] + ".json", encoding="utf-8"))["words"]
    return _W[clip]

def find(W, phrase, after):
    p = [norm(x) for x in phrase.split()]
    for i in range(len(W) - len(p) + 1):
        if W[i]["start"] < after - 0.05:
            continue
        if all(norm(W[i + k]["word"]) == p[k] for k in range(len(p))):
            return i
    raise SystemExit(f"phrase not found after {after}: {phrase!r}")

def B(clip, first, last, after=0.0, **opt):
    """One beat from the line that starts with `first` and ends with `last` (both matched word by word)."""
    W = words(clip)
    i = find(W, first, after)
    j = find(W, last, W[i]["start"]) + len(last.split()) - 1
    text = " ".join(w["word"] for w in W[i:j + 1])
    b = [ID[clip], round(W[i]["start"], 2), round(W[j]["end"], 2), 0.5, text, None, opt or {}]
    if "out" in b[6] or "inp" in b[6]:   # measured on the level trace; tidy leaves "keep" beats alone
        b[1] = b[6].pop("inp", round(b[1] - 0.12, 2)); b[2] = b[6].pop("out", round(b[2] + 0.42, 2)); b[6]["keep"] = True
    return b

# title: his posted "HE IS FROM JAMAICA AND GHANA AND LIVES IN ISRAEL" card (2026-11-20): a statement, Montserrat
COMMON = {"titleStyle": "pill", "titleFont": "montserrat", "titleSize": 44, "titleY": 260, "titleHold": 5.5,
          "captionStyle": "street", "captionMaxWords": 4, "capY": 0.67, "capSize": 74,
          "autoFrame": False, "snap": False, "denoise": 10,
          "captionFix": [{"match": "Yala", "to": "Yalla"}, {"match": "Yana", "to": "Yalla"}, {"match": "Masalaam", "to": "Ma'a salama"}]}

V = {}

V["ghana"] = dict(
    title="HE IS FROM JAMAICA 🇯🇲 AND GHANA 🇬🇭\nAND LIVES IN ISRAEL 🇮🇱",
    captionKeys=["Israel", "Ghana", "Jamaica", "Christian", "safe", "experience", "born", "good", "peace",
                 "hate", "Muslim", "Jewish", "everything", "model", "dance", "part two"],
    beats=lambda: [
        B("7370", "Hey, excuse", "from Jamaica."),
        B("7370", "And you were", "a Christian."),
        B("7370", "Wow, you're a", "very safe here."),
        B("7370", "Because a lot", "can't feel safe."),
        B("7370", "Yeah, I know,", "experience that, you know."),
        B("7370", "I was born", "safe in Israel.", after=19),
        B("7370", "And a lot", "want war?", after=37),
        B("7370", "Nah, we don't", "peace, you know."),
        B("7370", "And do you hate", "I have everything."),
        B("7370", "What do you like", "security guard.", after=127),
        B("7370", "You do everything?", "dance move."),
        B("7370", "I can't dance", "Yeah, part two."),
        B("7370", "Yala, brother.", "Jamaican brother."),
    ])

V["lebanon"] = dict(
    title="HE IS FROM LEBANON 🇱🇧\nAND LIVES IN ISRAEL 🇮🇱",
    captionKeys=["Lebanon", "11 years", "Christian", "safe", "best place", "only place", "Mediterranean",
                 "Europe", "visit", "yourself", "meet you"],
    beats=lambda: [
        B("5837", "Hey, excuse", "from Lebanon."),
        B("5837", "You're from Lebanon?", "years now."),
        B("5837", "And are you", "I'm Christian."),
        B("5837", "Wait, you're a", "feel safe?"),
        B("5837", "Of course.", "ask me."),
        B("5837", "Why do you", "for me."),
        B("5837", "me as a christian as a gay", "i can feel safe", after=35),
        B("5837", "wait so you feel safe", "i have visited yes", after=44),
        B("5837", "You feel safer in Israel as", "Of course.", after=58),
        B("5837", "And a lot of people hate", "for themselves."),
        B("5837", "I feel like", "hate us."),
        B("5837", "So nice to", "Take care.", out=93.04),
    ])

V["nigeria"] = dict(
    title="HE IS FROM NIGERIA 🇳🇬\nAND LIVES IN ISRAEL 🇮🇱",
    captionKeys=["Nigerian", "2010", "Christian", "amazing", "safe", "problem", "free", "democracy",
                 "security", "white", "love", "smile", "racism", "meet you"],
    beats=lambda: [
        B("5043", "Hey, excuse", "I'm Nigerian."),
        B("5043", "Oh, nice", "Since 2010."),
        B("5043", "Wow, and are", "a Christian."),
        B("5043", "And even though", "It is amazing."),
        B("5043", "You feel safe", "very safe."),
        B("5043", "A lot of people don't", "same sentiment."),
        B("5043", "And today, were", "freedom to do anything", after=50),
        B("5043", "what's their favorite", "from every person."),
        B("5043", "everybody you meet", "they help you"),
        B("5043", "You don't feel", "a Christian."),
        B("5043", "As a Christian, no.", "not because I'm a Christian.", after=111),
        B("5043", "Amazing, bro.", "very much."),
    ])

V["muslim"] = dict(
    # the aligner puts "together" ~0.1 s late here; the cut was checked by ear-model (whisper base.en)
    captionFix=COMMON["captionFix"] + [{"match": "being together in", "exact": True, "to": "being together"},
                                       {"match": "definitely Jerusalem I", "exact": True, "to": "definitely Jerusalem"},
                                       {"match": "love the diversity", "exact": True, "to": "I love the diversity"},
                                       {"match": "in the same", "exact": True, "to": None}],
    title="SHE IS MUSLIM ☪️ AND HER\nBEST FRIEND IS A RELIGIOUS JEW ✡️",
    captionKeys=["Muslim", "religious Jew", "politics", "human beings", "Israelis", "peace", "together",
                 "future", "Jerusalem", "diversity", "background", "hide", "Jewish", "religions", "shalom"],
    beats=lambda: [
        B("3617", "So as a Muslim,", "a settler."),
        B("3617", "Really?", "you're Muslim?"),
        B("3617", "No, I mean,", "all Israelis."),
        B("3617", "You know, we're", "live in peace."),
        B("3617", "And when the", "a future."),
        B("3617", "what's your favorite", "just being together", after=54, out=72.10),  # then "in the same" and Tal cuts in at 72.46 (no clear "place")
        B("3617", "When I traveled", "I was Jewish."),
        B("3617", "Really? Wow.", "our religions."),
        B("3617", "Exactly.", "Masalaam.", after=123),
    ])

V["india"] = dict(
    captionFix=COMMON["captionFix"] + [{"match": "pop shelters", "to": "bomb shelters"}],
    title="SHE IS FROM INDIA 🇮🇳\nAND LIVES IN ISRAEL 🇮🇱",
    captionKeys=["India", "Jew", "Jewish", "first", "Judaism", "safest", "beach", "beautiful", "flight",
                 "different", "love", "humans", "peace", "India", "Yala"],
    beats=lambda: [
        B("0978", "Hey, excuse", "from India."),
        B("0978", "And what are", "from India."),
        B("0978", "Wait, you are", "Yeah."),
        B("0978", "You're the first", "you too."),
        B("0978", "And why do", "at the moment."),
        B("0978", "And what's your", "beautiful people."),
        B("0978", "A lot of people,", "for themselves."),
        B("0978", "And what I would", "live in peace."),
        B("0978", "And you know,", "as possible."),
        B("0978", "Well, I hope", "let's go."),
    ])

V["josh"] = dict(
    # the aligner runs ~0.15 s early around 46-52 s (checked on the level trace + whisper base.en): the audio cut is
    # right, the captions need these two lines fixed by hand
    captionFix=COMMON["captionFix"] + [{"match": "your favorite", "exact": True, "to": "What's your favorite"},
                                       {"match": "People", "exact": True, "to": None}],
    title="HE LEFT GERMANY 🇩🇪 TO\nCOME BACK TO ISRAEL 🇮🇱",
    captionKeys=["Israel", "born", "Christian", "cross", "fun", "cultures", "nice", "freely", "safer",
                 "Germany", "Europe", "people", "friendly", "discriminated", "Never", "Josh"],
    beats=lambda: [
        B("1071", "Hey, excuse", "Yeah, I do."),
        B("1071", "And I was wondering, what", "really nice.", after=14),
        B("1071", "Because a lot", "freely."),
        B("1071", "Look at me.", "against me."),
        B("1071", "You feel safe in Israel?", "Even though I'm Christian."),
        B("1071", "What's your favorite", "are the best.", inp=46.76, out=51.65),
        B("1071", "Me as a Christian,", "get discriminated."),
        B("1071", "You never felt", "discrimination? Never.", after=79),
        B("1071", "So nice to meet you. What's", "my brother.", after=130),
    ])

# Tal 2026-11-20 "how many more r u doing" -> the two left that can stand on their own:
# IMG_1158 without the killings in Nigeria (15.9-50.4 out); only "how long in Israel? 16 years" kept from that stretch.
V["lovefeast"] = dict(
    captionFix=COMMON["captionFix"] + [{"match": "share gifts", "to": "we share gifts"},
        {"match": "you i", "exact": True, "to": "you"}, {"match": "have a question", "exact": True, "to": "I have a question"},
        {"match": "as a very safe", "exact": True, "to": "very safe"},
        {"match": "and a", "exact": True, "to": None}, {"match": "woman from africa", "exact": True, "to": "a woman from Africa"}],
    title="THEY ARE FROM NIGERIA 🇳🇬\nAND LIVE IN ISRAEL 🇮🇱",
    captionKeys=["Nigeria", "Christians", "16 years", "dressed up", "love feast", "gifts", "Christmas", "Jewish",
                 "safe", "safest", "Africa", "same rights", "same", "happy", "welcome", "Always"],
    beats=lambda: [
        B("1158", "excuse me", "nigeria from nigeria"),
        B("1158", "and you guys are", "yes"),
        B("1158", "how many days", "16 years", after=35),
        B("1158", "and why is everyone", "what is it", after=50),
        B("1158", "love feast", "before the christmas"),
        B("1158", "it's funny because", "like that"),
        B("1158", "you feel safe", "safest place"),
        B("1158", "and a woman", "live in israel"),
        B("1158", "and you feel", "treated the same", after=81),
        B("1158", "they treat us", "we are okay"),
        B("1158", "We are so happy", "Always."),
    ])

# IMG_3183: a seated interview (no walk-up), so it opens on his strongest line instead.
V["haifa"] = dict(
    captionFix=COMMON["captionFix"] + [{"match": "I don hate", "exact": True, "to": "I don't hate"}],
    title="HE IS MUSLIM ☪️ AND LIVES\nIN HAIFA, ISRAEL 🇮🇱",
    captionKeys=["hate", "Love", "love for all", "hatred for none", "Muslim", "everybody", "extremists", "media",
                 "alike", "future", "respect", "trust", "peace", "together", "common"],
    beats=lambda: [
        B("3183", "What message", "hatred for none."),
        B("3183", "And as a Muslim,", "I love everybody", after=88),
        B("3183", "Because a lot", "than different", after=95),
        B("3183", "How do you see", "respect each other.", after=25),
        B("3183", "And we can create", "this nation."),
        B("3183", "I think as soon", "in common."),
    ])

# not built (and why) - kept here so the choice is visible:
#   IMG_2359 (basketball player from Florida): shot LANDSCAPE and upside down (rotation -180); a 9:16 crop of a
#            walking two-shot loses one of the two faces. Needs Tal's call.
#   IMG_1463 (priest): broken English, the topic is "Jews spitting on Christians" - negative.
#   IMG_3612-3616: five retakes of the 3617 hook line.

if __name__ == "__main__":
    want = sys.argv[1:] or list(V)
    for name in want:
        v = dict(COMMON)
        spec = dict(V[name])
        beats = tidy(spec.pop("beats")())
        v.update(spec)
        v["beats"] = beats
        v["out"] = f"POV_{name.upper()}_V1.mp4"
        d = os.path.join(os.path.dirname(__file__), "..", f"pov-{name}")
        os.makedirs(d, exist_ok=True)
        json.dump(v, open(os.path.join(d, "edit.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
        tot = sum(b[2] - b[1] for b in beats)
        print(f"pov-{name}: {len(beats)} beats, {tot:.1f} s")
