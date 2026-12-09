# A Palestinian Muslim from the West Bank who works in Israel and wants to live here - "POV: Meeting a Palestinian in Israel".
# iCloud IMG_1501-1504, 6 Nov 2026.   python projects/pov-palestinian/make-edit.py [--hook]
# He agreed on camera to it being posted (1504 126-130). He lives in the West Bank: Tal to decide before posting.
# LEFT OUT (nothing negative / political): 1504 7.5-42.7 (why he left: "bad education, bad government", "taught to support Hamas"),
# 1503 30.6-45.8 (Europe spreads hate), Tal's extremism line 1504 111-120, 1501 (an earlier try), 1503 "just talk to me normally".
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from povlib import Pov
p = Pov("pov-palestinian"); B = p.B
HOOK = [B("1504", "Wait, you were taught", "Unfortunately, yeah.", on="them")]
salam = B("1503", "how are you my brother", "how are you my brother", keepIn=True, keepOut=True)
salam[1:3] = [2.85, 3.85]; salam[4] = "Salam alaikum."   # 2.95-3.75 by energy: WhisperX has no words for it; 3.8-5.35 is dead air (QA)
beats = [
    salam,
    B("1503", "how are you my brother", "nice to meet you my brother"),
    B("1503", "i wanted to ask", "similar"),
    B("1503", "yeah of course", "one god", on="them"),
    B("1503", "i feel like the", "all human beings", after=23),        # _pov_who: this is TAL talking, camera on him
    B("1503", "are you from israel", "you're palestinian", after=45, on="them", a_out=50.20),
    B("1504", "What are you doing", "live in Israel?", on="them"),
    B("1504", "What were you taught", "West Bank?", after=30),
    B("1504", "Wait, you were taught", "Unfortunately, yeah.", on="them"),
    B("1504", "And when you came", "the most?"),
    B("1504", "The most thing that", "treat me,", on="deep"),          # QA: "especially if I'm opposed to" reads as nonsense - cut
    B("1504", "they were too", "too nice.", after=55, on="deep"),
    B("1504", "They were nice to", "Palestinian?", a_in=58.77),
    B("1504", "why should I hate", "They so good", on="them"),
    B("1504", "people start meeting each", "actually are", after=68, a_out=78.08),   # camera swings to Tal: wide
    B("1504", "at the end we all", "same blood", after=78, a_in=79.14),            # both in frame: wide
    B("1504", "what is your message", "the world", after=89),
    B("1504", "i feel like we", "respect each other", after=102.5),  # both in frame: wide
    B("1504", "at the end we're", "family bro.", after=116),       # swing to the two of them: wide
    B("1504", "Habibi.", "together.", after=120, a_in=120.56),
]
if "--hook" in sys.argv:                         # QA: the cold open is not replayed in the body
    beats = HOOK + [b for b in beats if not ("taught" in b[4] and "school" in b[4] or "West Bank?" in b[4] and "taught" in b[4])]
p.write(beats, "POV: MEETING A PALESTINIAN\nWHO WANTS TO LIVE IN ISRAEL \U0001F1EE\U0001F1F1",
        "POV_PALESTINIAN_HOOK_RAW.mp4" if "--hook" in sys.argv else "POV_PALESTINIAN_RAW.mp4",
        fix={"palestinian": "Palestinian", "habibi": "Habibi", "west bank": "West Bank", "god": "God", "abrahamic": "Abrahamic", "bro.": "bro", "they so good": "they're so good"},
        name="edit-hook.json" if "--hook" in sys.argv else "edit.json")
