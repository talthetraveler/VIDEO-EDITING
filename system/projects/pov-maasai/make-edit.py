# A Maasai man from Tanzania, Christian, visiting Israel - "POV: Meeting a Maasai in Israel". iCloud IMG_1477 (one 81 s take), 6 Nov.
#   python projects/pov-maasai/make-edit.py [--hook]   (Tal 2026-11-26: "one with the hook, one with just the approach")
# LEFT OUT: "I want you to tell me" (setup), "You have friends that are Muslim? No." (reads wrong out of context).
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from povlib import Pov
p = Pov("pov-maasai"); B = p.B
HOOK = [B("1477", "you're part of the", "maasai tribe", after=19, on="them", y=0.35)]   # QA: head cut at y 0.382
beats = [
    B("1477", "hey excuse me sorry", "tanzania nice"),
    B("1477", "to meet you bro", "my culture", on="them"),
    B("1477", "you're part of the", "maasai tribe", after=19, on="them"),
    B("1477", "what are you doing", "enjoy the city", after=21),            # QA: the camera whips to Tal here - no push
    B("1477", "Are you Jewish?", "I am not."),
    B("1477", "Are you Christian?", "Yes."),
    B("1477", "Wow, amazing.", "Welcome home, brother."),
    B("1477", "what surprised you", "first time?"),     # QA: "Bro, you know" was 2 s of Tal's profile on sky
    B("1477", "What surprised me is", "the city is.", on="them"),
    B("1477", "Amazing things and", "I love hummus.", on="them"),          # QA: 2 s of near-silence between them cut
    B("1477", "You love hummus?", "Yes."),
    B("1477", "Do you have friends", "Yes, I have.", on="them"),
    B("1477", "What is your message", "to the world?", a_in=61.15),   # 59.8-61.0 is a false start ("What is a...", Groq on that window alone); the line is 61.27-62.3
    B("1477", "Leave the social media.", "Yes.", after=66, on="deep"),
    B("1477", "you're my brother.", "Shabbat shalom.", after=71),
]
if "--hook" in sys.argv: beats = HOOK + beats
p.write(beats, "POV: MEETING A MAASAI\nFROM TANZANIA IN ISRAEL \U0001F1EE\U0001F1F1",
        "POV_MAASAI_HOOK_RAW.mp4" if "--hook" in sys.argv else "POV_MAASAI_RAW.mp4",
        fix={"masai": "Maasai", "maasai": "Maasai", "shabbat": "Shabbat", "this is my this is my way": "this is my way", "uh no": "no", "tanzania": "Tanzania", "achseli": "achshav"}, name="edit-hook.json" if "--hook" in sys.argv else "edit.json")
