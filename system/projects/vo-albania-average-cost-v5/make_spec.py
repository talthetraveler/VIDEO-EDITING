# voiceF (take F, 2026-11-11): stability 0.22, style 0.60, speed 1.12, no gap squeeze.
# v5 spec for vo-albania-average-cost (builder V1, 2026-11-10). Facts: vo-scripts-FINAL #3 + his own syncs.
# Groq words: work/interaction-albania-free-porsche (0105, 0109), work/vo-albania-average-cost-v5 (0118, 0132). Frames looked at.
# 0105 after ~12 s has police in the background: not used. 0100's audio ("snuck it right in") never plays; picture only.
import json, os
P = os.path.dirname(os.path.abspath(__file__))
A = "A:/COPY 12/albania/gopro vlog/DJI_2025"
c = lambda n: A + n + "_D.MP4"
DR = "A:/COPY 12/albania/drone/"
SC = "A:/COPY 12/albania/sony camera/"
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
 voice_settings=dict(stability=0.22, similarity_boost=0.8, style=0.6, use_speaker_boost=True, speed=1.12),
 gap_max=9.0, gap_in=9.0, split_vid=999, split_over=999, cap_y=1344, cap_size=54, cap_stroke=4, breaths={}, pop_y=330,
 pops=[dict(at="three hundred dollars", text="$300", color="yellow", dur=1.0),
       dict(at="four hundred euros", text="400 EUROS", color="yellow", dur=1.0),
       dict(at="eighteen dollars", text="$18", color="yellow", dur=1.0),
       dict(at="Blue Eye and", text="BLUE EYE", color="yellow", dur=1.0)],
 cuts=["Then it goes on their website."],
 sfx=[dict(at="three hundred dollars", file="A:/CLAUDE WORK/reels/shorts/sfx/ding.mp3", off=0.0),
      dict(at="four hundred euros", file="A:/CLAUDE WORK/reels/shorts/sfx/ding.mp3", off=0.0)],
 inserts=[
  dict(open=True, clip=c("0926002245_0109"), **{"in": 0.0}, dur=5.95, post=0.15,
       why="hook, his face in the car: 'I'm in a Porsche that I just got by creating content for this guy' (Groq 0.00-5.94)",
       caps=[dict(t0=0.0, t1=1.75, text="Yo guys, check this out"), dict(t0=1.75, t1=2.98, text="I'm in a Porsche"),
             dict(t0=2.98, t1=4.4, text="that I just got"), dict(t0=4.4, t1=5.95, text="by creating content for this guy")]),
  dict(after="landed in Albania at night", clip=c("0925234641_0105"), **{"in": 0.35}, dur=6.45,
       why="the problem in his words, outside the airport: 'Alright, so right now I'm waiting for him to show up. He just told me to wait outside the airport and he'll come pick me up. I have no idea who this guy is.' (Groq 0.38-6.80)",
       caps=[dict(t0=0.03, t1=1.0, text="Alright, so right now"), dict(t0=1.0, t1=2.55, text="I'm waiting for him to show up"),
             dict(t0=2.55, t1=3.6, text="He just told me"), dict(t0=3.6, t1=4.7, text="to wait outside the airport"),
             dict(t0=4.7, t1=6.45, text="I have no idea who this guy is")]),
  dict(after="plus a hundred euros", clip=c("0926020246_0118"), **{"in": 0.0}, dur=5.66,
       why="the feeling, face anchor ~55%: 'I'm literally about to cry. Look at where I'm staying right now just by creating content' (Groq 0.04-5.70)",
       caps=[dict(t0=0.04, t1=0.94, text="Guys,"), dict(t0=0.94, t1=2.3, text="I'm literally about to cry"),
             dict(t0=2.3, t1=3.86, text="Look at where I'm staying"), dict(t0=3.86, t1=5.66, text="just by creating content")]),
  dict(after="always ask how that works", clip=c("0926153915_0132"), **{"in": 8.10}, dur=7.25,
       why="the method in his own words (Rule 0): 'So I'm going to film it. I'm going to edit it. And I have like pre-made templates. I can literally film and edit within ten, twenty minutes.' (Groq 8.10-15.32)",
       caps=[dict(t0=0.0, t1=1.9, text="So I'm going to film it"), dict(t0=1.9, t1=3.0, text="I'm going to edit it"),
             dict(t0=3.0, t1=4.75, text="I have like pre-made templates"), dict(t0=4.75, t1=5.85, text="I can literally film and edit"),
             dict(t0=5.85, t1=7.25, text="within ten, twenty minutes")]),
 ],
 shots=[
  {"insert": 0, "clip": c("0926002245_0109"), "in": 0.0},
  {"at": "Three days in Albania", "clip": DR+"DJI_0398.MP4", "in": 3.0, "why": "drone: an Albanian lake town, the trip the average is about"},
  {"at": "so for the three of us", "clip": c("0926182004_0137"), "in": 3.0, "why": "the three of them under the Porsche sunroof"},
  {"at": "and once we landed", "clip": DR+"DJI_0404.MP4", "in": 3.0, "why": "drone: Tal wading into a mountain lake"},
  {"at": "A few days before", "clip": c("0925152333_0081"), "in": 1.0, "why": "proof: his laptop with the WhatsApp messages to every company"},
  {"at": "and hotel I could find", "clip": DR+"DJI_0368.MP4", "in": 3.0, "why": "drone: one of the places he messaged, from above"},
  {"at": "One rental company wrote", "clip": c("0925152333_0081"), "in": 9.0, "why": "back on the laptop: the reply"},
  {"at": "so I told them my", "clip": DR+"DJI_0416.MP4", "in": 1.5, "why": "drone: the white Porsche on a mountain road (the deal's payoff)"},
  {"at": "and they said okay", "clip": DR+"DJI_0422.MP4", "in": 1.0, "why": "drone: the white Porsche from straight above"},
  {"at": "So then I landed", "clip": c("0925233550_0103"), "in": 0.5, "why": "Tal on the tarmac in Tirana at night"},
  {"insert": 1, "clip": c("0925234641_0105"), "in": 0.35},
  {"at": "And then he pulled up", "clip": c("0926185937_0139"), "in": 0.5, "why": "the Porsche itself: Tal in the white Cayenne, door open"},
  {"at": "The hotels were the same", "clip": DR+"DJI_0374.MP4", "in": 3.0, "why": "drone: the boutique hotel"},
  {"at": "food and drinks included", "clip": c("0926213424_0156"), "in": 2.0, "why": "the free food on the table"},
  {"insert": 2, "clip": c("0926020246_0118"), "in": 0.0},
  {"at": "And then one owner", "clip": DR+"DJI_0392.MP4", "in": 3.0, "why": "drone: the lit-up stone hotel at night"},
  {"at": "People always ask how", "clip": c("0926213155_0154"), "in": 2.0, "why": "Tal filming with his camera (no talking under the VO)"},
  {"insert": 3, "clip": c("0926153915_0132"), "in": 8.10},
  {"at": "Okay, the flight in", "clip": c("0925211018_0101"), "in": 4.0, "why": "the plane on the tarmac (replaces the nose close-up)"},
  {"at": "Then we drove up", "clip": DR+"DJI_0430.MP4", "in": 3.0, "why": "drone: the white car on the mountain road"},
  {"at": "and jumped in", "clip": SC+"C0283.MP4", "in": 2.0, "why": "Sony: swimming under the waterfall, the freezing water"},
  {"at": "Three best friends", "clip": SC+"C0277.MP4", "in": 2.0, "why": "Sony: the friends walking the valley"},
  {"at": "and the only thing", "clip": c("0927170650_0191"), "in": 3.0, "why": "close on Tal and his friend at the Blue Eye: the last line"},
 ],
)
json.dump(S, open(os.path.join(P, "edit.json"), "w", encoding="utf8"), indent=1, ensure_ascii=False)
print("wrote", len(S["text"].split()), "VO words")
