import json, os
HERE = os.path.dirname(os.path.abspath(__file__)).replace('\\', '/')
T = "A:/COPY 12/Turkey/iphone clips/"
D = "A:/COPY 12/Turkey/drone clipas/"
G = "A:/CLAUDE WORK/reels/shorts/work/V4gfx/out/cap_"
CAVE = T + "b096630e4ae04e7394b2de381fc55e4c.mov"
text = ("This is me in Cappadocia, at sunrise, surrounded by hot air balloons, and I'm staying in a five-star cave hotel for free. "
        "Wait. Let me explain how I got here. "
        "So when I showed up in Cappadocia, I had nowhere to sleep, so I walked around to every hotel, offering to make them a video in exchange for a room. "
        "And the one that said yes was a five-star hotel carved into the rock, and all it cost me was one thirty-second video. "
        "So the next morning, I got up before sunrise, walked up the hill, and this is what I saw. "
        "So here's what you need to know if you visit Cappadocia. "
        "The balloons go up at sunrise, but only when the weather allows, so give yourself a few mornings. "
        "These rock towers are called fairy chimneys, and you'll find the best ones around Göreme. "
        "A lot of the hotels are carved right into the rock, so you can actually sleep inside a cave. "
        "And the best seasons to go are spring and autumn. "
        "So yeah, that's how I ended up here, for one video.")
S = dict(name="vo-cappadocia-rewind", text=text, look="B",
 voice_settings=dict(stability=0.22, similarity_boost=0.8, style=0.6, use_speaker_boost=True, speed=1.12),
 gap_max=9.0, gap_in=9.0, split_vid=999, split_over=999, cap_y=1344, cap_size=54, cap_stroke=4,
 breaths={"Wait.": 0.35, "Let me explain": 0.3},
 pop_y=330,
 pops=[dict(at="one thirty-second video", text="1 VIDEO = 1 CAVE ROOM", color="yellow", dur=1.4),
       dict(at="at sunrise, but", text="SUNRISE ONLY", color="yellow", dur=1.1),
       dict(at="fairy chimneys", text="FAIRY CHIMNEYS", color="yellow", dur=1.1),
       dict(at="around Göreme", text="GÖREME", color="yellow", dur=1.0),
       dict(at="spring and autumn", text="SPRING + AUTUMN", color="yellow", dur=1.2)],
 sfx=[dict(at="Wait.", file="A:/CLAUDE WORK/reels/shorts/sfx/rewind.mp3", off=-0.05, db=2),
      dict(at="So here's what", kind="whoosh", off=-0.05),
      dict(at="fairy chimneys", kind="whoosh", off=-0.1)],
 inserts=[
  dict(after="in exchange for a room", clip=CAVE, **{"in": 30.55}, dur=4.75,
       why="the turn in his own words, in the cave room: ten said no, the last one said yes",
       caps=[dict(t0=0.09, t1=0.76, text="Honestly,"), dict(t0=0.76, t1=1.43, text="the first 10 said no,"), dict(t0=1.43, t1=4.75, text="but the last one said yes")]),
 ],
 shots=[
  dict(clip=G + "open.mp4", **{"in": 0.0}, why="hook: Tal standing on the hill with the balloons behind him"),
  dict(clip=D + "DJI_0210.MP4", **{"in": 1.0}, at="and I'm staying", why="the balloons over the valley"),
  dict(clip=G + "rewind.mp4", **{"in": 0.0}, at="Wait", why="the rewind: the opening runs backwards, tape rewind SFX"),
  dict(clip=T + "IMG_7647.MP4", **{"in": 0.5}, at="So when I showed up", why="the town in the rocks where every street is a hotel"),
  dict(clip=D + "DJI_0246.MP4", **{"in": 1.0}, at="so I walked around", why="the valley of rock hotels from above"),
  dict(insert=0, clip=CAVE, **{"in": 30.55}),
  dict(clip=D + "DJI_0234.MP4", **{"in": 5.0}, at="And the one that said yes", why="the cave hotel courtyard from the drone (the name sign is off this stretch: CHECK on the render)"),
  dict(clip=T + "IMG_7616.MP4", **{"in": 8.5}, at="and all it cost me", why="the cave room and its bed: the payoff picture"),
  dict(clip=D + "DJI_0200.MP4", **{"in": 1.0}, at="So the next morning", why="people on the hill at dawn, balloons rising"),
  dict(clip=G + "tips.mp4", **{"in": 0.0}, at="So here's what", why="Tal with the balloons: the face anchor into the tips"),
  dict(clip=D + "DJI_0199.MP4", **{"in": 2.0}, at="The balloons go up", why="balloons lifting at first light"),
  dict(clip=G + "chimneys.mp4", **{"in": 0.0}, at="These rock towers", why="red arrow on a fairy chimney"),
  dict(clip=CAVE, **{"in": 7.0}, at="A lot of the hotels", why="the cave room wide, camera turned away from him: sleep inside a cave"),
  dict(clip=G + "seasons.mp4", **{"in": 0.0}, at="And the best seasons", why="the valley and balloons in the morning"),
  dict(clip=T + "IMG_7577.MP4", **{"in": 0.0}, at="So yeah, that's how", why="close on Tal smiling, balloons behind"),
 ])
json.dump(S, open(HERE + '/edit.json', 'w', encoding='utf8'), indent=1, ensure_ascii=False)
ARROWS = json.load(open(HERE + '/arrows.json', encoding='utf8')) if os.path.exists(HERE + '/arrows.json') else {}
gfx = [
 dict(kind="kb", src=T + "IMG_7557.JPEG", out=G + "open.mp4", dur=6.0, z0=1.0, z1=1.08),
 dict(kind="rewind", out=G + "rewind.mp4", speed=3.0,
      segs=[dict(src=D + "DJI_0210.MP4", ss=1.0, dur=4.5), dict(src=G + "open.mp4", ss=0.0, dur=3.0), dict(src=D + "DJI_0199.MP4", ss=2.0, dur=3.0)]),
 dict(kind="kb", src=T + "IMG_7563.JPEG", out=G + "tips.mp4", dur=4.0, z0=1.0, z1=1.06),
 dict(kind="arrow", src=D + "DJI_0246.MP4", ss=3.0, dur=5.0, out=G + "chimneys.mp4", arrow=ARROWS.get('chimneys')),
 dict(kind="kb", src=T + "IMG_7575.JPEG", out=G + "seasons.mp4", dur=4.0, z0=1.0, z1=1.06),
]
json.dump(gfx, open(HERE + '/gfx.json', 'w', encoding='utf8'), indent=1)
print('ok')
