import json
M="A:/COPY 12/a. Mauritania/sahara. mauritnia. vids 1/M4ROOT/CLIP/"
I="A:/COPY 12/indonesia/"
O="A:/COPY 12/oman/gopro vlog/DJI_20250817231318_0643_D.MP4"
R230="A:/CLAUDE WORK/reels/shorts/work/insv1080/VID_20250312_125100_00_230/VID_20250312_125100_00_230.mp4"
text=("I'm Jewish, and my favorite time to travel is Ramadan. "
"I was hitchhiking around the world with no money, and during Ramadan, strangers kept taking me in. "
"So on my first day in Bali, I skated past this gate, and there were men sitting on the floor, sharing food, and they handed me a plate, to break the fast. "
"So then in the Sahara, a restaurant wouldn't let me pay. "
"Then in Mauritania, a truck driver shared his tajine with me at sunset, but when I tried to pay him, "
"And on Eid, the day Ramadan ends, a family in Java waved me into their home. "
"I was scared to tell them, because of the hate we see online. "
"But when you put religion and politics aside and share a meal, you realize we're all the same humans. "
"We're just taught to hate, online.")
S=dict(name="vo-ramadan-as-a-jew", text=text, look="B",
 voice_settings=dict(stability=0.22, similarity_boost=0.8, style=0.6, use_speaker_boost=True, speed=1.12),
 gap_max=9.0, gap_in=9.0, split_vid=999, split_over=999, cap_y=1344, cap_size=54, cap_stroke=4, breaths={},
 pop_y=330,
 pops=[dict(at="is Ramadan", text="RAMADAN", color="yellow", dur=1.0),
       dict(at="in Bali", text="BALI", color="yellow", dur=1.0),
       dict(at="in the Sahara", text="THE SAHARA", color="yellow", dur=1.0),
       dict(at="in Mauritania", text="MAURITANIA", color="yellow", dur=1.0),
       dict(at="in Java", text="JAVA", color="yellow", dur=1.0)],
 sfx=[],
 inserts=[
  dict(after="wouldn't let me pay", clip=M+"C0406 clips and after/C2840.MP4", **{"in":4.55}, dur=5.5,
       why="his own words on his face: the restaurant said it's free for everyone because it's Ramadan",
       caps=[dict(t0=0.1,t1=2.0,text="Free for all people,"),dict(t0=2.0,t1=2.67,text="doesn't matter where"),dict(t0=2.67,t1=3.6,text="you come from or not,"),dict(t0=3.6,t1=5.5,text="because it's Ramadan")]),
  dict(after="tried to pay him", clip=M+"C0513.MP4", **{"in":0.88}, dur=4.4,
       why="the refusal in the driver's own voice, the turn of the Mauritania beat",
       caps=[dict(t0=0.13,t1=1.92,text="No, I give you money"),dict(t0=1.92,t1=4.4,text="No, I give you Ramadan")]),
  dict(after="into their home", clip=I+"phone clips/IMG_5434.MP4", **{"in":1.38}, dur=4.85,
       why="the Eid family laughing as he walks in: the welcome, live",
       caps=[dict(t0=0.12,t1=1.0,text="Hello!"),dict(t0=2.12,t1=3.26,text="Your family..."),dict(t0=3.26,t1=4.6,text="Oh! Hello bro!")]),
  dict(chain=True, clip=O, **{"in":1.76}, dur=6.98, post=0.2,
       why="his own admission to camera, the face anchor at the emotional beat; out before 'but that's fine'",
       caps=[dict(t0=0.12,t1=1.34,text="It's actually crazy."),dict(t0=1.34,t1=2.48,text="Every country that I visit"),dict(t0=2.48,t1=3.78,text="that's Muslim,"),dict(t0=3.78,t1=4.52,text="people just host me"),dict(t0=4.52,t1=5.3,text="in their homes."),dict(t0=5.3,t1=6.2,text="I mean, little do they know"),dict(t0=6.2,t1=6.98,text="that I'm Jewish")]),
 ],
 shots=[
  dict(clip=R230, **{"in":0.5}, why="hook: Tal standing on the desert road on frame 1 (sharp, not talking)"),
  dict(clip="A:/COPY 12/oman/gopro vlog/DJI_20250816132557_0497_D.MP4", **{"in":13.5}, at="I was hitchhiking", why="Tal alone on an empty road, thumb out"),
  dict(clip=M+"C0052.MP4", **{"in":10.5}, at="and during Ramadan", why="a stranger at his door, waving him in during Ramadan"),
  dict(clip=I+"phone clips/IMG_2558.MP4", **{"in":0.0}, at="So on my first day", why="the Bali street on the board"),
  dict(clip=I+"phone clips/IMG_2572.JPEG", **{"in":0}, at="and there were men", why="the men on the floor sharing food"),
  dict(clip=I+"phone clips/IMG_2573.JPEG", **{"in":0}, at="and they handed me", why="the plate, the meal to break the fast"),
  dict(clip=M+"C0406 clips and after/C2838.MP4", **{"in":7.5}, at="So then in the Sahara", why="the restaurant staff telling him it's free"),
  dict(insert=0, clip=M+"C0406 clips and after/C2840.MP4", **{"in":4.55}),
  dict(clip=M+"C0505.MP4", **{"in":18.0}, at="Then in Mauritania", why="the driver cooking the tajine at his truck (one continuous shot; the dusk road take was soft)"),
  dict(insert=1, clip=M+"C0513.MP4", **{"in":0.88}),
  dict(clip=I+"drone/DJI_0727.MP4", **{"in":0.8}, at="And on Eid", why="Java, the place"),
  dict(clip=I+"phone clips/IMG_5434.MP4", **{"in":0.0}, at="waved me into", why="the family inside, runs straight into the live hello"),
  dict(insert=2, clip=I+"phone clips/IMG_5434.MP4", **{"in":1.38}),
  dict(insert=3, clip=O, **{"in":1.76}),
  dict(clip=R230, **{"in":5.0}, at="I was scared", why="him alone, the fear line"),
  dict(clip=I+"sony clips/C1630.MP4", **{"in":1.0}, at="But when you put", why="the Eid host on the rug with the food (C1713 was soft)"),
  dict(clip=I+"phone clips/IMG_5438.MP4", **{"in":0.5}, at="and share a meal", why="the shared meal on the zebra rug"),
  dict(clip=I+"sony clips/C1682.MP4", **{"in":1.0}, at="you realize", why="the old man's smile: same humans"),
  dict(clip=I+"sony clips/C1633.MP4", **{"in":1.0}, at="We're just taught", why="close on Tal waving to camera in the Eid home, the third face anchor"),
 ])
json.dump(S, open(__file__.replace('mk.py','edit.json'),'w',encoding='utf8'), indent=1, ensure_ascii=False)
print('ok')
