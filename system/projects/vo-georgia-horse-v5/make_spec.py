# voiceF (take F, 2026-11-11): stability 0.22, style 0.60, speed 1.12, no gap squeeze.
# v5 spec for vo-georgia-horse (builder V1, 2026-11-10). Facts: vo-scripts-FINAL #13 told in the past tense; his four syncs (v4 in/outs, Groq re-checked
# in work/georgia-horseback and work/vo-georgia-horse-v5). "We" is Karina, never named, never romance. IMG_3427's "no cash" line and IMG_2855's
# "my boyfriend" are never heard. The 250 euros means no "no money" line. VASHLOVANI is not named (unconfirmed).
import json, os
P = os.path.dirname(os.path.abspath(__file__))
G = "A:/COPY 12/georgia/"
PH = G + "phone clips/"
DR = G + "drone clips/"
X = "A:/CLAUDE WORK/reels/shorts/work/insv/"
R5 = "A:/COPY 12/ALL EDITED VIDEOS. REELS AND MORE FROM TRAVELS/copy_51B72992-2E68-40CF-8895-E927704FA930.MP4"
GF = "C:/Users/taldo/Downloads/videos to edit/system/projects/vo-georgia-horse/gfx/"
H369 = X + "VID_20241009_172401_00_369/VID_20241009_172401_00_369_9x16_960.mp4"
H365 = X + "VID_20241009_172018_00_365/VID_20241009_172018_00_365_9x16_960.mp4"
S = dict(
 name="vo-georgia-horse-v5",
 text=("So the woman who ran our guesthouse in Georgia was taking her horses across the mountains, and we went with her. "
       "It started when a company paid me to film their adventures, and I got a free car for seven days, so we drove it up into Tusheti, on a road that's basically switchbacks the whole way up. "
       "Halfway up, a host from a few nights before passed us. "
       "So the car stayed behind, and we went with her on the horses, making videos the whole way. But getting dressed for it took a while. "
       "After the horses I was on my own again, just a backpack and a camera. "
       "There was a national park ninety kilometers away, so I hitchhiked it, one stranger at a time, and ended up on an empty road at six PM with ten percent battery. "
       "It stopped. An old couple. We couldn't understand a word the other one said, and we laughed the whole way anyway. "
       "Then some shepherds picked me up, and I spotted a guesthouse way off across a field. "
       "The owner's daughter answered the door, I offered her a video for a bed, and she said yes. Georgia, one stranger at a time."),
 look="B-green",
 voice_settings=dict(stability=0.22, similarity_boost=0.8, style=0.6, use_speaker_boost=True, speed=1.12),
 gap_max=9.0, gap_in=9.0, split_vid=999, split_over=999, cap_y=1344, cap_size=54, cap_stroke=4, breaths={}, pop_y=330, allow_short=True, cuts=["But getting dressed for it took a while."],
 pops=[dict(at="into Tusheti", text="TUSHETI", color="yellow", dur=1.2),
       dict(at="ninety kilometers", text="90 KM", color="yellow", dur=1.0),
       dict(at="ten percent battery", text="6 PM  10%", color="yellow", dur=1.0)],
 inserts=[
  dict(open=True, clip=H369, **{"in": 6.62}, dur=3.0, post=0.15,
       why="fix-open: Tal on camera in daylight on horseback, his own line 'We're just like horseback riding through Georgia...' (reframe of 360 VID_..._369; 'We're' at 6.68-6.72 on two Groq passes of the cut). The tail after 'Georgia' is unclear on tape (two passes disagree), so it is not captioned",
       caps=[dict(t0=0.06, t1=2.1, text="We're just like horseback riding through Georgia")]),
  dict(after="few nights before passed us", clip=PH + "IMG_2855.MP4", **{"in": 0.0}, dur=4.0,
       why="the surprise on the road: 'Look who it is! No way!' (cut before 'my boyfriend')",
       caps=[dict(t0=0.0, t1=1.9, text="Look who it is!"), dict(t0=2.98, t1=4.0, text="No way!")]),
  dict(after="ten percent battery", clip=PH + "IMG_3475.MP4", **{"in": 0.0}, dur=4.75,
       why="the problem, live: 'Okay, there's a car coming. Please, please, please stop. If you don't stop, this is gonna be really bad.'",
       caps=[dict(t0=0.02, t1=1.06, text="Okay, there's a car coming."), dict(t0=1.06, t1=2.32, text="Please, please, please stop."),
             dict(t0=2.32, t1=3.14, text="If you don't stop,"), dict(t0=3.14, t1=4.75, text="this is gonna be really bad.")]),
 ],
 shots=[
  {"insert": 0, "clip": H369, "in": 6.62},
  {"at": "So the woman who", "clip": H365, "in": 2.0, "why": "the horses moving out on the mountain road"},
  {"at": "and we went with", "clip": X + "VID_20241009_181937_00_379/VID_20241009_181937_00_379_9x16_960.mp4", "in": 2.0, "why": "riding with the horse guide, daylight"},
  {"at": "It started when a", "clip": PH + "IMG_1576.MP4", "in": 2.5, "why": "Tal on the deal day (audio never heard: it names 250 euros)"},
  {"at": "so we drove it", "clip": DR + "DJI_20241007020202_0356_D.MP4", "in": 2.0, "why": "drone: the road up into Tusheti"},
  {"at": "on a road that's", "clip": DR + "DJI_20241007020752_0366_D.MP4", "in": 0.0, "why": "drone: the switchbacks"},
  {"at": "Halfway up, a host", "clip": PH + "IMG_1576.MP4", "in": 15.5, "why": "Tal in the car on the road"},
  {"insert": 1, "clip": PH + "IMG_2855.MP4", "in": 0.0},
  {"at": "So the car stayed", "clip": DR + "DJI_20241007020752_0366_D.MP4", "in": 4.0, "why": "drone: the car on the mountain road"},
  {"at": "and we went with her on", "clip": X + "VID_20241009_182430_00_383/VID_20241009_182430_00_383_9x16_960.mp4", "in": 2.0, "why": "on horseback with the group, daylight"},
  {"at": "After the horses I", "clip": DR + "DJI_20241012001924_0415_D.MP4", "in": 0.0, "why": "drone: alone on the road"},
  {"at": "just a backpack and", "clip": PH + "IMG_3427.MP4", "in": 8.5, "why": "Tal with his backpack (audio never heard)"},
  {"at": "There was a national", "clip": DR + "DJI_20241012061956_0429_D.MP4", "in": 0.0, "why": "drone: the plains toward the park"},
  {"at": "so I hitchhiked it", "clip": R5, "in": 24.0, "zoom": 1.8, "y": 0.0, "why": "his own reel R5: hitchhiking (muted, its burned caption cropped by the zoom)"},
  {"at": "and ended up on", "clip": PH + "IMG_3474.MP4", "in": 0.5, "why": "the empty road at 6 PM"},
  {"insert": 2, "clip": PH + "IMG_3475.MP4", "in": 0.0},
  {"at": "It stopped. An old", "clip": PH + "IMG_3488.MP4", "in": 0.0, "why": "Tal after the old couple dropped him"},
  {"at": "We couldn't understand a", "clip": R5, "in": 60.0, "zoom": 1.8, "y": 0.0, "why": "R5: in the car with the couple (muted)"},
  {"at": "Then some shepherds picked", "clip": R5, "in": 66.0, "zoom": 1.8, "y": 0.0, "why": "R5: the shepherds' ride (muted)"},
  {"at": "and I spotted a", "clip": DR + "DJI_20241012062441_0435_D.MP4", "in": 0.3, "why": "drone: the guesthouse across the field"},
  {"at": "The owner's daughter answered", "clip": R5, "in": 78.0, "zoom": 1.8, "y": 0.0, "why": "R5: at the guesthouse (muted)"},
  {"at": "I offered her a", "clip": PH + "IMG_3506.MP4", "in": 0.3, "why": "the real guesthouse: the family at their table (replaces the bed card)"},
  {"at": "and she said yes", "clip": PH + "IMG_3509.MP4", "in": 1.0, "why": "the yes, shown: breakfast at the guesthouse the next morning"},
  {"at": "Georgia, one stranger at", "clip": PH + "IMG_3427.MP4", "in": 4.0, "why": "close on Tal's face"},
 ],
)
json.dump(S, open(os.path.join(P, "edit.json"), "w", encoding="utf8"), indent=1, ensure_ascii=False)
print("wrote", len(S["text"].split()), "VO words")
