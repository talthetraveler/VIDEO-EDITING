# Naomi, a Christian student from Kenya studying in Israel - "POV: Meeting a Christian from Kenya in Israel".
# iCloud IMG_1805-1806, 18 Nov 2026 (one of the clips Tal pointed at). Apple 1080p rendition -> SDR + LUT.
#   python projects/pov-kenya/make-edit.py [--hook]
# LEFT OUT: 1805 53-82 (Tal's social-media back-and-forth, "not really"), 1806 42-52 (Tal's speech about social media).
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from povlib import Pov
p = Pov("pov-kenya"); B = p.B
HOOK = [B("1806", "Wait, you expected", "racism here?"),        # a 3 s cold open; the full answer stays in the story
        B("1806", "but I didn't", "feel that.", after=12)]
beats = [
    B("1805", "Hi, excuse me. Sorry.", "I study here."),
    B("1805", "You came to Israel", "No, I'm Christian.", after=10),
    B("1805", "So what is your favorite", "any hebrew", after=20, on="them"),
    B("1805", "and what surprised you", "story is different", after=33, on="deep"),
    B("1806", "Wait, you expected", "I didn't feel that.", on="them"),
    B("1805", "I've traveled a little", "willing to help you", after=82, on="them"),
    B("1806", "And what is your message", "we didn't expect.", after=13, on="deep"),
    B("1806", "When's the last time", "I helped.", after=28, on="them"),
    B("1806", "If kindness was viral,", "Thank you.", after=52),
]
if "--hook" in sys.argv:
    beats = HOOK + beats
p.write(beats, "POV: MEETING A CHRISTIAN\nFROM KENYA IN ISRAEL \U0001F1EE\U0001F1F1",
        "POV_KENYA_HOOK_RAW.mp4" if "--hook" in sys.argv else "POV_KENYA_RAW.mp4",
        fix={"kenya": "Kenya", "naomi": "Naomi", "hebrew": "Hebrew"},
        name="edit-hook.json" if "--hook" in sys.argv else "edit.json")
