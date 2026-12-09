# A visitor from Finland (not Jewish) on his first trip to Israel, the night of 21 Nov 2026 - Tal: "IMG_1994, around here
# there is a good story". iCloud IMG_1987-2006 (pov-pool).   python projects/pov-finland/make-edit.py [--hook]
# LEFT OUT (nothing negative or political): 1994 29-end + 1995 (October 7th, graphic), 1998 (Zionism), 1999 42-end
# ("white colonized state"), 2001 17-end ("move a mountain / we're not leaving"), 2009-2013 (death cult, jihad, Gaza,
# "crazy leftists"), 1994 0-12 (false start). Opens on the stop at the supermarket (IMG_2008, Tal 2026-11-28: "stopping
# him, then he tells his story"); 1987 (an earlier walk-up take) and 2004 (Free Palestine question) are not used.
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from povlib import Pov
p = Pov("pov-finland"); B = p.B
HOOK = [B("1999", "this is one of the most diverse", "entire Middle East.", on="them")]
beats = [
    B("2008", "Excuse me, man.", "pro-Israel? Yeah."),                         # Tal stops him outside the supermarket (his IMG_2008)
    B("1993", "Alright, so what brings you", "here I am.", on="them"),
    B("1994", "So you're not Jewish. Why do you support Israel and", "lied about today.", after=12, on="them"),
    B("2001", "What surprised you the most", "to love it.", on="them"),
    B("1999", "Yeah, I think the amazing thing", "on social media.", on="them"),
    B("2003", "What's the hardest thing", "get over it?"),
    B("2003", "growing up in an incredibly", "and here I am", on="deep"),
    B("2006", "what's your message", "to the world"),
    B("2006", "so if we just celebrate life", "better place", on="them"),
    B("2006", "yo nice to meet you my brother", "welcome to Israel"),
]
if "--hook" in sys.argv:
    beats = HOOK + beats
p.write(beats, "POV: MEETING A GUY FROM\nFINLAND IN ISRAEL \U0001F1EE\U0001F1F1",
        "POV_FINLAND_HOOK_RAW.mp4" if "--hook" in sys.argv else "POV_FINLAND_RAW.mp4",
        fix={"finland": "Finland", "israel": "Israel", "jewish": "Jewish", "middle east": "Middle East", "tal": "Tal"},
        name="edit-hook.json" if "--hook" in sys.argv else "edit.json")
