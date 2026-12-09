# v5 spec for vo-indonesia-kids-story (builder V1, 2026-11-10). Facts: vo-scripts-FINAL #1; syncs from Groq words in
# work/interaction-indonesia-kids-promise + work/indonesia-kids-reunion; frames looked at on a contact sheet.
import json, os
P = os.path.dirname(os.path.abspath(__file__))
I = "A:/COPY 12/indonesia/"
S = dict(
 name="vo-indonesia-kids-story-v5",
 text=("So I spent a whole day with this family at Mount Bromo in Indonesia, and when it was time to say goodbye, "
       "the kids wouldn't let me leave until I promised I'd come and see them in Jakarta. "
       "And people say that all the time when they travel, see you soon, we'll meet again, and most of the time nobody does. "
       "But this one I meant, so I went. "
       "We met up at a mall in Jakarta, and they just grabbed my hands and walked me around like we'd never been apart. "
       "So then it was selfies, a lot of selfies, peace signs, silly faces, and one of them kept squeezing his cheek against mine so we'd both fit in the frame. "
       "Then they took me out for local food. "
       "A kid at a volcano yelled see you in Jakarta, and a while later there we were, in Jakarta, laughing at the same phone. "
       "So if you tell a kid you're coming back, come back."),
 look="B",
 voice_settings=dict(stability=0.3, similarity_boost=0.8, style=0.45, use_speaker_boost=True, speed=1.05),
 gap_max=0.28, gap_in=0.15, split_vid=999, split_over=999, cap_y=1344, cap_size=54, cap_stroke=4, breaths={}, tail=3.5, pop_y=330,
 pops=[dict(at="Mount Bromo", text="MOUNT BROMO", color="yellow", dur=1.2), dict(at="mall in Jakarta", text="JAKARTA", color="yellow", dur=1.0)],
 inserts=[
  dict(open=True, clip=I+"sony clips/IMG_4563.MP4", **{"in": 0.0}, dur=3.42, post=0.15,
       why="hook: the boy in the red jeep window yelling 'See you in Jakarta!' twice, first word at 0.00",
       caps=[dict(t0=0.0, t1=1.5, text="See you in Jakarta!"), dict(t0=1.5, t1=3.42, text="See you in Jakarta!")]),
  dict(after="they just grabbed my hands", clip=I+"phone clips/IMG_5784.MP4", **{"in": 3.4}, dur=3.6,
       why="the reunion: walking through the mall hand in hand with the boys, 'Let's go!' twice (Groq 3.50, 5.50)",
       caps=[dict(t0=0.1, t1=2.0, text="Let's go!"), dict(t0=2.1, t1=3.5, text="Let's go!")]),
  dict(after="took me out for local food", clip=I+"phone clips/IMG_5830.MP4", **{"in": 6.3}, dur=2.4,
       why="the boy eating noodles, Tal cheering him on: 'Come on, you got it.' (timed from the built interaction cues)",
       caps=[dict(t0=0.7, t1=1.55, text="Come on,"), dict(t0=1.55, t1=2.4, text="you got it.")]),
  dict(after="coming back, come back", clip=I+"phone clips/IMG_5872.MP4", **{"in": 5.1}, dur=3.1, post=0.1,
       why="the close: cheek to cheek in the car, 'I love you too.' The warmest second, so it is the last thing heard",
       caps=[dict(t0=0.25, t1=2.9, text="I love you too.")]),
 ],
 shots=[
  {"insert": 0, "clip": I+"sony clips/IMG_4563.MP4", "in": 0.0},
  {"at": "So I spent a whole day", "clip": I+"sony clips/MAH04476.MP4", "in": 8.0, "rot": "transpose=1", "why": "Tal on horseback at Bromo, the day itself"},
  {"at": "and when it was time", "clip": I+"sony clips/IMG_4563.MP4", "in": 16.3, "why": "the mum waving goodbye at the jeep"},
  {"at": "the kids wouldn't let me leave", "clip": I+"sony clips/IMG_4564.MP4", "in": 0.2, "why": "a boy in the jeep window, the kids who asked"},
  {"at": "until I promised", "clip": I+"sony clips/IMG_4563.MP4", "in": 18.6, "why": "Tal's selfie with the dad and a kid, holding hands at the goodbye: the face on the promise"},
  {"at": "And people say that", "clip": I+"sony clips/MAH04522.MP4", "in": 9.0, "rot": "transpose=2", "why": "a traveller on the Bromo crater rim: people who travel"},
  {"at": "see you soon", "clip": I+"sony clips/IMG_4563.MP4", "in": 10.0, "why": "the boy high-fiving Tal through the jeep window: 'see you soon'"},
  {"at": "and most of the time", "clip": I+"sony clips/MAH04524.MP4", "in": 10.0, "rot": "transpose=1", "why": "the empty crater, steam: nobody does"},
  {"at": "But this one I meant", "clip": I+"phone clips/IMG_5770.MP4", "in": 0.3, "why": "Jakarta skyline at night: so I went"},
  {"at": "We met up at a", "clip": I+"phone clips/IMG_5765.MP4", "in": 0.2, "why": "Tal grinning in the Jakarta mall, a boy at his side"},
  {"at": "and they just grabbed", "clip": I+"phone clips/IMG_5784.MP4", "in": 1.87, "why": "Tal holding both boys' hands, plays straight on into the sync (same take, continuous)"},
  {"insert": 1, "clip": I+"phone clips/IMG_5784.MP4", "in": 3.4},
  {"at": "and walked me around", "clip": I+"phone clips/IMG_5786.MP4", "in": 0.2, "why": "the boys on the escalator with him"},
  {"at": "So then it was selfies", "clip": I+"phone clips/IMG_5790.MP4", "in": 0.0, "why": "a boy's face right in the selfie lens"},
  {"at": "peace signs", "clip": I+"phone clips/IMG_5793.MP4", "in": 0.0, "why": "face anchor ~60%: Tal and the boy grinning into the phone"},
  {"at": "and one of them kept", "clip": I+"phone clips/IMG_5797.MP4", "in": 0.3, "why": "the cheek squeeze, silly faces"},
  {"at": "so we'd both fit", "clip": I+"phone clips/IMG_5795.MP4", "in": 2.0, "why": "both faces squeezed into the frame"},
  {"at": "Then they took me", "clip": I+"phone clips/IMG_5853.MP4", "in": 0.3, "why": "the family table, the boy's peace sign"},
  {"insert": 2, "clip": I+"phone clips/IMG_5830.MP4", "in": 6.3},
  {"at": "A kid at a volcano", "clip": I+"sony clips/IMG_4564.MP4", "in": 2.9, "why": "the callback: the boy at the volcano waving"},
  {"at": "and a while later", "clip": I+"phone clips/IMG_5795.MP4", "in": 10.0, "why": "the two of them laughing at the same phone"},
  {"at": "So if you tell a kid", "clip": I+"phone clips/IMG_5765.MP4", "in": 2.3, "why": "close on Tal's face in the mall for the moral (face anchor 3)"},
  {"insert": 3, "clip": I+"phone clips/IMG_5872.MP4", "in": 5.1},
 ],
)
json.dump(S, open(os.path.join(P, "edit.json"), "w", encoding="utf8"), indent=1, ensure_ascii=False)
print("wrote", len(S["text"].split()), "VO words")
