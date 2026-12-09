import json
P="A:/COPY 12/PHILLIPINES/"
R="A:/CLAUDE WORK/reels/shorts/work/insv/"
V153=R+"VID_20240223_121832_00_153/VID_20240223_121832_00_153.mp4"
V154=R+"VID_20240223_122010_00_154/VID_20240223_122010_00_154.mp4"
text=("So right before this, I showed up at a zip line park in the Philippines with no money, so I called the owner, "
"and he said yes, no problem. So then I clipped in, and stepped off over the jungle, but when I got halfway across, I just stopped. "
"So then one of the workers came out to get me, "
"So I got the zip line for free, and the rescue was free too.")
S=dict(name="vo-philippines-zipline-stuck", text=text, look="B-green",
 voice_settings=dict(stability=0.22, similarity_boost=0.8, style=0.6, use_speaker_boost=True, speed=1.12),
 gap_max=9.0, gap_in=9.0, split_vid=999, split_over=999, cap_y=1344, cap_size=54, cap_stroke=4, breaths={},
 pop_y=330,
 pops=[dict(at="in the Philippines", text="PHILIPPINES", color="yellow", dur=1.0),
       dict(at="for free, and", text="FREE", color="yellow", dur=0.9)],
 sfx=[],
 inserts=[
  dict(open=True, clip=V153, **{"in":2.16}, dur=3.35, post=0.1,
       why="hook: the peak first, his face going backwards on the cable",
       caps=[dict(t0=0.2,t1=1.55,text="I'm going backwards right now"),dict(t0=1.55,t1=2.95,text="What is happening?"),dict(t0=2.95,t1=3.35,text="Oh my God")]),
  dict(after="called the owner", clip=P+"phone clips/IMG_0447.MP4", **{"in":1.80}, dur=7.2,
       why="the deal on tape in his own words: zip line for a video",
       caps=[dict(t0=0.08,t1=1.44,text="So what I will do is"),dict(t0=1.44,t1=3.14,text="you will provide me with"),dict(t0=3.14,t1=3.62,text="the zip lining for free,"),dict(t0=3.62,t1=4.72,text="and I will make you the video"),dict(t0=4.72,t1=5.92,text="and send you the video"),dict(t0=5.92,t1=7.2,text="via email or WhatsApp")]),
  dict(after="I just stopped", clip=V153, **{"in":40.35}, dur=3.3,
       why="the problem, live, on his face: stuck mid-cable",
       caps=[dict(t0=0.15,t1=1.8,text="I'm literally stuck in the middle"),dict(t0=1.8,t1=2.5,text="right now"),dict(t0=2.5,t1=3.3,text="This is a joke")]),
  dict(after="came out to get me", clip=V154, **{"in":0.0}, dur=8.95,
       why="the rescue in both voices: the rope",
       caps=[dict(t0=0.05,t1=2.56,text="I get stuck in the middle, bro"),dict(t0=2.56,t1=3.18,text="Yeah"),dict(t0=3.18,t1=5.0,text="Give me the rope, I hold it"),dict(t0=5.42,t1=6.1,text="I think I can"),dict(t0=6.5,t1=7.2,text="Okay"),dict(t0=7.22,t1=8.95,text="Thank you, bro")]),
 ],
 shots=[
  dict(insert=0, clip=V153, **{"in":2.16}),
  dict(clip=P+"phone clips/IMG_0444.MP4", **{"in":0.0}, at="So right before this", why="the zip line park"),
  dict(clip=P+"phone clips/IMG_0446.MP4", **{"in":0.0}, at="so I called the owner", why="him on the phone to the owner"),
  dict(insert=1, clip=P+"phone clips/IMG_0447.MP4", **{"in":1.80}),
  dict(clip=P+"phone clips/IMG_0447.MP4", **{"in":9.05}, at="and he said yes", why="the same call, continuous, while the owner says okay"),
  dict(clip=P+"good videos/temp_video_1708671331570.mp4", **{"in":0.5}, at="So then I clipped in", why="the POV over the jungle"),
  dict(clip=V153, **{"in":37.7}, at="but when I got halfway", why="him on the cable, runs straight into the live 'stuck' line"),
  dict(insert=2, clip=V153, **{"in":40.35}),
  dict(clip=V153, **{"in":43.75}, at="So then one of the workers", why="still stuck, continuous from the sync, while help comes"),
  dict(insert=3, clip=V154, **{"in":0.0}),
  dict(clip=P+"phone clips/IMG_0451.MP4", **{"in":0.0}, at="So I got the zip line", why="his grin on the platform"),
  dict(clip=V154, **{"in":10.6}, at="and the rescue was free", why="close on his face on the cable after the rescue"),
 ])
json.dump(S, open(__file__.replace('mk.py','edit.json'),'w',encoding='utf8'), indent=1, ensure_ascii=False)
print('ok')
