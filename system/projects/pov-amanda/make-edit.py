# Amanda, a Christian model from Brazil from a family of pastors, on her first visit to Israel.
# "POV: Meeting a Christian from Brazil in Israel". iCloud IMG_0427 (pov-pool).
#   python projects/pov-amanda/make-edit.py [--hook]
# LEFT OUT: 36-40 ("I'm not recording now"), 60-75 (hate messages question), 101-150 (Tal's hate-online speech and the
# bad messages she gets), 165-end (racism she has suffered - nothing negative).
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from povlib import Pov
p = Pov("pov-amanda"); B = p.B
HOOK = [B("0427", "And as I'm also Christian,", "to be here.", after=55, on="them")]
beats = [
    B("0427", "Hi, excuse me. Sorry.", "Wow, amazing."),                                       # the walk-up
    B("0427", "And what surprised you", "walking through", on="them"),
    B("0427", "My family, I came from", "to be here.", after=39, on="deep"),
    B("0427", "And what makes you happy?", "able to be here.", after=70, on="them"),
    B("0427", "My message to the world is,", "think about you.", after=88, on="them"),
    B("0427", "But like, I mean, my religion", "everything will be fine.", after=148, on="them"),
]
if "--hook" in sys.argv:
    beats = HOOK + beats
p.write(beats, "POV: MEETING A CHRISTIAN\nFROM BRAZIL IN ISRAEL \U0001F1EE\U0001F1F1",
        "POV_AMANDA_HOOK_RAW.mp4" if "--hook" in sys.argv else "POV_AMANDA_RAW.mp4",
        fix={"jesus": "Jesus", "israel": "Israel", "brazil": "Brazil", "amanda": "Amanda"},
        name="edit-hook.json" if "--hook" in sys.argv else "edit.json")
