# Amir, a Muslim from Malawi, on his first visit to Israel - "POV: Meeting a Muslim from Malawi in Israel".
# iCloud IMG_2110-2112, 26 Nov 2026 (Tal: "IMG_2110, around here we have some Muslim guy, we can make a nice video").
# Source: Apple's 1080p rendition (HLG) -> SDR + the Apple-matched LUT.   python projects/pov-muslim-2112/make-edit.py [--hook]
# LEFT OUT: 2112 109-131 (extremism / politicians / governments - political), 2110 12.9-15 ("one more time" retake),
# 2111 47-58 (which part of Malawi - loose), 2112 0-5 and 10-22 (stutters before the answer).
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from povlib import Pov
p = Pov("pov-muslim-2112"); B = p.B
HOOK = [B("2111", "you're muslim", "we're cousins", after=24, on="them")]
beats = [
    B("2110", "Hi, Salaamu Alaikum.", "Nice to meet you my brother."),
    B("2111", "what are you doing in israel", "israel", after=5),
    B("2111", "I came here to see", "this is my first", after=12.5, on="them"),   # 9.2-12.7 is a false start ("as a religious visitant... I just came here"), Groq on short windows
    B("2111", "welcome my brother", "this is your home", after=20),
    B("2111", "you're muslim", "we are all the same", after=24, on="them"),
    B("2112", "so it's your first time", "the most", after=3),
    B("2112", "you see people are living", "living together", after=21, on="them"),
    B("2112", "What is your message", "to the world, man?", after=53),
    B("2112", "my message", "those names", after=55, on="deep"),
    B("2112", "muslims and jews are more", "preach peace", after=80, on="them"),
    B("2112", "welcome home bro", "in the world", after=133),
]
if "--hook" in sys.argv: beats = HOOK + beats
p.write(beats, "POV: MEETING A MUSLIM\nFROM MALAWI IN ISRAEL \U0001F1EE\U0001F1F1",
        "POV_MALAWI_HOOK_RAW.mp4" if "--hook" in sys.argv else "POV_MALAWI_RAW.mp4",
        fix={"malawi": "Malawi", "amir": "Amir", "allah": "Allah", "a sham": "Hashem", "salaamu alaikum": "Salaamu alaikum",
             "jenislam": "Jerusalem", "golgotha": "Golgotha"},
        name="edit-hook.json" if "--hook" in sys.argv else "edit.json")
