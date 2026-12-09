# voiceF (take F, 2026-11-11): stability 0.22, style 0.60, speed 1.12, no gap squeeze.
# v6 of vo-ecuador-tribe (builder V1, 2026-11-11), Tal's new structure: open on him under the tarp, "on the way to one of the last
# hunter-gatherer tribes", the nearly-$10,000 his followers raised (Tal confirmed 2026-10-31; "in 24 hours" is his own words today),
# "this is how it all started", then his own Miami line holding the $100 bill (long form 4K Video Edit.mp4 11.68-19.26, the bill is in
# frame at ~13.5), then the story. Rules kept from the v5 review: no text cards, no blurry/extreme close-ups (Sony landscape faces use
# layout "middle" = the whole 16:9 frame), every tribe shot cropped chest-up, IMG_6434 (river group, bare torsos) not used.
# Never used: IMG_6057 after 7.9 s ("they will kill you"), IMG_6230 after 12.7 s (names a donor), 00034 (night, kids), the rain ceremony.
# Groq words: work/vo-ecuador-tribe-v5 (IMG_6057, 00033, LF4K_0-75) + v4 in/outs (00328, 00099).
import json, os
P = os.path.dirname(os.path.abspath(__file__))
E = "A:/COPY 12/Ecuador/"
SV = E + "sony videos/"
IP = E + "iphone clips/"
LF = E + "long form/4K Video Edit.mp4"
SFX = "A:/CLAUDE WORK/reels/shorts/sfx/"
S = dict(
 name="vo-ecuador-tribe-v6",
 text=("I was on my way to one of the last hunter-gatherer tribes on earth, and in twenty-four hours, the people who follow me raised nearly ten thousand dollars for them. "
       "This is how it all started. I flew to Ecuador with no plan. "
       "I got myself to a town called Coca, some of it on my skateboard holding onto the back of whatever was moving, and found the son of a Waorani leader. "
       "He offered me the normal trip, with a translator and a chef, and I said no, whatever you eat, I eat, wherever you sleep, I sleep. "
       "So then a guide told me Bameno was eleven or twelve hours up the river, and then he told me a little more than I wanted to know. "
       "By dark we had no map and no food left. "
       "Then an elder called Minigua took out his blowgun. He missed, and missed again, then put a dart straight through the fruit and handed it to me. "
       "A few days later I dented one of their cooking pots, so I promised her a new one, posted one story about it, and the people who follow me did the rest. "
       "A canoe went back up that river full of pots and rice, without me in it."),
 look="C",
 voice_settings=dict(stability=0.22, similarity_boost=0.8, style=0.6, use_speaker_boost=True, speed=1.12),
 gap_max=9.0, gap_in=9.0, split_vid=999, split_over=999, cap_y=1344, cap_size=54, cap_stroke=4, breaths={}, pop_y=330,
 pops=[dict(at="nearly ten thousand dollars", text="$10,000", color="yellow", dur=1.4),
       dict(at="town called Coca", text="COCA", color="white", dur=1.0),
       dict(at="eleven or twelve hours", text="11-12 HOURS", color="yellow", dur=1.2)],
 sfx=[dict(at="nearly ten thousand dollars", file=SFX + "boom.mp3", off=0.0),
      dict(at="eleven or twelve hours", file=SFX + "ding.mp3", off=0.0)],
 inserts=[
  dict(open=True, clip=IP + "IMG_6057.MP4", **{"in": 0.0}, dur=7.9, post=0.15,
       why="cold open (Tal): him under the tarp, speaking: '(We're) currently hiding under this tarp right now because we're going to be passing by an area where there's a tribe that has no contact with the outside world' (Groq 0.00-7.88; stops before 'and if they see a gringo')",
       caps=[dict(t0=0.0, t1=1.94, text="Hiding under this tarp right now"), dict(t0=1.94, t1=3.8, text="because we're passing by an area"),
             dict(t0=3.8, t1=5.62, text="where there's a tribe"), dict(t0=5.62, t1=7.9, text="with no contact with the outside world")]),
  dict(after="Ecuador with no plan", clip=LF, **{"in": 11.68}, dur=7.62,
       why="his own words in Miami, holding up the $100 bill: 'I'm only bringing $100. Let's see what I can do in Ecuador with $100. Let's see how long it lasts. When it runs out, I'm back home.' (Groq 11.68-19.26)",
       caps=[dict(t0=0.0, t1=2.3, text="I'm only bringing $100"), dict(t0=2.3, t1=4.4, text="Let's see what I can do in Ecuador"),
             dict(t0=4.4, t1=5.76, text="Let's see how long it lasts"), dict(t0=5.76, t1=7.62, text="When it runs out, I'm back home")]),
  dict(after="than I wanted to know", clip=SV + "00328.MTS", **{"in": 29.22}, dur=2.4,
       why="the warning lands on his face: 'Okay, better you don't tell me this.' (v4 verified)",
       caps=[dict(t0=0.0, t1=0.94, text="Okay, better you"), dict(t0=0.94, t1=2.3, text="don't tell me this.")]),
  dict(after="no map and no food left", clip=SV + "00033 (1).MTS", **{"in": 3.40}, dur=6.05,
       why="the turn in his words, at night: 'we saw some light and we just approached it, and I think we ended up at his family's house. They're all staring at me.' (Groq 3.46-9.44)",
       caps=[dict(t0=0.06, t1=1.0, text="We saw some light"), dict(t0=1.0, t1=2.7, text="and we just approached it"),
             dict(t0=2.7, t1=4.8, text="and I think we ended up at his family's house"), dict(t0=5.0, t1=6.05, text="They're all staring at me")]),
  dict(after="and handed it to me", clip=SV + "00099 (1).MTS", **{"in": 57.5}, dur=3.75,
       why="the payoff: 'I hit it on my first try. No way! Oh my god!' (v4 verified)",
       caps=[dict(t0=0.0, t1=2.05, text="I hit it on my first try."), dict(t0=2.05, t1=3.7, text="No way! Oh my god!")]),
 ],
 shots=[
  {"insert": 0, "clip": IP + "IMG_6057.MP4", "in": 0.0},
  {"at": "I was on my", "clip": E + "drone/DJI_20240616121342_0125_D.MP4", "in": 1.0, "why": "the jungle from above: where he was going"},
  {"at": "and in twenty-four hours", "clip": IP + "IMG_6230.MP4", "in": 13.0, "why": "Tal in the village the day the donations came in (audio never heard: it names a donor)"},
  {"at": "raised nearly ten thousand", "clip": IP + "IMG_6425.MP4", "in": 1.0, "why": "real proof: the canoe being loaded with what the money bought; $10,000 pop + boom"},
  {"at": "This is how it", "clip": LF, "in": 8.48, "x": 0.55, "why": "Tal in his Miami apartment, plays straight on into his own line (same take, contiguous)"},
  {"insert": 1, "clip": LF, "in": 11.68, "x": 0.55},
  {"at": "I got myself to", "clip": SV + "00312.MTS", "in": 3.0, "why": "Tal arriving in Coca"},
  {"at": "some of it on", "clip": IP + "IMG_5934.MP4", "in": 0.5, "why": "the skate tow, holding onto a moving truck"},
  {"at": "and found the son", "clip": SV + "00320.MTS", "in": 33.0, "x": 0.43, "why": "the man himself: the son of the Waorani leader, in his red shirt"},
  {"at": "He offered me the", "clip": SV + "00320.MTS", "in": 35.58, "layout": "middle", "why": "same take, contiguous, opened out to the full frame: Tal and the son side by side"},
  {"at": "whatever you eat", "clip": IP + "IMG_6230.MP4", "in": 0.5, "why": "Tal living in the village (replaces the rule card)"},
  {"at": "So then a guide", "clip": SV + "00325.MTS", "in": 12.5, "layout": "middle", "why": "the guide saying 'eleven, twelve hours' (full frame, not a face close-up)"},
  {"at": "and then he told", "clip": SV + "00327.MTS", "in": 0.5, "layout": "middle", "why": "the guide's warning (audio never heard)"},
  {"insert": 2, "clip": SV + "00328.MTS", "in": 29.22, "layout": "middle"},
  {"at": "By dark we had", "clip": IP + "IMG_6057.MP4", "in": 30.0, "why": "on the river with his driver, the long day"},
  {"insert": 3, "clip": SV + "00033 (1).MTS", "in": 3.40, "layout": "middle"},
  {"at": "Then an elder called", "clip": SV + "00090 (1).MTS", "in": 20.0, "x": 0.62, "why": "Tal and Minigua, chest-up"},
  {"at": "He missed, and missed", "clip": SV + "00098 (1).MTS", "in": 1.0, "zoom": 1.4, "x": 0.52, "y": 0.05, "why": "Minigua with the blowgun, cropped chest-up, one continuous take through the dart"},
  {"at": "and handed it to", "clip": SV + "00090 (1).MTS", "in": 14.0, "zoom": 1.5, "y": 0.05, "why": "the blowgun handed over, chest-up"},
  {"insert": 4, "clip": SV + "00099 (1).MTS", "in": 57.5, "zoom": 1.5, "y": 0.1},
  {"at": "A few days later", "clip": SV + "00121 (1).MTS", "in": 1.0, "x": 0.6, "why": "Tal on the river, days later"},
  {"at": "so I promised her", "clip": IP + "IMG_6230.MP4", "in": 24.0, "why": "Tal in the village, the story (audio never heard)"},
  {"at": "and the people who follow me did", "clip": E + "drone/DJI_20240617063249_0126_D.MP4", "in": 0.5, "why": "the river from above, the way the canoe went"},
  {"at": "A canoe went back", "clip": IP + "IMG_6425.MP4", "in": 6.0, "why": "the canoe going back up the river: the last line"},
 ],
)
json.dump(S, open(os.path.join(P, "edit.json"), "w", encoding="utf8"), indent=1, ensure_ascii=False)
print("wrote", len(S["text"].split()), "VO words")
