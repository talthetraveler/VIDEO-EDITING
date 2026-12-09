import json
A="A:/COPY 12/a. Mauritania/"
M=A+"sahara. mauritnia. vids 1/M4ROOT/CLIP/"
text=("So the day before, I flew into Dakhla, in the Sahara, and I didn't know a single person there. "
"But when I was walking down the street, I met this man, Mohammed, and he invited me to break the fast with his whole family. "
"So then the next day, I was sitting at my hotel, "
"So he drove me all the way to the port with his friends, and I was the only tourist there. "
"Then a fishing crew let me onto their boat, and they took me all the way down, to the engine. "
"And all of this happened because I said yes to one dinner.")
S=dict(name="vo-dakhla-engine-room", text=text, look="B",
 voice_settings=dict(stability=0.22, similarity_boost=0.8, style=0.6, use_speaker_boost=True, speed=1.12),
 gap_max=9.0, gap_in=9.0, split_vid=999, split_over=999, cap_y=1344, cap_size=54, cap_stroke=4, breaths={},
 pop_y=330,
 pops=[dict(at="into Dakhla", text="DAKHLA", color="yellow", dur=1.0),
       dict(at="the port", text="THE PORT", color="yellow", dur=1.0)],
 sfx=[],
 inserts=[
  dict(open=True, clip=M+"C0231.MP4", **{"in":0.0}, dur=2.56, post=0.1,
       why="hook: Tal's face in the engine room, out on 'engine room' before he names a country",
       caps=[dict(t0=0.05,t1=1.18,text="I'm just right now"),dict(t0=1.18,t1=1.8,text="in the back of"),dict(t0=1.8,t1=2.56,text="an engine room")]),
  dict(after="sitting at my hotel", clip=M+"C0218.MP4", **{"in":5.08}, dur=6.9,
       why="the turn, on his own face: the man from yesterday pulled up outside again",
       caps=[dict(t0=0.12,t1=1.08,text="The guy from yesterday"),dict(t0=1.08,t1=2.52,text="that invited me to dinner"),dict(t0=2.52,t1=3.84,text="just pulled up outside"),dict(t0=3.84,t1=5.14,text="and told me that I should"),dict(t0=5.14,t1=5.82,text="go with him to"),dict(t0=5.82,t1=6.9,text="have another meal")]),
  dict(after="to the engine", clip=M+"C0230.MP4", **{"in":26.98}, dur=4.6,
       why="the payoff of the hook, said where it happened; out after 'port', before the unclear 'vroom vroom'",
       caps=[dict(t0=0.12,t1=1.2,text="I am just in the back"),dict(t0=1.2,t1=2.28,text="of the engine room right now,"),dict(t0=2.28,t1=4.6,text="in the middle of the port")]),
  dict(chain=True, clip=M+"C0231.MP4", **{"in":7.95}, dur=6.7, post=0.2,
       why="the crew's own welcome",
       caps=[dict(t0=0.13,t1=2.35,text="Shukran, very good"),dict(t0=2.35,t1=4.15,text="Welcome, welcome"),dict(t0=4.15,t1=6.7,text="Welcome, welcome")]),
 ],
 shots=[
  dict(insert=0, clip=M+"C0231.MP4", **{"in":0.0}),
  dict(clip=M+"C0026.MP4", **{"in":1.0}, at="So the day before", why="the Dakhla coast"),
  dict(clip=M+"C0092.MP4", **{"in":0.8}, at="But when I was walking", why="him on the street the day he met Mohammed"),
  dict(clip=M+"C0123.MP4", **{"in":1.0}, at="and he invited me", why="the family on the couches at the break-fast"),
  dict(clip=M+"C0099.MP4", **{"in":4.5}, at="So then the next day", why="his hotel room door (C0103 was soft)"),
  dict(insert=1, clip=M+"C0218.MP4", **{"in":5.08}),
  dict(clip=M+"C0221.MP4", **{"in":12.6}, at="So he drove me", why="the port lights"),
  dict(clip=A+"more content/C0222.MP4", **{"in":17.0}, at="and I was the only", why="the port, crates and fishermen"),
  dict(clip=A+"more content/C0222.MP4", **{"in":18.8}, at="Then a fishing crew", why="the boats he stepped onto"),
  dict(clip=M+"C0230.MP4", **{"in":24.8}, at="and they took me", why="climbing down to the engine, runs into the sync"),
  dict(insert=2, clip=M+"C0230.MP4", **{"in":26.98}),
  dict(insert=3, clip=M+"C0231.MP4", **{"in":7.95}),
  dict(clip=M+"C0123.MP4", **{"in":8.0}, at="And all of this", why="the payoff picture: the family dinner he said yes to, Tal among them cheering (IMG_3390 was too soft)"),
 ])
json.dump(S, open(__file__.replace('mk.py','edit.json'),'w',encoding='utf8'), indent=1, ensure_ascii=False)
print('ok')
