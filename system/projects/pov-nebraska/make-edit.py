# Christians from Nebraska on a "50 states, one Israel" trip - 250 Americans, one group from every state.
# "POV: Meeting Christians from Nebraska in Israel". iCloud IMG_1808 + 1809 (pov-pool).
#   python projects/pov-nebraska/make-edit.py [--hook]
# LEFT OUT: 1808 43-end + 1809 0-3 (Tal's setup "tell me that"), 1809 17-26 ("not about Israel, forget it").
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from povlib import Pov
p = Pov("pov-nebraska"); B = p.B
HOOK = [B("1809", "if kindness went viral", "better place man", on="them")]
beats = [
    B("1808", "excuse me. Sorry.", "I appreciate it."),                                        # the walk-up
    B("1808", "Dude, what surprised you", "change your opinion.", on="them"),
    B("1809", "So we came here with about", "from Nebraska.", on="them"),
    B("1809", "honestly have hope", "better place man", on="them"),
    B("1809", "thank you guys", "welcome home"),
]
if "--hook" in sys.argv:
    beats = HOOK + beats
p.write(beats, "POV: MEETING CHRISTIANS\nFROM NEBRASKA IN ISRAEL \U0001F1EE\U0001F1F1",
        "POV_NEBRASKA_HOOK_RAW.mp4" if "--hook" in sys.argv else "POV_NEBRASKA_RAW.mp4",
        fix={"nebraska": "Nebraska", "israel": "Israel", "israeli": "Israeli", "america": "America"},
        name="edit-hook.json" if "--hook" in sys.argv else "edit.json")
