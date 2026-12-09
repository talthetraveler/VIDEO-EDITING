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
 voice_settings=dict(stability=0.3, similarity_boost=0.8, style=0.45, use_speaker_boost=True, speed=1.05),
 gap_max=0.28, gap_in=0.15, split_vid=999, split_over=999, cap_y=1344, cap_size=54, cap_stroke=4, breaths={}, pop_y=330, allow_short=True,
 pops=[dict(at="into Tusheti", text="TUSHETI", color="yellow", dur=1.2),
       dict(at="ninety kilometers", text="90 KM", color="yellow", dur=1.0),
       dict(at="ten percent battery", text="6 PM  10%", color="yellow", dur=1.0)],
 inserts=[
  dict(open=True, clip=PH + "IMG_2861.MP4", **{"in": 4.52}, dur=4.9, post=0.15,
       why="hook, his face in the village: 'she told us that she's doing a huge horse migration trip through the mountains of Tusheti' (Groq 4.56-9.34)",
       caps=[dict(t0=0.04, t1=0.76, text="She told us that"), dict(t0=0.76, t1=2.1, text="she's doing a huge"),
             dict(t0=2.1, t1=3.34, text="horse migration trip"), dict(t0=3.34, t1=4.9, text="through the mountains of Tusheti")]),
  dict(after="few nights before passed us", clip=PH + "IMG_2855.MP4", **{"in": 0.0}, dur=4.0,
       why="the surprise on the road: 'Look who it is! No way!' (cut before 'my boyfriend')",
       caps=[dict(t0=0.0, t1=1.9, text="Look who it is!"), dict(t0=2.98, t1=4.0, text="No way!")]),
  dict(after="getting dressed for it took a while", clip=PH + "IMG_3217.MP4", **{"in": 0.0}, dur=5.6,
       why="his own line, face anchor mid-reel: 'I feel like I'm getting prepared for a war. Like you're putting on my armor.' (stops before 'ankle')",
       caps=[dict(t0=0.0, t1=2.1, text="I feel like I'm"), dict(t0=2.1, t1=3.8, text="getting prepared for a war."),
             dict(t0=4.34, t1=4.95, text="Like you're putting"), dict(t0=4.95, t1=5.6, text="on my armor.")]),
  dict(after="ten percent battery", clip=PH + "IMG_3475.MP4", **{"in": 0.0}, dur=4.75,
       why="the problem, live: 'Okay, there's a car coming. Please, please, please stop. If you don't stop, this is gonna be really bad.'",
       caps=[dict(t0=0.02, t1=1.06, text="Okay, there's a car coming."), dict(t0=1.06, t1=2.32, text="Please, please, please stop."),
             dict(t0=2.32, t1=3.14, text="If you don't stop,"), dict(t0=3.14, t1=4.75, text="this is gonna be really bad.")]),
 ],
 shots=[
  {"insert": 0, "clip": PH + "IMG_2861.MP4", "in": 4.52},
  {"at": "So the woman who", "clip": H369, "in": 0.0, "why": "his face on horseback in the mountains"},
  {"at": "and we went with", "clip": H365, "in": 2.0, "why": "the horses moving out"},
  {"at": "It started when a", "clip": PH + "IMG_1576.MP4", "in": 2.5, "why": "Tal on the deal day (audio never heard: it names 250 euros)"},
  {"at": "so we drove it", "clip": DR + "DJI_20241007020202_0356_D.MP4", "in": 2.0, "why": "drone: the road up into Tusheti"},
  {"at": "on a road that's", "clip": DR + "DJI_20241007020752_0366_D.MP4", "in": 0.0, "why": "drone: the switchbacks"},
  {"at": "Halfway up, a host", "clip": PH + "IMG_1576.MP4", "in": 15.5, "why": "Tal in the car on the road"},
  {"insert": 1, "clip": PH + "IMG_2855.MP4", "in": 0.0},
  {"at": "So the car stayed", "clip": DR + "DJI_20241007020752_0366_D.MP4", "in": 4.0, "why": "drone: the car on the mountain road"},
  {"at": "and we went with her on", "clip": H369, "in": 3.5, "why": "on horseback with her"},
  {"at": "But getting dressed for", "clip": H365, "in": 6.0, "why": "the horse camp"},
  {"insert": 2, "clip": PH + "IMG_3217.MP4", "in": 0.0},
  {"at": "After the horses I", "clip": DR + "DJI_20241012001924_0415_D.MP4", "in": 0.0, "why": "drone: alone on the road"},
  {"at": "just a backpack and", "clip": PH + "IMG_3427.MP4", "in": 8.5, "why": "Tal with his backpack (audio never heard)"},
  {"at": "There was a national", "clip": DR + "DJI_20241012061956_0429_D.MP4", "in": 0.0, "why": "drone: the plains toward the park"},
  {"at": "so I hitchhiked it", "clip": R5, "in": 24.0, "zoom": 1.8, "y": 0.0, "why": "his own reel R5: hitchhiking (muted, its burned caption cropped by the zoom)"},
  {"at": "and ended up on", "clip": PH + "IMG_3474.MP4", "in": 0.5, "why": "the empty road at 6 PM"},
  {"insert": 3, "clip": PH + "IMG_3475.MP4", "in": 0.0},
  {"at": "It stopped. An old", "clip": PH + "IMG_3488.MP4", "in": 0.0, "why": "Tal after the old couple dropped him"},
  {"at": "We couldn't understand a", "clip": R5, "in": 60.0, "zoom": 1.8, "y": 0.0, "why": "R5: in the car with the couple (muted)"},
  {"at": "Then some shepherds picked", "clip": R5, "in": 66.0, "zoom": 1.8, "y": 0.0, "why": "R5: the shepherds' ride (muted)"},
  {"at": "and I spotted a", "clip": DR + "DJI_20241012062441_0435_D.MP4", "in": 0.3, "why": "drone: the guesthouse across the field"},
  {"at": "The owner's daughter answered", "clip": R5, "in": 78.0, "zoom": 1.8, "y": 0.0, "why": "R5: at the guesthouse (muted)"},
  {"at": "I offered her a", "clip": GF + "bed.png", "in": 0, "why": "card: GAVE a video, GOT a bed"},
  {"at": "Georgia, one stranger at", "clip": PH + "IMG_3427.MP4", "in": 4.0, "why": "close on Tal's face"},
 ],
)
json.dump(S, open(os.path.join(P, "edit.json"), "w", encoding="utf8"), indent=1, ensure_ascii=False)
print("wrote", len(S["text"].split()), "VO words")
