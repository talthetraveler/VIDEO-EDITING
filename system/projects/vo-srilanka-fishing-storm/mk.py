import json, glob
def g(i): return glob.glob(f"A:/COPY 12/sri lanka/gopro vlog/DJI_20250827*_{i}_D.MP4")[0].replace(chr(92),'/')
text=("So half an hour earlier, I was standing on a beach in Sri Lanka, and I walked up to some local fishermen and asked if I could come along. "
"They were leaving in twenty minutes, so I helped them push the boat in, and we headed out to sea. But when I looked back, "
"There was nowhere to go, so we all squeezed under this cover on the boat, and the waves just kept coming in. "
"And then, just like that, the storm was gone, so they threw out the nets, "
"And I only got to see all of this, because I walked up to a stranger on a beach and asked.")
S=dict(name="vo-srilanka-fishing-storm", text=text, look="B",
 voice_settings=dict(stability=0.22, similarity_boost=0.8, style=0.6, use_speaker_boost=True, speed=1.12),
 gap_max=9.0, gap_in=9.0, split_vid=999, split_over=999, cap_y=1344, cap_size=54, cap_stroke=4, breaths={},
 pop_y=330,
 pops=[dict(at="in Sri Lanka", text="SRI LANKA", color="yellow", dur=1.0),
       dict(at="twenty minutes", text="20 MINUTES", color="yellow", dur=1.0),
       ],
 sfx=[],
 inserts=[
  dict(open=True, clip=g("0179"), **{"in":0.0}, dur=3.45, post=0.1,
       why="hook: the peak first, his face in the storm",
       caps=[dict(t0=0.04,t1=0.9,text="Alright yo, we're stuck"),dict(t0=0.9,t1=2.52,text="in a storm right now"),dict(t0=2.52,t1=3.45,text="Oh my God")]),
  dict(after="if I could come along", clip=g("0157"), **{"in":4.6}, dur=2.95,
       why="the ask and the yes, in the fisherman's own voice",
       caps=[dict(t0=0.12,t1=1.16,text="I want to go fishing"),dict(t0=1.16,t1=2.3,text="Are you going fishing today?"),dict(t0=2.3,t1=2.95,text="Yeah, yeah")]),
  dict(after="when I looked back", clip=g("0169"), **{"in":9.32}, dur=3.6,
       why="the turn: the storm behind them, in his words, the sky in frame",
       caps=[dict(t0=0.12,t1=2.26,text="There's a storm coming behind us"),dict(t0=2.26,t1=3.6,text="Yeah, there's a huge storm")]),
  dict(after="threw out the nets", clip=g("0191"), **{"in":7.05}, dur=3.85,
       why="the value line about the people, in his own voice, daylight after the storm",
       caps=[dict(t0=0.09,t1=0.77,text="This is how these people"),dict(t0=0.77,t1=2.0,text="make their living"),dict(t0=2.0,t1=2.81,text="This is how they provide"),dict(t0=2.81,t1=3.85,text="for their families")]),
 ],
 shots=[
  dict(insert=0, clip=g("0179"), **{"in":0.0}),
  dict(clip=g("0155"), **{"in":11.0}, at="So half an hour earlier", why="the beach and the boats, before"),
  dict(clip=g("0157"), **{"in":1.2}, at="and I walked up", why="the fisherman he asked, runs into the live ask"),
  dict(insert=1, clip=g("0157"), **{"in":4.6}),
  dict(clip=g("0157"), **{"in":7.6}, at="They were leaving", why="same take, continuous: the fisherman giving the time"),
  dict(clip=g("0161"), **{"in":6.3}, at="so I helped them push", why="pushing the boat in"),
  dict(clip=g("0165"), **{"in":3.8}, at="and we headed out", why="heading out"),
  dict(clip=g("0169"), **{"in":7.9}, at="But when I looked back", why="the sky behind, runs into the storm line"),
  dict(insert=2, clip=g("0169"), **{"in":9.32}),
  dict(clip=g("0183"), **{"in":0.2}, at="There was nowhere to go", why="his face under the cover: the face anchor mid-reel"),
  dict(clip=g("0186"), **{"in":4.6}, at="and the waves just", why="the waves"),
  dict(clip=g("0189"), **{"in":3.5}, at="And then, just like that", why="calm water and the other boats, after the storm (no face, no lip flap)"),
  dict(clip=g("0191"), **{"in":5.4}, at="so they threw out", why="the nets, runs into the live line"),
  dict(insert=3, clip=g("0191"), **{"in":7.05}),
  dict(clip=g("0155"), **{"in":18.3}, at="And I only got to see", why="the payoff picture: the fishermen on the beach, the strangers he walked up to"),
 ])
json.dump(S, open(__file__.replace('mk.py','edit.json'),'w',encoding='utf8'), indent=1, ensure_ascii=False)
print('ok')
