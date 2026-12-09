# Nigerian PhD student in Israel - "Israel chose me". One phone take, IMG_1033 (2026-10-26), from Tal's TO EDIT zip.
#   python projects/nigeria-phd/make-edit.py
# Full story, chronological. LEFT OUT ON PURPOSE: 18-33 s "they are killing Christians in Nigeria" (nothing
# negative), 66-96 s happy/message (repeats the love-and-peace beat, length), 97-137 s hardest thing (her brother
# again, already told), 172-178 s Tal's "not for the video" aside.
import json, os, sys
os.chdir(os.path.dirname(os.path.abspath(__file__)))
C = "local-96dd375dde73f6b6"   # IMG_1033
N = {"nocap": True}
def b(t0, t1, why, **k):
    return [C, t0, t1, 0.5, why, None, {**N, **k}]
beats = [
 b(2.81, 17.85, "HOOK: are you from Israel? Nigeria. What are you doing here? I just finished my PhD. You came to Israel to get a PhD? Are you Jewish? No, Christian."),
 b(34.41, 36.75, "Why did you choose to come to Israel to study?"),
 b(39.79, 43.95, "Israel chose me. I was inspired to do research"),
 b(44.80, 47.62, "by the loss of my brother. I lost my brother"),
 b(48.61, 50.50, "he was a special child, I lost him", keep=True),
 b(52.36, 56.29, "I was drawn to doing research and I came to Israel", keep=True),
 b(58.98, 63.95, "research in liquid biopsy of glioblastoma"),
 b(145.52, 149.20, "Tal: message to your younger self?"),
 b(151.21, 171.11, "You did it, you pulled through... I was going to be a professor, and I did it. Tal: I'm so proud of you.", keep=True),
 b(179.86, 194.65, "TWIST: did you come here alone? I came alone, but I met my husband here. That's why Israel chose me. He's from Kenya. Wow."),
 b(201.06, 204.20, "END: I'm happy Israel chose you, and welcome home. Thank you."),
]
cfg = {"_brief": "Tal 2026-11-20: 'work on a couple, whatever you want'. Full story from the 2026-10-28 TO EDIT zip (720p Apple export). House look as of 2026-11-16: classic captions, no title, no music, end text.",
 "layout": "vertical", "snap": False, "autoFrame": False, "grade": False, "denoise": 10,
 "captionStyle": "karaoke", "capY": 0.67, "capSize": 74, "capColor": [255, 222, 0],   # 2026-11-20 Tal: "Make captions like this!!!" (his reel Df8FR3ro9e5) - one caps line, spoken word yellow
 "endText": ["Follow our journey as we spread", "kindness and positivity"],
 "out": "NIGERIA_PHD_V3_RAW.mp4", "beats": beats}
sys.path.insert(0, "../../scripts"); from tidy_beats import tidy
cfg["beats"] = tidy(beats)
json.dump(cfg, open("edit.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
