# Lisa, a Jewish woman from Moscow - "POV: Meeting a Jew in Russia". iCloud IMG_4397, 4398 (other phone), 6 Nov.
#   python projects/pov-russian/make-edit.py [--hook]
# LEFT OUT (nothing negative): 4398 19-107 (antisemitism in the Netherlands after October 7, campus protests), 121.9-132
# ("acknowledge what happened"), 4398 168-177 (a mix-up mid-answer; the clean retake 177.5 is used).
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from povlib import Pov
p = Pov("pov-russian"); B = p.B
HOOK = [B("4397", "Wow, really? We are", "in Russia?"), B("4397", "Yeah, of course,", "Jews in Russia.", on="them")]
beats = [
    B("4397", "can I ask", "Yeah, sure.", a_in=3.84),      # QA: 0.3-3.8 was her walking away + a whip pan onto a wall
    B("4397", "What's your name", "My name is Lisa.", on="them"),
    B("4397", "Are you Christian?", "I'm not Christian."),
    B("4397", "Are you Muslim?", "I'm not Muslim."),
    B("4397", "What are you", "I am Jewish.", on="them", a_in=15.64),   # QA: a drawn-out "Whaat" starts 15.76
    B("4397", "Wow, really? We are", "in Russia?"),
    B("4397", "Yeah, of course,", "a big community.", on="them"),
    B("4398", "And how does it feel", "Russian Jew?", a_out=3.86),
    B("4398", "It feels amazing.", "my identity.", on="deep", a_out=13.90),   # QA: the "S" of "So" at 13.94
    B("4398", "I never experienced anti-Semitism", "a Jewish girl.", after=100, on="them"),
    B("4398", "What do you want", "about Jews?", after=115, a_out=122.40),
    B("4398", "We are also humans,", "also matter.", on="deep"),       # QA: 1.2 s + 0.8 s pauses taken out (one shot, she stands still)
    B("4398", "So just spread", "kindness.", after=140, on="deep"),
    B("4398", "Don't judge people", "be kind.", after=144, on="deep"),
    B("4398", "Do you have Muslim", "here in Moscow.", on="them"),   # QA: "all over the world" repeat dropped (length)
    B("4398", "I actually feel like", "feel like", after=161, on="them"),       # first take of the line ("actually" stalls 5 s in the retake)
    B("4398", "our religions shouldn't", "divide us.", after=164, on="them"),    # QA: 1.3 s hole before "our religions" removed
    B("4398", "and we should be", "to everyone.", after=189, on="them", a_in=189.13),   # QA: "and" onset 189.26       # its ending, from the retake
]
if "--hook" in sys.argv:                         # QA: the cold open's lines are not replayed - the body picks up after them
    i = next(k for k, b in enumerate(beats) if "in Russia?" in b[4])
    beats = HOOK + beats[:i] + [B("4397", "There is a big", "community.", on="them")] + beats[i + 2:]
p.write(beats, "POV: MEETING A JEW\nFROM MOSCOW",    # QA: Windows draws the RU flag as a grey "RU" ghost
        "POV_RUSSIAN_HOOK_RAW.mp4" if "--hook" in sys.argv else "POV_RUSSIAN_RAW.mp4",
        fix={"moscow": "Moscow", "russia": "Russia", "lisa": "Lisa", "we are a jew": "you're a Jew", "what are you when": "what are you then", "anti-semitism": "antisemitism"},
        name="edit-hook.json" if "--hook" in sys.argv else "edit.json")
