# "POV: Meeting a Muslim woman in Israel" - her best friend is a religious Jew. iCloud IMG_3595-3617, 26 May 2026 (Tal pointed at
# IMG_3617). Apple 1080p -> SDR (hable only) on A:/CLAUDE WORK/pov-src/pov-bestfriend. Look of his viral edits
# (formats/pov-meta-glasses.md section 7): cold open on the strongest line, white box title, gold caps, no music.
#   python projects/pov-bestfriend/make-edit.py [--hook]     (--hook = cold-open version)
# LEFT OUT (rule 7, nothing political): 3611 32-57 (hiding her identity "after October 7th", "portrayed as terrorists"),
# every "settler" (3611 124-128, 3612, 3616, 3617 0-6 after "religious Jew"), 3617 20-43 (Palestinians, "praying for the
# destruction of Israel"), 3617 70-110 ("apartheid", leading positions, "paid by the government"), 3595 (another woman).
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from povlib import Pov
p = Pov("pov-bestfriend"); B = p.B
HOOK = [B("3611", "I feel safer in Israel as a Muslim woman", "places in the world.", after=99, on="them")]
beats = [
    B("3611", "excuse me sorry so since", "living in israel"),                                    # the walk-up + twist
    B("3611", "what message they have", "arabs"),
    B("3611", "no way yeah and what", "jewish society"),
    B("3611", "as a muslim woman living", "anywhere around the world than Israel.", after=84, on="them"),
    B("3611", "Are you serious?", "it's my home.", after=103),
    B("3617", "So as a Muslim, my best friend", "is a religious Jew", on="them"),
    B("3617", "And they don't hate you", "We all need to live in peace.", on="deep"),
    B("3617", "And I'm Jewish and people", "we're born.", after=44),
    B("3617", "We're all just human", "is.", after=48),
    B("3617", "And what's your favorite part", "being together in the same", after=55),
    B("3611", "the whole picture of israel", "with their own eyes", after=60),
    B("3617", "I hope for a peace", "amen", after=120),                                        # warm ending
]
if "--hook" in sys.argv:
    beats = HOOK + beats
p.write(beats, "POV: MEETING A MUSLIM WOMAN \u262a\ufe0f\nIN ISRAEL \U0001F1EE\U0001F1F1",
        "POV_BESTFRIEND_HOOK_RAW.mp4" if "--hook" in sys.argv else "POV_BESTFRIEND_RAW.mp4",
        fix={"jerusalem": "Jerusalem", "jewish": "Jewish", "jews": "Jews", "muslim": "Muslim", "muslims": "Muslims", "arabs": "Arabs",
             "shalom": "shalom", "salam": "salam", "israeli": "Israeli", "israelis": "Israelis"},
        name="edit-hook.json" if "--hook" in sys.argv else "edit.json",
        karaokeCase="upper", karaokeItalic=False, karaokeWords=2, capColor=[252, 254, 0], capY=0.76, titleHold=4.0)
