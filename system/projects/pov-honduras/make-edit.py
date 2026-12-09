# A Messianic Jew from Honduras who came for two weeks of Pesach and stayed nine years, living on the street - and smiles
# every day. "POV: Meeting a Messianic Jew from Honduras in Israel". iCloud IMG_1330, 1331, 1335 (pov-pool).
#   python projects/pov-honduras/make-edit.py [--hook]
# LEFT OUT: 1330 51-56 ("I'm not recording now"), 109-124 (commandments - preachy), 126-end (the addiction he overcame).
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from povlib import Pov
p = Pov("pov-honduras"); B = p.B
HOOK = [B("1331", "when's the last time", "praising the lord", on="them")]
beats = [
    B("1330", "hi excuse me sorry", "i believe in jesus"),                                     # the walk-up
    B("1330", "What makes you happy, man?", "Following the Lord."),
    B("1330", "And I see you're begging.", "nine years? Yeah."),
    B("1330", "Well, I came nine years ago.", "turned into nine years.", on="them"),
    B("1330", "Why did you stay", "serve him here", on="deep"),
    B("1330", "What is it like being a homeless", "provide for you.", on="them"),
    B("1335", "You sleep in a hole", "I'm homeless."),                        # 1335 is framed on his shirt: keep it short
    B("1335", "It's like a capsule.", "Capsule hotel. Yeah.", after=15),
    B("1331", "smile every day", "bye bye", on="them"),
]
if "--hook" in sys.argv:
    beats = HOOK + beats
p.write(beats, "POV: MEETING A MESSIANIC JEW\nFROM HONDURAS IN ISRAEL \U0001F1EE\U0001F1F1",
        "POV_HONDURAS_HOOK_RAW.mp4" if "--hook" in sys.argv else "POV_HONDURAS_RAW.mp4",
        fix={"honduras": "Honduras", "messianic": "Messianic", "jew": "Jew", "jewish": "Jewish", "jesus": "Jesus",
             "the lord": "the Lord", "god": "God", "israel": "Israel", "pesach": "Pesach"},
        name="edit-hook.json" if "--hook" in sys.argv else "edit.json")
