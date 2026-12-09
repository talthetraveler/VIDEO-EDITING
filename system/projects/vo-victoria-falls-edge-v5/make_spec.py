# voiceF (take F, 2026-11-11): stability 0.22, style 0.60, speed 1.12, no gap squeeze.
# v5 spec for vo-victoria-falls-edge (builder V1, 2026-11-10). Facts: vo-scripts-FINAL #5 + his own syncs (Rule 0).
# Groq words: work/interaction-victoria-falls-edge (5856, C0164), work/vo-victoria-falls-edge-v5 (C0896, C0184). Frames looked at.
# Dropped from the FINAL text: the grandpa tease "but that's the next video" (VO-STYLE-SPEC 11.9: never an unpaid promise).
# Never used: C0134/C0138/C0139 (border words); C0896's "nearly 30 countries / 19 years old" lines (2018 numbers).
import json, os
P = os.path.dirname(os.path.abspath(__file__))
V = "A:/COPY 12/Africa Tour - Ethiopia, tanz, vic falls/"
C2 = V + "sd card 2/PRIVATE/M4ROOT/CLIP/"
C896 = V + "sd card 1/SD CARD 1/CLIP/Mp4 vids/C0896.MP4"
I = V + "iCloud Photos/"
S = dict(
 name="vo-victoria-falls-edge-v5",
 text=("There's a spot at the top of Victoria Falls called Angel's Pool, where you can sit right on the edge of the waterfall, and I got there without paying for the tour. "
       "A few nights before, I was calling tour companies until two in the morning. "
       "And finally, somebody said yes. "
       "So on the day, a boat took us out to an island, and from there you go in with a guide. "
       "Mine was called Steven, and right before we went in, I asked him one thing. "
       "And then I was just sitting there, right on the edge."),
 look="B-green",
 voice_settings=dict(stability=0.22, similarity_boost=0.8, style=0.6, use_speaker_boost=True, speed=1.12),
 gap_max=9.0, gap_in=9.0, split_vid=999, split_over=999, cap_y=1344, cap_size=54, cap_stroke=4, breaths={}, pop_y=330,
 tail=8.0,
 pops=[dict(at="Angel's Pool", text="ANGEL'S POOL", color="yellow", dur=1.2),
       dict(at="two in the morning", text="2 AM", color="yellow", dur=1.0)],
 inserts=[
  dict(open=True, clip=I+"IMG_5856-1.MP4", **{"in": 10.45}, dur=3.95, post=0.15,
       why="hook (LESSONS 187): Tal in the pool at the lip, 'I'm right now here sitting on the edge of the waterfalls' (Groq 10.50-14.34)",
       caps=[dict(t0=0.05, t1=1.55, text="I'm right now here"), dict(t0=1.55, t1=2.95, text="sitting on the edge"), dict(t0=2.95, t1=3.95, text="of the waterfalls")]),
  dict(after="until two in the morning", clip=C896, **{"in": 107.27}, dur=5.35, x=0.43,
       why="the ask in his own words (Rule 0): 'We'll shoot content for you and in exchange, you'll give us the tours for free' (Groq 107.32-112.62)",
       caps=[dict(t0=0.05, t1=1.85, text="We'll shoot content for you"), dict(t0=1.85, t1=3.1, text="and in exchange,"), dict(t0=3.1, t1=5.35, text="you'll give us the tours for free")]),
  dict(after="somebody said yes", clip=C896, **{"in": 162.55}, dur=4.85, x=0.43,
       why="the yes, the turn: 'Yo, no way! I just got right now a tour for free! Let's go!' (Groq 162.66-167.34)",
       caps=[dict(t0=0.1, t1=1.25, text="Yo, no way!"), dict(t0=1.7, t1=3.4, text="I just got right now"), dict(t0=3.4, t1=4.3, text="a tour for free!"), dict(t0=4.3, t1=4.85, text="Let's go!")]),
  dict(after="I asked him one thing", clip=C2+"C0164.MP4", **{"in": 10.2}, dur=1.9, x=0.78,
       why="the ask at the edge, and Steven's laugh: 'So, can I hold you?' 'Yeah, whatever.' (Groq 10.52-12.00)",
       caps=[dict(t0=0.3, t1=0.9, text="So, can I hold you?"), dict(t0=0.95, t1=1.9, text="Yeah, whatever.")]),
  dict(after="there, right on the edge", clip=I+"IMG_5856-1.MP4", **{"in": 17.2}, dur=3.95,
       why="the payoff in his words at the lip: 'In the middle of Victoria Falls. Crazy.' (Groq 17.32-21.04)",
       caps=[dict(t0=0.12, t1=1.8, text="In the middle of Victoria Falls"), dict(t0=2.7, t1=3.95, text="Crazy.")]),
  dict(chain=True, clip=C2+"C0184.MP4", **{"in": 7.1}, dur=3.4, x=0.38, post=0.2,
       why="the close to camera, a verdict line not a reaction: 'Probably one of the most beautiful places I've ever seen in my life' (Groq 7.16-~10.4)",
       caps=[dict(t0=0.06, t1=1.1, text="Probably one of the most"), dict(t0=1.1, t1=2.45, text="beautiful places I've ever seen"), dict(t0=2.45, t1=3.4, text="in my life")]),
 ],
 shots=[
  {"insert": 0, "clip": I+"IMG_5856-1.MP4", "in": 10.45},
  {"at": "There's a spot at", "clip": I+"IMG_5856-1.MP4", "in": 14.49, "why": "same take, contiguous: the camera rolls over the lip and the drop"},
  {"at": "called Angel's Pool", "clip": I+"IMG_5857.MP4", "in": 4.4, "why": "the shot pointing down over the falls, rainbow: the edge"},
  {"at": "and I got there", "clip": C2+"C0162.MP4", "in": 2.5, "x": 0.43, "why": "Tal grinning on the way to the edge, the 'for free' day"},
  {"at": "A few nights before", "clip": C896, "in": 103.53, "x": 0.43, "why": "Tal on the phone calling tour companies, plays straight into his own pitch (same take, contiguous)"},
  {"insert": 1, "clip": C896, "in": 107.27, "x": 0.43},
  {"at": "And finally, somebody", "clip": I+"IMG_5855.MP4", "in": 9.0, "why": "flash-forward: Tal in the middle of Angel's Pool"},
  {"insert": 2, "clip": C896, "in": 162.55, "x": 0.43},
  {"at": "So on the day", "clip": C2+"C0136.MP4", "in": 2.0, "x": 0.4, "why": "the guide explaining the boat to Livingstone Island"},
  {"at": "and from there you", "clip": C2+"C0142.MP4", "in": 4.5, "x": 0.45, "why": "the guide on the morning: 'where are we going today?'"},
  {"at": "Mine was called Steven", "clip": C2+"C0164.MP4", "in": 6.69, "x": 0.78, "why": "Steven at the pool, plays straight into the ask (same take, contiguous)"},
  {"insert": 3, "clip": C2+"C0164.MP4", "in": 10.2, "x": 0.78},
  {"at": "And then I was", "clip": I+"IMG_5855.MP4", "in": 12.0, "why": "Tal sitting in the pool at the edge"},
  {"insert": 4, "clip": I+"IMG_5856-1.MP4", "in": 17.2},
  {"insert": 5, "clip": C2+"C0184.MP4", "in": 7.1, "x": 0.38},
 ],
)
json.dump(S, open(os.path.join(P, "edit.json"), "w", encoding="utf8"), indent=1, ensure_ascii=False)
print("wrote", len(S["text"].split()), "VO words")
