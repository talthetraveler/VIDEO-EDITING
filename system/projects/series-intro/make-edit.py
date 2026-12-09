# SERIES INTRO - Tal's new Israel series opener. Frame.io SHOT IN ISRAEL / NEEDS TO BE EDITED / SERIES UPLOAD (18 Sony clips,
# sideways portrait -> auto transpose). C0062 = the whole script read at a desk; C0045-C0061 = on-camera takes of its lines.
#   python projects/series-intro/make-edit.py
# Takes chosen (Groq transcripts 2026-11-23):
#   war line       C0047 (complete; C0045 says "think about", C0046 is a false start)
#   hitchhiking    C0050 (complete and clean; C0048 swears at the end, C0049 breaks down, C0051 equal - spare)
#   billion views  C0052 (on camera at the railing)
#   most people    C0056 jump-in + "Most people do not know" (C0054/55 cut off)
#   cell phone     C0061, punch-in on "Google" (his note in C0060: "I want to zoom in when you say Google")
#   polio, AI      C0062 desk read - the only takes of those two lines (second read of the AI line is the clean one)
#   series line    C0059 (the only complete one; C0057/58 stop early)
# LEFT OUT: C0062's ending ("so if you're a company or a tech founder...") - never finished, a phone call interrupts it.
import json, os, sys
os.chdir(os.path.dirname(os.path.abspath(__file__)))
WAR = "5d7ca023-9393-4da3-a2d2-7d9f1842842a"
HIKE = "764ed7b5-cad8-46ab-b9f7-5d75f05ff1d8"
BILL = "d0fef070-d114-4c56-a056-8888388a8260"
JUMP = "14730a67-a75f-4b02-984a-231408e4c7ff"
CELL = "3fb72076-a51a-4520-b542-ca35b3ff1e8b"
DESK = "e00b458b-ea7e-4c7d-8dce-fc3f8fde0d0d"
SER = "add0986d-0dd3-427a-9d47-c6176ddc219e"
N = {"nocap": True}
def b(cid, t0, t1, why, **k):
    return [cid, t0, t1, 0.5, why, None, {**N, **k}]
beats = [
 b(WAR, 1.66, 8.55, "HOOK: When people hear the word Israel they only think about war. That's all you see on social media.", keepIn=True),
 b(HIKE, 0.78, 13.56, "After hitchhiking through Pakistan, Jordan, Egypt, ~50 countries with no money... stopped hiding I was Jewish, moved to Israel"),
 b(BILL, 3.96, 13.18, "For the past year, videos that reached nearly a billion views. Not about politics, about people's stories."),
 b(JUMP, 7.45, 10.40, "He jumps into frame: Most people do not know.", keep=True),
 b(CELL, 2.84, 5.90, "The first cell phone was created by a Jewish person, and", keep=True),
 b(CELL, 5.90, 7.26, "...Google. (punch-in, his note)", keep=True, z=[1.3, 1.3], manual=True, y=0.4),
 b(DESK, 45.82, 51.00, "And even the polio vaccine was created by the Jewish people."),
 b(DESK, 61.95, 70.25, "Today Israel has just 10 million people and more than 2,000 AI startups building technology that saves lives", keep=True),
 b(SER, 5.62, 19.85, "But no one sees this on social media. New series: the stories behind the startup founders, the volunteers, the people making this country better"),
]
cfg = {"_brief": "Tal 2026-11-23: 'go to SERIES UPLOAD ... C0062 is the voiceover, the rest are on-camera shots, choose the best one, use Groq to transcribe'.",
 "layout": "vertical", "snap": False, "autoFrame": False, "grade": False, "denoise": 10,
 "captionStyle": "karaoke", "capY": 0.67, "capSize": 74, "capColor": [255, 222, 0],
 "endText": [],
 "captionFix": {"2 000": "2,000", "ai startups": "AI startups", "today israel": "today Israel"},
 "out": "SERIES_INTRO_V1_RAW.mp4", "beats": beats}
sys.path.insert(0, "../../scripts"); from tidy_beats import tidy
cfg["beats"] = tidy(beats)
json.dump(cfg, open("edit.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
