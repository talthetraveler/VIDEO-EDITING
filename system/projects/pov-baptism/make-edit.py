# Basketball players from South Carolina on their way to be baptized in the Jordan River - Tal (Jewish) goes with them.
# "POV: Getting baptized with Christians from South Carolina". iCloud IMG_0832-0835, 0878, 0887 (pov-pool).
#   python projects/pov-baptism/make-edit.py [--hook]
# LEFT OUT: 0832 (first take of the walk-up), 0833 0-1 ("PR, PR, PR"), 0835 (terrorism / trauma - nothing negative),
# 0887 18-32 (the death and resurrection line, confusing as cut), 0887 59-68 ("nearly a lie... not a lie"),
# 0878 9-30 (setup prompts "say something about that").
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from povlib import Pov
p = Pov("pov-baptism"); B = p.B
HOOK = [B("0887", "being in that river", "safe in that water.", on="them")]
beats = [
    B("0833", "Hi, excuse me.", "let's go get baptized."),                                   # the walk-up
    B("0834", "So is it your", "more together.", on="them"),
    B("0834", "And have you ever been baptized", "Oh, wow."),
    B("0887", "Is this your first time", "same things as we did,", on="them"),
    B("0887", "being in that river", "perfect place to be in.", on="deep"),
    B("0887", "Even my parents,", "beautiful everything is", on="them"),
    B("0878", "Wait, so you guys are Christians", "nice to meet you.", after=30),
]
if "--hook" in sys.argv:
    beats = HOOK + beats
p.write(beats, "POV: GETTING BAPTIZED WITH\nCHRISTIANS FROM SOUTH CAROLINA \U0001F1EE\U0001F1F1",
        "POV_BAPTISM_HOOK_RAW.mp4" if "--hook" in sys.argv else "POV_BAPTISM_RAW.mp4",
        fix={"jesus": "Jesus", "israel": "Israel", "jordan": "Jordan", "jewish": "Jewish", "south carolina": "South Carolina"},
        name="edit-hook.json" if "--hook" in sys.argv else "edit.json")
