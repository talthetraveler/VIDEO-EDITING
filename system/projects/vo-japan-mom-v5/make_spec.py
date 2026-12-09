# voiceF (take F, 2026-11-11): stability 0.22, style 0.60, speed 1.12, no gap squeeze.
# v5 spec for vo-japan-mom (builder V1, 2026-11-10). Facts: vo-scripts-FINAL #11, past-tense story telling.
# Syncs: IMG_5895 (verified v4 in/out, stops before "after 10 months"), IMG_5901 hold, IMG_3538 + IMG_3637 (Groq in work/vo-japan-mom-v5).
# The hitchhike has no footage: v4's paper-cut graphics (vo-japan-mom/gfx, read only) carry it, as the FINAL asks.
# IMG_5893 audio says "seven months" and is never heard; Linda's shop (IMG_3582) never heard or named.
import json, os
P = os.path.dirname(os.path.abspath(__file__))
J = "A:/COPY 12/japan/iphone clips/"
JS = "A:/COPY 12/japan/sony videos/"
JP = "A:/COPY 12/japan/sony pixs/"
G = "C:/Users/taldo/Downloads/videos to edit/system/projects/vo-japan-mom/gfx/"
S = dict(
 name="vo-japan-mom-v5",
 text=("I'd been on the road for ten months, so I told my mom to come meet me in Japan, and she flew twenty hours to get there. "
       "She'd booked a five-star hotel, "
       "asking him for the room for free, and they very politely said no. So then we did it my way. "
       "On the train I messaged every hotel near Fuji, and one wrote back, a glass dome with Fuji in the window. "
       "But then the bus wasn't going to make the last train, so I asked my mom if she wanted to hitchhike. "
       "Then she stood by the road with her suitcase, and a young couple took us all the way to Mishima. My mom has hitchhiked. "
       "In Kyoto, a chicken shop paid me fifty dollars for a video, which is how I paid for trains. "
       "And in Osaka, a hotel owner's son was eating lunch next door, so I showed him my phone. "
       "Then she flew home. "
       "And I thought I was the one showing my mom how this works, but she's the one who walked up to a hotel owner on day one, and she's the one who stood on that road. "
       "I know where I got it."),
 look="B",
 voice_settings=dict(stability=0.22, similarity_boost=0.8, style=0.6, use_speaker_boost=True, speed=1.12),
 gap_max=9.0, gap_in=9.0, split_vid=999, split_over=999, cap_y=1344, cap_size=54, cap_stroke=4, breaths={}, cuts=["My mom has hitchhiked."], pop_y=330,
 pops=[dict(at="twenty hours", text="20 HOURS", color="yellow", dur=1.0),
       dict(at="fifty dollars", text="$50", color="yellow", dur=1.0)],
 sfx=[dict(at="fifty dollars", file="A:/CLAUDE WORK/reels/shorts/sfx/ding.mp3", off=0.0)],
 inserts=[
  dict(open=True, clip=J+"IMG_5895.MP4", **{"in": 13.28}, dur=5.82, post=0.15,
       why="hook, his face on the night street: 'I'm about to go surprise her right now in the hotel. Wow, I can't believe I'm about to see my mom' (stops before 'after 10 months', FINAL)",
       caps=[dict(t0=0.16, t1=1.0, text="I'm about to go"), dict(t0=1.0, t1=1.86, text="surprise her right now"), dict(t0=1.86, t1=3.2, text="in the hotel"),
             dict(t0=3.2, t1=4.2, text="Wow, I can't believe"), dict(t0=4.2, t1=5.82, text="I'm about to see my mom")]),
  dict(after="twenty hours to get there", clip=J+"IMG_5901.MOV", **{"in": 14.2}, dur=6.2, post=0.15,
       why="the reunion held on its own sound, no VO: the hug, from its sharpest stretch (14.2-20.4; 12.3 and 13.7 are motion-blurred; 8-10.7 shows the hotel's name)", caps=[]),
  dict(after="booked a five-star hotel", clip=J+"IMG_3538.MP4", **{"in": 9.95}, dur=2.58,
       why="his own words, cut before 'telling him like, look' (acted dialogue, LESSONS 192): 'And then I go downstairs and she's just speaking to the owner' (Groq 9.98-12.48)",
       caps=[dict(t0=0.05, t1=1.1, text="And then I go downstairs"), dict(t0=1.1, t1=2.58, text="and she's just speaking to the owner")]),
  dict(after="so I showed him my phone", clip=J+"IMG_3637.MP4", **{"in": 0.3}, dur=1.9, post=0.15,
       why="proof, his own words: 'I just checked in right now to the suite' (Groq 0.34-2.12)",
       caps=[dict(t0=0.04, t1=1.0, text="I just checked in right now"), dict(t0=1.0, t1=1.9, text="to the suite")]),
 ],
 shots=[
  {"insert": 0, "clip": J+"IMG_5895.MP4", "in": 13.28},
  {"at": "I'd been on the", "clip": J+"IMG_5893.MP4", "in": 9.0, "why": "Tal walking a Japan street at night with his backpack (audio never heard)"},
  {"at": "so I told my mom", "clip": J+"IMG_3465.MOV", "in": 0.3, "why": "Tokyo towers: Japan"},
  {"at": "and she flew twenty", "clip": J+"IMG_3464.MP4", "in": 0.5, "why": "the Shibuya crossing: Tokyo, where she landed"},
  {"insert": 1, "clip": J+"IMG_5901.MOV", "in": 14.2},
  {"at": "She'd booked a five-star", "clip": J+"IMG_5896.MP4", "in": 0.3, "why": "the five-star hotel he's walking into"},
  {"insert": 2, "clip": J+"IMG_3538.MP4", "in": 9.95},
  {"at": "asking him for the", "clip": J+"IMG_3538.MP4", "in": 12.6, "why": "same take, contiguous after the sync: Tal in the lobby"},
  {"at": "So then we did", "clip": J+"IMG_3489.MP4", "in": 1.0, "why": "the glass-dome cabin they got doing it his way"},
  {"at": "On the train I", "clip": J+"IMG_3515.JPEG", "in": 0, "why": "proof: his phone, the message to a hotel"},
  {"at": "and one wrote back", "clip": J+"IMG_3492.MOV", "in": 0.5, "why": "the glass dome with Fuji in the window"},
  {"at": "But then the bus", "clip": J+"IMG_3484.MP4", "in": 0.5, "why": "the mountain road near Fuji, cloud coming down"},
  {"at": "so I asked my mom", "clip": J+"IMG_3537.MP4", "in": 2.0, "why": "Tal to camera, the ask (audio never heard)"},
  {"at": "Then she stood by", "clip": J+"IMG_3483.MP4", "in": 1.0, "why": "the roadside below the mountains"},
  {"at": "and a young couple", "clip": J+"IMG_3512.JPEG", "in": 0, "why": "proof: the ticket out of MISHIMA, where the ride dropped them"},
  {"at": "In Kyoto, a chicken", "clip": J+"IMG_3540.MP4", "in": 2.0, "why": "Tal after closing the restaurant deal (muted)"},
  {"at": "which is how I", "clip": J+"IMG_3510.MP4", "in": 1.0, "why": "the shinkansen ticket machine: trains"},
  {"at": "And in Osaka, a", "clip": G+"osaka.png", "in": 0, "why": "Osaka map card (the one card kept)"},
  {"at": "so I showed him", "clip": JS+"MAH05202.MP4", "in": 0.0, "rot": "transpose=2", "why": "the Osaka sign next door (clip is 1.5 s)"},
  {"insert": 3, "clip": J+"IMG_3637.MP4", "in": 0.3},
  {"at": "Then she flew home", "clip": J+"IMG_4217.JPEG", "in": 0, "why": "Tokyo towers, the last day"},
  {"at": "And I thought I", "clip": J+"IMG_5895.MP4", "in": 4.5, "why": "Tal on the Tokyo street the night she landed"},
  {"at": "but she's the one", "clip": J+"IMG_5896.MP4", "in": 2.1, "why": "back at the five-star hotel where she asked"},
  {"at": "and she's the one who stood", "clip": J+"IMG_3484.MP4", "in": 3.0, "why": "callback: that road"},
  {"at": "I know where I", "clip": J+"IMG_5901.MOV", "in": 21.0, "why": "close on the hug, the sharp end of the take"},
 ],
)
json.dump(S, open(os.path.join(P, "edit.json"), "w", encoding="utf8"), indent=1, ensure_ascii=False)
print("wrote", len(S["text"].split()), "VO words")
