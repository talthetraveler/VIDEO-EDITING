# "What makes you happy?" - fast street compilation, Tel Aviv promenade, 10 Oct 2026 (iCloud IMG_9902-9916).
# Tal 2026-11-26: a fast compilation like his TikTok reference; 2026-11-27 "make anything".
# Only the clips with an answer on camera (9906/9908/9909/9911/9917 end on the question). LEFT OUT: 9905 "Sex." and
# 9912 "Happy is..." (cut off mid-answer).   python projects/pov-happy/make-edit.py
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from povlib import Pov
p = Pov("pov-happy"); B = p.B
beats = [
    B("9902", "Excuse me, sorry.", "as well."),                 # one take: "Money." alone is 0.9 s, a flash
    B("9904", "Sorry, what makes", "I don't know."),
    B("9910", "And what makes you", "to gym.", after=8.5),
    B("9910", "What makes you happy?", "To basketball.", after=11.0),
    B("9903", "What makes you happy?", "this video.", after=4.0),
    B("9903", "And what makes you", "Freedom.", after=8.5),
    B("9905", "What makes you happy?", "Being thankful", after=6.8),
    B("9905", "and living life", "under the sun.", after=12.0),
    B("9916", "What makes you happy?", "Everything.", after=4.0, on="them"),
]
p.write(beats, "ASKING STRANGERS IN TEL AVIV\nWHAT MAKES YOU HAPPY? \U0001F60A", "POV_HAPPY_RAW.mp4",
        fix={"this video": "this view", "tel aviv": "Tel Aviv"}, name="edit.json")
