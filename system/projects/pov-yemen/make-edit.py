# Hava, 78, born in Israel to parents from Yemen - every Friday she rides her motorbike to deliver Shabbat food to families.
# "POV: Meeting a 78 year old who feeds families every Shabbat". iCloud IMG_0301-0317 (one of the clips Tal pointed at).
#   python projects/pov-yemen/make-edit.py [--hook]
# LEFT OUT: 0301 (an earlier, quieter try of the walk-up), 0304 13-20 + 0305 0-3 (her retakes, "three, two, one, go"),
# 0307 19-95 (she cries about her parents' first baby taken from them on arrival - nothing negative, and she asked for it
# not to be filmed), 0308 13-21 (Tal's speech about hate online), 0317 15-end (Gideon, a second man, and family history).
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from povlib import Pov
p = Pov("pov-yemen"); B = p.B
HOOK = [B("0305", "How old are you?", "you're 50.", on="them")]
beats = [
    B("0304", "Hi, excuse me, sorry.", "They wait for us."),                                   # the walk-up
    B("0305", "Wait, you take this motorbike?", "Of course."),
    B("0305", "How old are you?", "you're 50.", on="them"),
    B("0307", "where are you from", "they suffer in yemen", on="them"),
    B("0307", "I grow up in a family", "to do it.", after=95, on="deep"),
    B("0308", "And what makes you happy?", "That's what I want.", on="them"),
    B("0308", "What is your message to the world?", "world?"),
    B("0308", "My message is the world.", "everything will be okay.", on="them"),
    B("0308", "We need to be together", "human beings.", after=36, on="them"),
    B("0308", "By any chance, can I come", "Yes, I'm good."),
    B("0311", "So this is your Ferrari?", "slow, slow? Yes.", after=3),                            # the ride-along
    B("0317", "are you ready let me help you", "thanks very much"),                            # the delivery
]
if "--hook" in sys.argv:
    beats = HOOK + [b for b in beats if "How old" not in b[4]]
p.write(beats, "POV: MEETING A 78 YEAR OLD\nWHO FEEDS FAMILIES \U0001F1EE\U0001F1F1",
        "POV_YEMEN_HOOK_RAW.mp4" if "--hook" in sys.argv else "POV_YEMEN_RAW.mp4",
        fix={"yemen": "Yemen", "israel": "Israel", "shabbat": "Shabbat", "mashiach": "Mashiach", "hebrew": "Hebrew"},
        name="edit-hook.json" if "--hook" in sys.argv else "edit.json")
