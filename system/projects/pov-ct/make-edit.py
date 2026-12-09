# G, a Black Jew from Connecticut back in Israel for a wedding. "POV: Meeting a Black Jew from Connecticut in Israel".
# iCloud IMG_0967 (one of the clips Tal pointed at). Apple 1080p rendition -> SDR + LUT.
#   python projects/pov-ct/make-edit.py [--hook]
# LEFT OUT: 50-75 (first message answer: swearing), 103-122 (racism question), 123-178 (school, friends who died - heavy),
# 178-200 (Tal's long question + "drama and bullshit").
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from povlib import Pov
p = Pov("pov-ct"); B = p.B
HOOK = [B("0967", "wait you're a black jew", "all over planet", on="them")]
beats = [
    B("0967", "hey excuse me sorry", "oh yeah"),                                                  # the walk-up
    B("0967", "wait you're a black jew", "all over planet", on="them"),
    B("0967", "and what are you doing in israel", "came for a wedding", on="them"),
    B("0967", "What makes you happy?", "great people.", on="them"),
    B("0967", "and what surprised you the most", "so chill it's nice", on="them"),
    B("0967", "So what would be your message", "hateful?"),
    B("0967", "i feel like if people started to meet", "more similar than different", on="deep"),
    B("0967", "if people started spreading more love", "better place man", after=200, on="them"),
    B("0967", "bro nice to meet you man", "bye man", after=205),
]
if "--hook" in sys.argv:
    beats = HOOK + [b for b in beats if "black jew" not in b[4].lower()[:30]]
p.write(beats, "POV: MEETING A BLACK JEW\nFROM CONNECTICUT IN ISRAEL \U0001F1EE\U0001F1F1",
        "POV_CT_HOOK_RAW.mp4" if "--hook" in sys.argv else "POV_CT_RAW.mp4",
        fix={"jew": "Jew", "jews": "Jews", "israel": "Israel", "connecticut": "Connecticut", "tel aviv": "Tel Aviv",
             "europe": "Europe", "tall": "Tal", " g ": " G ", "u.s": "U.S."},
        name="edit-hook.json" if "--hook" in sys.argv else "edit.json")
