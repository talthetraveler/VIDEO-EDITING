# "What are three things you're grateful for?" - Thanksgiving street compilation, Tel Aviv beach, 26 Nov 2026
# (iCloud IMG_2093-2105, pov-pool). Fast compilation like pov-happy. LEFT OUT: 2093 (garbled answer), 2106 (the
# "kids could marry" banter), 2104 middle (how the couple met), 2096 ("my new sister" or "girlfriend" - two transcribers disagree).   python projects/pov-grateful/make-edit.py
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from povlib import Pov
p = Pov("pov-grateful"); B = p.B
beats = [
    B("2094", "Excuse me, sorry,", "grateful to be alive.", on="them"),
    B("2100", "So what are three things", "For a friend.", after=8),
    B("2103", "What are you grateful for?", "These are the three.", after=8, on="them"),
    B("2102", "um that i have", "thank god", on="them"),
    B("2104", "Because it's Thanksgiving,", "I'm healthy.", on="them"),
    B("2105", "focus on the good", "better place", on="them"),
]
p.write(beats, "ASKING STRANGERS IN TEL AVIV\nWHAT THEY'RE GRATEFUL FOR \U0001F64F", "POV_GRATEFUL_RAW.mp4",
        fix={"tel aviv": "Tel Aviv", "israel": "Israel", "thanksgiving": "Thanksgiving", "god": "God"}, name="edit.json")
