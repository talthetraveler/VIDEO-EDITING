# Christians from America on their first trip to Israel - iCloud IMG_1834 (Tel Aviv, Nov 2026). Source for now = Apple's
# own 720p SDR copy (correct colours) upscaled; swap in the full-quality original when iCloud is signed in again.
#   python projects/pov-americans/make-edit.py [--hook]
# LEFT OUT: 45.7-63 (no specific reason / "life, life" - loose), 63-73 Tal's long setup, 97-117 (Black Jews aside, a game).
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from povlib import Pov
p = Pov("pov-americans"); B = p.B
HOOK = [B("1834", "you felt any racism", "here?", after=88), B("1834", "No No racism", "but love", after=92)]
beats = [
    B("1834", "Hey, excuse me, sorry.", "Nice to meet you guys."),
    B("1834", "Yo, what are you guys", "Yo, welcome home."),
    B("1834", "Yo, are you guys all Jewish?", "welcome home, bro."),
    B("1834", "Yo, so is it your first", "Yeah.", after=19),
    B("1834", "Alright, so what surprised", "first time?", after=22),
    B("1834", "Just how beautiful everything", "everything is beautiful."),
    B("1834", "Why did you guys decide", "choose Israel?", after=34),
    B("1834", "You got to look past that.", "Find out for yourself."),
    B("1834", "Have you felt any racism", "here?", after=88),
    B("1834", "No No racism", "but love", after=92),
    B("1834", "What would be your message", "you know?", after=73),
    B("1834", "Love life.", "all around the world.", after=75),
]
if "--hook" in sys.argv:
    beats = HOOK + beats
p.write(beats, "POV: MEETING AMERICAN CHRISTIANS\nON THEIR FIRST TRIP TO ISRAEL \U0001F1FA\U0001F1F8",
        "POV_AMERICANS_HOOK_RAW.mp4" if "--hook" in sys.argv else "POV_AMERICANS_RAW.mp4",
        fix={"america": "America", "christians": "Christians", "yo,": "yo,"},
        name="edit-hook.json" if "--hook" in sys.argv else "edit.json")
