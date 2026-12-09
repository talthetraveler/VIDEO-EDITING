# A German traveller who has been to all 195 countries - Tel Aviv is his favourite city, Israel visit number 17.
# "POV: Meeting a guy who has been to every country". iCloud IMG_1344-1347 (one of the clips Tal pointed at).
#   python projects/pov-germany/make-edit.py [--hook]
# Wording: 1344 7.7 "visiting France" is "visiting friends" (Groq large-v3 and turbo agree) - fixed in the transcript.
# LEFT OUT: 1345 22-28 + 1346 0-3 (religion: "well I am, sorry" then "no, I'm not" - contradictory), 1346 14-27 (first
# message take + "forget the video"), 1346 35-40 (asks for a line to say), 1347 Tal's own travel story.
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from povlib import Pov
p = Pov("pov-germany"); B = p.B
HOOK = [B("1344", "I've been to every country", "favorite city.", on="them")]
beats = [
    B("1344", "Excuse me, sorry.", "every country in the world basically."),                    # the walk-up
    B("1345", "What surprised you the most", "for the first time?"),
    B("1345", "Oh, what surprised me", "Jew, whatever.", on="them"),
    B("1346", "And do you feel safe?", "really like.", on="them"),
    B("1347", "Wait, so why were you running", "really enjoying it.", on="them"),
    B("1346", "So what's your message", "world, man?", after=22),
    B("1346", "People are kinder than you think. I've visited", "always welcomed.", after=22, on="deep"),
]
p.write(HOOK + beats if "--hook" in sys.argv else beats, "POV: MEETING A GUY WHO'S BEEN\nTO EVERY COUNTRY \U0001F1EE\U0001F1F1",
        "POV_GERMANY_HOOK_RAW.mp4" if "--hook" in sys.argv else "POV_GERMANY_RAW.mp4",
        fix={"tel aviv": "Tel Aviv", "israel": "Israel", "germany": "Germany"},
        name="edit-hook.json" if "--hook" in sys.argv else "edit.json")
