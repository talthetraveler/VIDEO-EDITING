# EJ, a basketball player from Ohio playing his first season in Israel. "POV: Meeting a basketball player from Ohio in Israel".
# iCloud IMG_0426 (one of the clips Tal pointed at). Apple 1080p rendition -> SDR + LUT.
#   python projects/pov-ohio/make-edit.py [--hook]
# LEFT OUT: 12.6-15 (the religion questions, no clear answer), 32-75 (Europe "people weren't so nice", what he was told),
# 106-118 (the airport mix-up), 130-148 (the list of hate online), 165-185 (Tal's social media speech), 195-203 (his age).
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from povlib import Pov
p = Pov("pov-ohio"); B = p.B
HOOK = [B("0426", "Honestly, I was kind of nervous.", "pretty nice here.", on="them")]
beats = [
    B("0426", "Hi, excuse me, sorry.", "Yeah. Nice."),                                       # the walk-up
    B("0426", "Bro, what is the thing", "for the first time?"),
    B("0426", "Honestly, I was kind of nervous.", "pretty nice here.", on="them"),
    B("0426", "and were you surprised", "super surprised", on="them"),
    B("0426", "my first encounter here", "settled me right in", on="deep"),
    B("0426", "what is your message to the world", "by its cover", after=115, on="them"),
    B("0426", "i feel like if we started seeing", "better place", after=150, on="deep"),
    B("0426", "what makes you happy", "people that i love", after=185, on="them"),
    B("0426", "welcome to israel", "God bless you.", after=200),
]
if "--hook" in sys.argv:
    beats = HOOK + [b for b in beats if b[:3] != HOOK[0][:3]]
# IMG_0426 is stored 1920x1080 with no rotation tag; build-edit's auto rule (landscape -> transpose=1) turns it upside
# down. transpose=2 (90 counter-clockwise) is upright (Tal 2026-11-28: "needs to be flipped"; LESSONS 282).
for b in beats:
    b[5] = 2
p.write(beats, "POV: MEETING A BASKETBALL\nPLAYER FROM OHIO IN ISRAEL \U0001F1EE\U0001F1F1",
        "POV_OHIO_HOOK_RAW.mp4" if "--hook" in sys.argv else "POV_OHIO_RAW.mp4",
        fix={"israel": "Israel", "ohio": "Ohio", "america": "America", "god": "God", "jews": "Jews", "ej": "EJ"},
        name="edit-hook.json" if "--hook" in sys.argv else "edit.json")
