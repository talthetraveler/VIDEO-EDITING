# "POV: Asking strangers if I can join their Shabbat dinner". iCloud IMG_7002-7024, 7 Aug 2026 (Tal pointed at IMG_7002:
# "another amazing example ... where I joined strangers for Shabbat dinner. And around here there's many clips that
# tell the story"). Apple 1080p rendition -> SDR, hable only (LESSONS 281).
#   python projects/pov-shabbat/make-edit.py [--hook]
# LEFT OUT (cut to ~80 s): IMG_7004 9-23 (Miami small talk, "were you just coming up to people"), IMG_7002 (first door, the dog, the mom said no), IMG_7003/7005 (a retake, the "she's taken" joke about the
# daughters), IMG_7004 30-31 "we already started", the family-name roll call (IMG_7008 12-31), IMG_7011/7013 (retakes of
# the China line), IMG_7016 35-44 + 49-62 (his challenge videos, "I haven't died in Israel yet"), IMG_7018 3.5-36
# (elections / "only democracy in the Middle East": political, rule 7), IMG_7024 (Tal's line about hiding, off-topic here).
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from povlib import Pov
p = Pov("pov-shabbat"); B = p.B
HOOK = [B("7016", "Oh, no, I live in China,", "30 million followers in China?")]
beats = [
    B("7004", "Hi, Shabbat Shalom.", "join your family."),                              # the ask at the door
    B("7004", "Let me ask my mom", "for a second."),
    B("7004", "We're here with the whole family,", "half a year altogether.", on="them"),
    B("7004", "And I'm looking for a place", "That easy?"),                               # the yes
    B("7004", "I'm sorry to interrupt", "Can I?"),
    B("7007", "What do you want to eat?", "thank you so much."),
    B("7008", "Wait, so how many dogs", "Wow, amazing."),
    B("7009", "This looks amazing.", "You're the best."),
    B("7016", "Wait, so do you do", "30 million followers in China?"),       # the twist
    B("7016", "What do you do there?", "just like you do, bro."),
    B("7016", "You've seen my videos before?", "No way."),
    B("7016", "you let me into your house", "my mom did"),
    B("7016", "it's exactly the same content", "my english version"),
    B("7018", "Thank you so much for having me.", "Real pleasure."),                    # warm goodbye
]
if "--hook" in sys.argv:            # the China line opens the video, so it is not repeated at the table
    beats = HOOK + [b for b in beats if not (b[0] == HOOK[0][0] and b[1] < HOOK[0][2] and b[2] > HOOK[0][1])]
p.write(beats, "POV: ASKING STRANGERS IF I CAN\nJOIN THEIR SHABBAT DINNER \U0001F1EE\U0001F1F1",
        "POV_SHABBAT_HOOK_RAW.mp4" if "--hook" in sys.argv else "POV_SHABBAT_RAW.mp4",
        fix={"shabbat": "Shabbat", "china": "China", "chinese": "Chinese", "miami": "Miami", "english": "English", "tal": "Tal"},
        name="edit-hook.json" if "--hook" in sys.argv else "edit.json")
