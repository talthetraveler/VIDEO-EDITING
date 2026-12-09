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
       "She'd booked a five-star hotel. "
       "They very politely said no. So then we did it my way. "
       "On the train I messaged every hotel near Fuji, and one wrote back, a glass dome with Fuji in the window. "
       "But then the bus wasn't going to make the last train, so I asked my mom if she wanted to hitchhike. "
       "She gave me the look. "
       "Then she stood by the road with her suitcase, and a young couple in a little silver car took us to Mishima. "
       "My mom has hitchhiked. "
       "In Kyoto, a chicken shop paid me fifty dollars for a video, which is how I paid for trains. "
       "And in Osaka, a hotel owner's son was eating lunch next door, so I showed him my phone. "
       "Then she flew home. "
       "And I thought I was the one showing my mom how this works, but she's the one who walked up to a hotel owner on day one, and she's the one who stood on that road. "
       "I know where I got it."),
 look="B",
 voice_settings=dict(stability=0.3, similarity_boost=0.8, style=0.45, use_speaker_boost=True, speed=1.05),
 gap_max=0.28, gap_in=0.15, split_vid=999, split_over=999, cap_y=1344, cap_size=54, cap_stroke=4, breaths={}, pop_y=330,
 pops=[dict(at="twenty hours", text="20 HOURS", color="yellow", dur=1.0),
       dict(at="fifty dollars", text="$50", color="yellow", dur=1.0)],
 sfx=[dict(at="fifty dollars", file="A:/CLAUDE WORK/reels/shorts/sfx/ding.mp3", off=0.0)],
 inserts=[
  dict(open=True, clip=J+"IMG_5895.MP4", **{"in": 13.28}, dur=5.82, post=0.15,
       why="hook, his face on the night street: 'I'm about to go surprise her right now in the hotel. Wow, I can't believe I'm about to see my mom' (stops before 'after 10 months', FINAL)",
       caps=[dict(t0=0.16, t1=1.0, text="I'm about to go"), dict(t0=1.0, t1=1.86, text="surprise her right now"), dict(t0=1.86, t1=3.2, text="in the hotel"),
             dict(t0=3.2, t1=4.2, text="Wow, I can't believe"), dict(t0=4.2, t1=5.82, text="I'm about to see my mom")]),
  dict(after="twenty hours to get there", clip=J+"IMG_5901.MOV", **{"in": 10.7}, dur=7.0, post=0.15,
       why="the reunion held on its own sound, no VO: she walks in, the hug (face anchor at the emotional beat)", caps=[]),
  dict(after="booked a five-star hotel", clip=J+"IMG_3538.MP4", **{"in": 9.95}, dur=5.65,
       why="the setup in his words: mum asking the owner for the room for free (Groq 9.98-15.56; the garbled middle is left uncaptioned)",
       caps=[dict(t0=0.05, t1=1.1, text="And then I go downstairs"), dict(t0=1.1, t1=2.55, text="and she's just speaking to the owner"),
             dict(t0=2.55, t1=3.5, text="and telling him like, look,"), dict(t0=4.4, t1=5.65, text="give me the room for free")]),
  dict(after="so I showed him my phone", clip=J+"IMG_3637.MP4", **{"in": 0.3}, dur=1.9, post=0.15,
       why="proof, his own words: 'I just checked in right now to the suite' (Groq 0.34-2.12)",
       caps=[dict(t0=0.04, t1=1.0, text="I just checked in right now"), dict(t0=1.0, t1=1.9, text="to the suite")]),
 ],
 shots=[
  {"insert": 0, "clip": J+"IMG_5895.MP4", "in": 13.28},
  {"at": "I'd been on the", "clip": J+"IMG_5893.MP4", "in": 9.0, "why": "Tal walking a Japan street at night with his backpack (audio never heard)"},
  {"at": "so I told my mom", "clip": G+"meet.png", "in": 0, "why": "paper phone: COME MEET ME IN JAPAN"},
  {"at": "and she flew twenty", "clip": G+"route20.png", "in": 0, "why": "the 20 hour line to Tokyo"},
  {"insert": 1, "clip": J+"IMG_5901.MOV", "in": 10.7},
  {"at": "She'd booked a five-star", "clip": J+"IMG_5896.MP4", "in": 0.3, "why": "the five-star hotel he's walking into"},
  {"insert": 2, "clip": J+"IMG_3538.MP4", "in": 9.95},
  {"at": "They very politely said", "clip": J+"IMG_3538.MP4", "in": 15.75, "why": "same take, contiguous after the sync: the lobby"},
  {"at": "So then we did", "clip": JS+"MAH04633.MP4", "in": 3.0, "rot": "transpose=2", "why": "the go-kart: my way"},
  {"at": "On the train I", "clip": G+"fuji.png", "in": 0, "why": "map pin FUJI"},
  {"at": "and one wrote back", "clip": J+"IMG_3492.MOV", "in": 0.5, "why": "the glass dome with Fuji in the window"},
  {"at": "But then the bus", "clip": J+"IMG_3467.JPEG", "in": 0, "why": "the bus stop photo"},
  {"at": "so I asked my mom", "clip": G+"roadmishima.png", "in": 0, "why": "paper-cut road to Mishima (no footage of the hitchhike exists)"},
  {"at": "She gave me the", "clip": G+"look.png", "in": 0, "why": "paper-cut raised eyebrow"},
  {"at": "Then she stood by", "clip": G+"road.png", "in": 0, "why": "paper-cut road and suitcase"},
  {"at": "and a young couple", "clip": G+"silvercar.png", "in": 0, "why": "paper-cut silver car to Mishima"},
  {"at": "My mom has hitchhiked", "clip": G+"hitched.png", "in": 0, "why": "the punchline card"},
  {"at": "In Kyoto, a chicken", "clip": J+"IMG_3540.MP4", "in": 2.0, "why": "Tal after closing the restaurant deal (muted)"},
  {"at": "which is how I", "clip": G+"trains.png", "in": 0, "why": "tally TRAINS +$50"},
  {"at": "And in Osaka, a", "clip": G+"osaka.png", "in": 0, "why": "Osaka card"},
  {"at": "so I showed him", "clip": JS+"MAH05202.MP4", "in": 0.0, "rot": "transpose=2", "why": "the Osaka sign next door (transpose=2: transpose=1 came out upside down on the sheet; clip is 1.5 s)"},
  {"insert": 3, "clip": J+"IMG_3637.MP4", "in": 0.3},
  {"at": "Then she flew home", "clip": J+"IMG_4217.JPEG", "in": 0, "why": "the last photo of the trip"},
  {"at": "And I thought I", "clip": J+"IMG_5895.MP4", "in": 4.5, "why": "Tal on the Tokyo street the night she landed"},
  {"at": "but she's the one", "clip": J+"IMG_3538.MP4", "in": 20.0, "why": "back to the five-star lobby where she asked"},
  {"at": "and she's the one who stood", "clip": G+"road.png", "in": 0, "why": "callback: the paper-cut road"},
  {"at": "I know where I", "clip": J+"IMG_5901.MOV", "in": 18.3, "why": "close on the reunion hug: the two of them (3500/3503 show a young woman, not his mum: dropped)"},
 ],
)
json.dump(S, open(os.path.join(P, "edit.json"), "w", encoding="utf8"), indent=1, ensure_ascii=False)
print("wrote", len(S["text"].split()), "VO words")
