# A Black Jewish woman born Christian in Brazil, adopted by a French Jewish couple, now in Israel.
# "POV: Meeting a Black Jew from Brazil in Israel". iCloud IMG_1481-1498, 6 Nov 2026 (beach promenade).
#   python projects/pov-france/make-edit.py [--hook]   -> edit.json ; then build-edit + phrase-captions
# Recipe: the POV session's pov-arno/make-edit.py (formats/pov-walk-up.md section 0, look C): karaoke spoken-case italic
# yellow, pill title, Tal's lines wide, HER lines pushed in on her face (face-eyes.py, cached in faces.json).
# Tal 2026-11-26: two openings - "one with the hook, one with just the approach" (--hook adds the cold open).
# Takes: 1483 is the clean walk-up (1481 an earlier try). LEFT OUT: 1483 "Now I want you to tell me" (setup), 1488
# (countdown + retake), 1489 11-30 (the friends who turned on her, jokes about the Holocaust: nothing negative),
# 1492 22-38 ("go back to Poland" / Iraq-Iran: confusing), 1497 (garbled), 1498 politics (extremism on all sides).
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from povlib import Pov
p = Pov("pov-france"); B = p.B
HOOK = [B("1483", "Wait, you're a black Jew?", "Yes, I am.", a_out=10.25),
        B("1483", "I was born as a Christian.", "Christian.", on="them")]
beats = [
    B("1483", "Excuse me, sorry,", "I'm a Jew."),                                         # the walk-up
    B("1483", "Wait, you're a black Jew?", "Yes, I am.", a_out=10.25),
    B("1483", "I was born as a Christian.", "Christian.", on="them"),
    B("1483", "Wait, you were born", "living in Israel?"),
    B("1483", "So, I was born in Brazil", "grew up in France.", on="them"),
    B("1485", "What was it like", "in France?", after=2.0, a_out=4.25),   # 0.1-1.3 is a false start ("What was it like being a..."), sound level: the question is 2.4-4.1
    B("1485", "Well, I actually had", "Jews are white.", on="them"),
    B("1489", "So I grew up hiding", "hostile towards me", on="deep"),
    B("1492", "Now I'm a black Jew", "proud of it.", on="them", a_out=2.98),   # QA: the next breath starts 3.00
    # QA (pitch + frames): 1492 11.8-16.9 "People don't know..." and 1495 11.3-15.4 "Muslims, Jews and Christians..." are TAL
    # talking on the selfie side, not her - cut, they interrupted her story.
    B("1495", "Do you have friends", "Muslim?"),
    B("1495", "Yeah, I actually have", "all the religions.", on="them"),
    B("1489", "What would be your message", "world?"),
    B("1489", "be open to diversity,", "being hateful.", on="them"),
    B("1498", "we are just human", "shabbat shalom", on="them", a_out=39.44),   # QA: a sound starts after "shalom"; 39.44 is the gap
]
if "--hook" in sys.argv:
    beats = HOOK + beats
p.write(beats, "POV: MEETING A BLACK JEW\nFROM BRAZIL IN ISRAEL \U0001F1EE\U0001F1F1",
        "POV_FRANCE_HOOK_RAW.mp4" if "--hook" in sys.argv else "POV_FRANCE_RAW.mp4",
        fix={"jew ": "Jew ", "brazil": "Brazil", "france": "France", "shabbat shalom": "Shabbat shalom", "christians": "Christians"},
        name="edit-hook.json" if "--hook" in sys.argv else "edit.json")
