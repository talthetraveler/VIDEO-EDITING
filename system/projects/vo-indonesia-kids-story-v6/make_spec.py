# voiceF (take F, 2026-11-11): stability 0.22, style 0.60, speed 1.12, no gap squeeze.
# v6 of vo-indonesia-kids-story (builder V1, 2026-11-10), Tal's notes on v5: open on the mountain with them, "so I ended up hitchhiking
# (use shots) all around to Jakarta (map animation) and then to meet (pics of me in their house, the sign they drew)".
# New: Bromo-top clips (MAH04511 kids on the crater stairs, MAH04524 Tal at the rim; frames looked at, transpose=2),
# hitchhike shots from interaction-indonesia-hitchhike-montage (Lombok, March 2024: illustrative of his hitchhiking, NOT the Java leg itself),
# gfx/map_java.mp4 (map_build.py), Ken Burns photos gfx/kb_IMG_5860/5864/5866.mp4 (photo_build.py) from the Frame.io HEIC originals.
# Dropped from v5: "And people say that all the time..." and "But this one I meant, so I went." (time for the new beats).
import json, os
P = os.path.dirname(os.path.abspath(__file__))
I = "A:/COPY 12/indonesia/"
G = P.replace(os.sep, "/") + "/gfx/"
S = dict(
 name="vo-indonesia-kids-story-v6",
 text=("So I spent a whole day on top of Mount Bromo in Indonesia with this family, and when it was time to say goodbye, "
       "the kids wouldn't let me leave until I promised I'd come and see them in Jakarta. "
       "So then I ended up hitchhiking, getting in with total strangers, ride after ride, all the way to Jakarta, and then I went to meet them. "
       "We met up at a mall, and they just grabbed my hands and walked me around like we'd never been apart. "
       "So then it was selfies, a lot of selfies, peace signs, silly faces, and one of them kept squeezing his cheek against mine so we'd both fit in the frame. "
       "They took me back to their house, and they drew me a sign, and they took me out for local food. "
       "A kid at a volcano yelled see you in Jakarta, and a while later there we were, in Jakarta, laughing at the same phone. "
       "So if you tell a kid you're coming back, come back."),
 look="B",
 voice_settings=dict(stability=0.22, similarity_boost=0.8, style=0.6, use_speaker_boost=True, speed=1.12),
 gap_max=9.0, gap_in=9.0, split_vid=999, split_over=999, cap_y=1344, cap_size=54, cap_stroke=4, breaths={"and they took me out": 0.6}, tail=3.5, pop_y=330,
 pops=[dict(at="Mount Bromo", text="MOUNT BROMO", color="yellow", dur=1.2)],
 inserts=[
  dict(after="see them in Jakarta", clip=I+"sony clips/IMG_4563.MP4", **{"in": 0.0}, dur=3.42,
       why="the promise, live: the boy in the red jeep window yelling 'See you in Jakarta!' twice",
       caps=[dict(t0=0.0, t1=1.5, text="See you in Jakarta!"), dict(t0=1.5, t1=3.42, text="See you in Jakarta!")]),
  dict(after="they just grabbed my hands", clip=I+"phone clips/IMG_5784.MP4", **{"in": 3.4}, dur=3.6,
       why="the reunion: walking through the mall hand in hand with the boys, 'Let's go!' twice (Groq 3.50, 5.50)",
       caps=[dict(t0=0.1, t1=2.0, text="Let's go!"), dict(t0=2.1, t1=3.5, text="Let's go!")]),
  dict(after="out for local food", clip=I+"phone clips/IMG_5830.MP4", **{"in": 6.3}, dur=2.4,
       why="the boy eating noodles, Tal cheering him on: 'Come on, you got it.'",
       caps=[dict(t0=0.7, t1=1.55, text="Come on,"), dict(t0=1.55, t1=2.4, text="you got it.")]),
  dict(after="coming back, come back", clip=I+"phone clips/IMG_5872.MP4", **{"in": 5.1}, dur=3.1, post=0.1,
       why="the close: cheek to cheek in the car, 'I love you too.'",
       caps=[dict(t0=0.25, t1=2.9, text="I love you too.")]),
 ],
 shots=[
  {"clip": I+"sony clips/MAH04511.MP4", "in": 0.5, "rot": "transpose=2", "why": "hook: the kids climbing the Bromo crater stairs, Tal filming them ('make a video, go, go, go!')"},
  {"at": "on top of Mount", "clip": I+"sony clips/MAH04524.MP4", "in": 44.0, "rot": "transpose=2", "why": "Tal on top at the crater rim, shaka"},
  {"at": "and when it was time", "clip": I+"sony clips/IMG_4563.MP4", "in": 16.3, "why": "the goodbye at the jeep: the mum waving, then Tal holding the boy's hand"},
  {"at": "until I promised", "clip": I+"sony clips/IMG_4564.MP4", "in": 0.2, "why": "a boy in the jeep window, the kids who asked"},
  {"insert": 0, "clip": I+"sony clips/IMG_4563.MP4", "in": 0.0},
  {"at": "So then I ended", "clip": I+"phone clips/IMG_2827.MP4", "in": 0.2, "why": "hitchhiking: Tal in a truck bed, road rushing by (Lombok, illustrative)"},
  {"at": "getting in with total", "clip": I+"phone clips/IMG_2886.MP4", "in": 0.4, "why": "on a heap of cabbages with a fellow passenger (illustrative)"},
  {"at": "ride after ride", "clip": G+"map_java.mp4", "in": 0.0, "layout": "middle", "why": "map: Bromo -> Jakarta, the route lands on the word Jakarta"},
  {"at": "and then I went", "clip": I+"phone clips/IMG_5770.MP4", "in": 0.3, "why": "Jakarta skyline at night"},
  {"at": "We met up at", "clip": I+"phone clips/IMG_5765.MP4", "in": 0.2, "why": "Tal grinning in the Jakarta mall, a boy at his side"},
  {"at": "and they just grabbed", "clip": I+"phone clips/IMG_5784.MP4", "in": 1.87, "why": "Tal holding both boys' hands, plays straight on into the sync (same take, contiguous)"},
  {"insert": 1, "clip": I+"phone clips/IMG_5784.MP4", "in": 3.4},
  {"at": "and walked me around", "clip": I+"phone clips/IMG_5786.MP4", "in": 0.2, "why": "the boys on the escalator with him"},
  {"at": "So then it was selfies", "clip": I+"phone clips/IMG_5790.MP4", "in": 0.0, "why": "a boy's face right in the selfie lens"},
  {"at": "peace signs", "clip": I+"phone clips/IMG_5793.MP4", "in": 0.0, "why": "face anchor: Tal and the boy grinning into the phone"},
  {"at": "and one of them kept", "clip": I+"phone clips/IMG_5797.MP4", "in": 0.3, "why": "the cheek squeeze, silly faces"},
  {"at": "so we'd both fit", "clip": I+"phone clips/IMG_5795.MP4", "in": 2.0, "why": "both faces squeezed into the frame"},
  {"at": "They took me back", "clip": G+"kb_IMG_5860.mp4", "in": 0.0, "why": "photo, push-in: the kids drawing on the floor of their house"},
  {"at": "and they drew me", "clip": G+"kb_IMG_5864.mp4", "in": 0.0, "why": "photo, push-in: the sign they drew, 'Tal and Carmen, thank you, I happy, Bule and local'"},
  {"at": "and they took me out", "clip": I+"phone clips/IMG_5853.MP4", "in": 0.3, "why": "the family table, the boy's peace sign"},
  {"insert": 2, "clip": I+"phone clips/IMG_5830.MP4", "in": 6.3},
  {"at": "A kid at a volcano", "clip": I+"sony clips/IMG_4564.MP4", "in": 2.9, "why": "the callback: the boy at the volcano waving"},
  {"at": "and a while later", "clip": I+"phone clips/IMG_5795.MP4", "in": 10.0, "why": "the two of them laughing at the same phone"},
  {"at": "So if you tell a kid", "clip": G+"kb_IMG_5866.mp4", "in": 0.0, "why": "photo, push-in: their drawing 'I love you, Tal and Carmen' under the moral"},
  {"insert": 3, "clip": I+"phone clips/IMG_5872.MP4", "in": 5.1},
 ],
)
json.dump(S, open(os.path.join(P, "edit.json"), "w", encoding="utf8"), indent=1, ensure_ascii=False)
print("wrote", len(S["text"].split()), "VO words")
