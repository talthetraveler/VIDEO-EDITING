# "I asked an Arab Christian for the best hummus in Israel". Meta Ray-Ban clips video-3571..3050, 5 Jun 2026, read from
# A:/CLAUDE WORK/pov-src/pov-hummus (copies of A:/FROM LAPTOP/Downloads/VIDEOS OF META). Built in the look of Tal's viral
# Meta-glasses edits (formats/pov-meta-glasses.md section 7): cold open on his sharpest identity question, white box title,
# gold ALL-CAPS captions 1-2 words at ~0.76, no music, warm last line.
#   python projects/pov-hummus/make-edit.py [--hook]      (--hook = the cold-open version)
# LEFT OUT (cut to ~115 s): the hummus order + first plate (3029 35-41, 3009 11-17), the eggplant (3024), Roger's list of
# who works there (3673 123-130, 133-141), the 3059 "wait I don't need to pay" back-and-forth (10-19). video-3571 (an earlier take of the same walk-up), 3673 29-107 and 3573 32-67 (war, "support Israel / support
# Palestine", bomb shelters: rule 7, nothing political), 3019 15-29 (Tal's aside), 3059 44-68 (Europe hates me).
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from povlib import Pov
p = Pov("pov-hummus"); B = p.B
p.ID.update({k[6:10]: v for k, v in list(p.ID.items()) if k.startswith("video-")})   # "video-3029_singular_display" -> "3029"
HOOK = [B("3029", "Wait, you're a Christian", "Yeah, of course.")]
beats = [
    B("3029", "Hello, Asalaamu Alaikum.", "best place of hummus."),                  # the walk-up
    B("3029", "So I heard you speaking Arabic.", "that live here.", on="them"),          # the identity
    B("3029", "do you have the same rights", "Yeah, of course."),
    B("3009", "do you have friends that are Jewish?", "Also Muslim."),
    B("3019", "Wow, thank you so much.", "make me hummus."),
    B("3014", "Wow, you bring us so much food.", "that people don't see."),
    B("3673", "Wait, so what does", "no matter about religion."),
    B("3573", "Wait, so you're a Christian shop", "we're so similar.", on="them"),
    B("3573", "Honestly, it's sad that the world", "tries to divide us."),
    B("3673", "So everyone that works here is Christian?", "Yeah.", after=118),
    B("3673", "We work together.", "we respect each other.", after=130),
    B("3059", "brother the food was so good", "you can't our house"),             # the payoff
    B("3059", "this is the best Arab", "wish more people can see"),
    B("3059", "How many years you've had the shop?", "and now me."),
    B("3050", "We tell everyone, yalla habibi, bye.", "Bye bye, habibi."),
]
if "--hook" in sys.argv:
    beats = HOOK + beats
p.write(beats, "POV: I ASKED AN ARAB CHRISTIAN \u271d\ufe0f\nFOR THE BEST HUMMUS IN ISRAEL \U0001F1EE\U0001F1F1",
        "POV_HUMMUS_HOOK_RAW.mp4" if "--hook" in sys.argv else "POV_HUMMUS_RAW.mp4",
        fix={"elias": "Elias", "ayman": "Ayman", "roger": "Roger", "habibi": "habibi", "hummus": "hummus", "asalaamu alaikum": "Assalamu alaikum", "halal al-salam": "ahlan wa sahlan", "you can't our house": "you can't, our house"},
        name="edit-hook.json" if "--hook" in sys.argv else "edit.json",
        # the viral Meta-glasses look (section 7): gold caps, upright, 2 words, low-middle
        karaokeCase="upper", karaokeItalic=False, karaokeWords=2, capColor=[252, 254, 0], capY=0.76, titleHold=4.0)
