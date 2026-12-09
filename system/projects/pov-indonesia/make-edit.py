# A rabbi in Indonesia: born to a Muslim mother and a Christian father, found out in high school the family was Jewish.
# "POV: Meeting a Jew in Indonesia". iCloud IMG_7578-7599 (other phone), 6 Nov.   python projects/pov-indonesia/make-edit.py [--hook]
# Takes: staged retakes. 7590 used over 7586 (cleaner answer), 7599 for everything after the synagogue (7597 transcribed as Malay; same lines).
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from povlib import Pov
p = Pov("pov-indonesia"); B = p.B
HOOK = [B("7590", "I didn't know I", "high school.", on="them")]
beats = [
    B("7578", "Excuse me sir,", "I'm Jewish."),          # he walks across frame here: a static push loses him
    B("7578", "What?", "Indonesia?"),
    B("7578", "Yes, actually", "Rabbi.", on="them"),
    B("7578", "A Rabbi?", "in Indonesia.", after=9.9),
    B("7590", "You know what's crazy?", "high school.", on="them"),
    B("7590", "Wait, how is that", "possible?"),
    B("7590", "Yeah, I was growing", "Christian.", on="them"),
    B("7590", "And then my grandmother", "Jewish family.", on="deep"),
    B("7590", "From that time,", "became a rabbi.", on="them"),
    B("7590", "So, is there", "synagogue here?", a_in=17.70),   # QA: "So" starts 17.76, before its aligned onset
    B("7590", "Yeah, you know what?", "in 2004,", on="them"),
    B("7599", "But is it difficult", "country?"),
    B("7599", "Sometimes.", "Jewish person.", on="them"),
    B("7599", "So, what do you", "together?"),
    B("7599", "I bring the", "the Passover.", on="them"),
    B("7599", "Muslims, Christians, and Jews", "together?"),
    B("7599", "Exactly.", "Exactly.", on="deep"),                 # QA: 1.6 s pause after "Exactly." cut
    B("7599", "Even we are", "human beings.", on="deep"),
    B("7599", "What's your message", "world?"),
    B("7599", "My message is", "other places.", on="deep"),
    B("7599", "That's beautiful.", "so much."),
]
if "--hook" in sys.argv: beats = HOOK + beats
p.write(beats, "POV: MEETING A JEW\nIN INDONESIA \U0001F1EE\U0001F1E9",
        "POV_INDONESIA_HOOK_RAW.mp4" if "--hook" in sys.argv else "POV_INDONESIA_RAW.mp4",
        fix={"indonesia": "Indonesia", "rabbi": "rabbi", "ramadan": "Ramadan", "passover": "Passover", "judaism": "Judaism", "i was built": "I built", "pray": "break", "being a jewish": "being Jewish",   # QA: two-word fixes missed when the words fell in two caption groups
            "muslim majority": "Muslim-majority"},
        name="edit-hook.json" if "--hook" in sys.argv else "edit.json")
