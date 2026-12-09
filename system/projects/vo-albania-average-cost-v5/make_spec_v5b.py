# v5 spec for vo-albania-average-cost (builder V1, 2026-11-10). Facts: vo-scripts-FINAL #3 + his own syncs.
# Groq words: work/interaction-albania-free-porsche (0105, 0109), work/vo-albania-average-cost-v5 (0118, 0132). Frames looked at.
# 0105 after ~12 s has police in the background: not used. 0100's audio ("snuck it right in") never plays; picture only.
import json, os
P = os.path.dirname(os.path.abspath(__file__))
A = "A:/COPY 12/albania/gopro vlog/DJI_2025"
c = lambda n: A + n + "_D.MP4"
S = dict(
 name="vo-albania-average-cost-v5",
 text=("Three days in Albania costs about three hundred dollars a person on average, so for the three of us that's nearly a thousand, and once we landed, we spent zero. "
       "A few days before, I messaged every car rental company and hotel I could find on Google Maps and offered them a video. "
       "One rental company wrote back, so I told them my fee was four hundred euros, and they said okay to that too. "
       "So then I landed in Albania at night. "
       "And then he pulled up in a Porsche, and it was ours for three days. "
       "The hotels were the same deal, a night each, food and drinks included, plus a hundred euros. "
       "And then one owner handed me a hundred and fifty and said keep the change. "
       "People always ask how that works. "
       "Then it goes on their website. "
       "Okay, the flight in was eighteen dollars. That one I paid. "
       "Then we drove up to the Blue Eye and jumped in, and it was freezing. "
       "Three best friends, three days, and the only thing we paid for was the flight."),
 look="B",
 voice_settings=dict(stability=0.3, similarity_boost=0.8, style=0.45, use_speaker_boost=True, speed=1.05),
 gap_max=0.28, gap_in=0.15, split_vid=999, split_over=999, cap_y=1344, cap_size=54, cap_stroke=4, breaths={}, pop_y=330,
 pops=[dict(at="three hundred dollars", text="$300", color="yellow", dur=1.0),
       dict(at="four hundred euros", text="400 EUROS", color="yellow", dur=1.0),
       dict(at="eighteen dollars", text="$18", color="yellow", dur=1.0),
       dict(at="Blue Eye and", text="BLUE EYE", color="yellow", dur=1.0)],
 sfx=[dict(at="three hundred dollars", file="A:/CLAUDE WORK/reels/shorts/sfx/ding.mp3", off=0.0),
      dict(at="four hundred euros", file="A:/CLAUDE WORK/reels/shorts/sfx/ding.mp3", off=0.0)],
 inserts=[
  dict(open=True, clip=c("0926002245_0109"), **{"in": 0.0}, dur=5.95, post=0.15,
       why="hook, his face in the car: 'I'm in a Porsche that I just got by creating content for this guy' (Groq 0.00-5.94)",
       caps=[dict(t0=0.0, t1=1.75, text="Yo guys, check this out"), dict(t0=1.75, t1=2.98, text="I'm in a Porsche"),
             dict(t0=2.98, t1=4.4, text="that I just got"), dict(t0=4.4, t1=5.95, text="by creating content for this guy")]),
  dict(after="landed in Albania at night", clip=c("0925234641_0105"), **{"in": 2.40}, dur=4.42,
       why="the problem: outside the airport waiting for a stranger, 'I have no idea who this guy is' (Groq 2.46-6.80)",
       caps=[dict(t0=0.06, t1=1.1, text="He just told me"), dict(t0=1.1, t1=2.1, text="to wait outside the airport"),
             dict(t0=2.1, t1=3.0, text="and he'll come pick me up"), dict(t0=3.1, t1=4.42, text="I have no idea who this guy is")]),
  dict(after="plus a hundred euros", clip=c("0926020246_0118"), **{"in": 0.0}, dur=5.66,
       why="the feeling, face anchor ~55%: 'I'm literally about to cry. Look at where I'm staying right now just by creating content' (Groq 0.04-5.70)",
       caps=[dict(t0=0.04, t1=0.94, text="Guys,"), dict(t0=0.94, t1=2.3, text="I'm literally about to cry"),
             dict(t0=2.3, t1=3.86, text="Look at where I'm staying"), dict(t0=3.86, t1=5.66, text="just by creating content")]),
  dict(after="always ask how that works", clip=c("0926153915_0132"), **{"in": 11.05}, dur=4.3,
       why="the method in his own words (Rule 0): 'I have like pre-made templates. I can literally film and edit within ten, twenty minutes' (Groq 11.12-15.32)",
       caps=[dict(t0=0.07, t1=1.75, text="I have like pre-made templates"), dict(t0=1.75, t1=2.85, text="I can literally film and edit"),
             dict(t0=2.85, t1=4.3, text="within ten, twenty minutes")]),
 ],
 shots=[
  {"insert": 0, "clip": c("0926002245_0109"), "in": 0.0},
  {"at": "Three days in Albania", "clip": c("0927155701_0180"), "in": 3.0, "why": "Tal hiking under Albanian mountains: the trip the average is about"},
  {"at": "so for the three of us", "clip": c("0927142558_0176"), "in": 1.0, "why": "Tal and a friend in the car: the three of us"},
  {"at": "and once we landed", "clip": c("0925210822_0100"), "in": 7.0, "why": "Tal on travel day"},
  {"at": "A few days before", "clip": c("0925152333_0081"), "in": 1.0, "why": "proof: his laptop with the WhatsApp messages to every company"},
  {"at": "and hotel I could find", "clip": c("0925152316_0080"), "in": 2.0, "why": "Tal explaining the offer to camera"},
  {"at": "One rental company wrote", "clip": c("0925152333_0081"), "in": 9.0, "why": "back on the laptop: the reply"},
  {"at": "so I told them my", "clip": c("0925152356_0082"), "in": 1.0, "why": "Tal to camera on the deal (he says 400 euros in this clip)"},
  {"at": "and they said okay", "clip": c("0925152419_0083"), "in": 20.0, "why": "Tal to camera, daylight, deal done (v5 render: the night shot 0108@1 fell under luma 40 and was dropped)"},
  {"at": "So then I landed", "clip": c("0925234641_0105"), "in": 0.31, "why": "arrivals hall at night, plays straight into the sync (same take, contiguous)"},
  {"insert": 1, "clip": c("0925234641_0105"), "in": 2.40},
  {"at": "And then he pulled up", "clip": c("0926161857_0133"), "in": 2.0, "why": "Tal and a friend in the Porsche, day one (v5 render: the night Porsche 0108@10.5 was dropped as dark)"},
  {"at": "The hotels were the same", "clip": c("0926192631_0140"), "in": 2.0, "why": "pulling up to the next hotel"},
  {"at": "food and drinks included", "clip": c("0926212041_0153"), "in": 4.0, "why": "the free food on the table"},
  {"insert": 2, "clip": c("0926020246_0118"), "in": 0.0},
  {"at": "And then one owner", "clip": c("0926162124_0135"), "in": 3.0, "why": "Tal in the car the next day, getting paid (v5 render: the night cash shot 0109@8.3 was dropped as dark)"},
  {"at": "People always ask how", "clip": c("0926153915_0132"), "in": 9.1, "why": "Tal in the villa, plays straight into his own sync (same take, contiguous)"},
  {"insert": 3, "clip": c("0926153915_0132"), "in": 11.05},
  {"at": "Then it goes on", "clip": c("0926153915_0132"), "in": 15.64, "why": "same take, contiguous after the sync"},
  {"at": "Okay, the flight in", "clip": c("0925210822_0100"), "in": 1.0, "why": "the 18 dollar flight day"},
  {"at": "Then we drove up", "clip": c("0927155701_0180"), "in": 12.0, "why": "the hike up to the Blue Eye"},
  {"at": "and jumped in", "clip": c("0927170406_0186"), "in": 3.0, "why": "at the Blue Eye, friends behind"},
  {"at": "Three best friends", "clip": c("0926062717_0126"), "in": 3.0, "why": "Tal with Johnny, the boys together"},
  {"at": "and the only thing", "clip": c("0927170406_0186"), "in": 7.0, "why": "close on Tal's face at the Blue Eye: the last line to camera"},
 ],
)
json.dump(S, open(os.path.join(P, "edit.json"), "w", encoding="utf8"), indent=1, ensure_ascii=False)
print("wrote", len(S["text"].split()), "VO words")
