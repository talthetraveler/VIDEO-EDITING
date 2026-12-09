# A pastor from the US bringing 500 pastors to Israel - finishing Martin Luther King's 1968 plan ("unfinished business").
# "POV: Meeting a pastor bringing 500 pastors to Israel". iCloud IMG_1325 + 1327 (pov-pool).
#   python projects/pov-pastor/make-edit.py [--hook]
# LEFT OUT: 1325 41-50 (Tal's setup "explain that to me"), 1325 107-end (issues back home / lies on social media - preachy),
# 1327 23-35 (op-ed / press detail).
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from povlib import Pov
p = Pov("pov-pastor"); B = p.B
HOOK = [B("1325", "he had a dream of bringing", "pastors to israel", on="them")]
beats = [
    B("1325", "Hey, excuse me. Sorry.", "going to be huge."),                                 # the walk-up
    B("1325", "Wait, so you're a Christian", "20 years."),
    B("1325", "wait so you're bringing 500 pastors", "trip never happens", on="them"),
    B("1325", "So me and a few buddies,", "unfinished business.", after=60, on="them"),
    B("1325", "We had 1,000 passengers sign up.", "It's happening.", after=60, on="deep"),
    B("1327", "when there's an anti-semitic event", "shoulder to shoulder initiative.", on="them"),
    B("1327", "It's Saturday people today,", "Sunday people tomorrow.", on="them"),
]
if "--hook" in sys.argv:
    beats = HOOK + beats
p.write(beats, "POV: MEETING A PASTOR BRINGING\n500 PASTORS TO ISRAEL \U0001F1EE\U0001F1F1",
        "POV_PASTOR_HOOK_RAW.mp4" if "--hook" in sys.argv else "POV_PASTOR_RAW.mp4",
        fix={"martha luther king": "Martin Luther King", "david ben gurin": "David Ben-Gurion", "israel": "Israel",
             "jewish": "Jewish", "anti-semitic": "antisemitic"},
        name="edit-hook.json" if "--hook" in sys.argv else "edit.json")
