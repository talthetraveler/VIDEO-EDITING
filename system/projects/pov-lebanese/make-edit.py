# Ashraf, a Christian from Lebanon who moved to Israel at seven and runs a shawarma shop - "POV: Meeting a Christian from
# Lebanon in Israel". iCloud IMG_2072-2077, 25 Nov 2026 (the shawarma shop Tal pointed at, IMG_2072).
#   python projects/pov-lebanese/make-edit.py [--hook]
# LEFT OUT (political / negative): 2074 9-27, 2075, 2076 0-54 (Hezbollah attacking Christians, forced conversion,
# extremism), 2077 12-33 (gay-flag aside), 2077 77-116 (people killing people, social-media speech).
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from povlib import Pov
p = Pov("pov-lebanese"); B = p.B
HOOK = [B("2076", "As a Christian, you feel", "One million percent.", after=60, on="them")]
beats = [
    B("2072", "As-salamu alaykum.", "Lebanese guy."),
    B("2073", "Are you Muslim?", "Yeah.", after=10, on="them"),
    B("2074", "Why did you move", "than Lebanon.", on="them"),
    B("2076", "As a Christian, you feel", "One million percent.", after=60, on="them"),
    B("2076", "I have a lot of friends,", "everywhere.", after=70, on="them"),
    B("2077", "you have a freedom.", "mean freedom?", on="them"),
    B("2077", "You can dance in the street,", "everyone safe here.", on="them"),   # 2.4-6.2 (gay / pride flag) left out: nothing political
    B("2077", "What your dream man", "die with smile", after=60, on="deep"),
    B("2077", "We have the same blood,", "the same people.", after=115, on="them"),
    B("2077", "Do you have good shawarma?", "Shukran.", after=135),
]
if "--hook" in sys.argv:
    beats = HOOK + [b for b in beats if "million" not in b[4]]
p.write(beats, "POV: MEETING A CHRISTIAN\nFROM LEBANON IN ISRAEL \U0001F1F1\U0001F1E7",
        "POV_LEBANESE_HOOK_RAW.mp4" if "--hook" in sys.argv else "POV_LEBANESE_RAW.mp4",
        fix={"lebanon": "Lebanon", "lebanese": "Lebanese", "druze": "Druze", "habibi": "Habibi", "shukran": "Shukran",
             "salam alaikum": "Salam alaikum"},
        name="edit-hook.json" if "--hook" in sys.argv else "edit.json")
