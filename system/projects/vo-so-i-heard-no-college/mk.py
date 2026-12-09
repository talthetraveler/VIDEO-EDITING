import json, os
HERE = os.path.dirname(os.path.abspath(__file__)).replace('\\', '/')
PK = "A:/COPY 12/a pakistan/gopro 1 vlog/"
def pk(i):
    import glob
    return glob.glob(PK + f"DJI_20250804*_{i}_D.MP4")[0].replace(chr(92), '/')
GFX = "A:/CLAUDE WORK/reels/shorts/work/V4gfx/out/"
KIT = "A:/CLAUDE WORK/reels/shorts/gfx-kit/"
MAP = KIT + "map-route/out/v4-nocollege-map.mp4"
text = ("So I heard that apparently, if you decide not to go to college out of high school, and you travel the world with no money instead, "
        "you'll end up skating through cities with everything you own on your back, sleeping wherever someone says yes, "
        "and you might end up meeting a family in Pakistan who adopts you for the day. "
        "So they took us down into the city with them, "
        "Then they drove us up to their favorite viewpoint, and fed us lunch, "
        "and when we said goodbye at their house, "
        "So yeah, that's what can happen if you don't go to college out of high school, ")
S = dict(name="vo-so-i-heard-no-college", text=text, look="B",
 voice_settings=dict(stability=0.22, similarity_boost=0.8, style=0.6, use_speaker_boost=True, speed=1.12),
 gap_max=9.0, gap_in=9.0, split_vid=999, split_over=999, cap_y=1344, cap_size=54, cap_stroke=4,
 breaths={"you'll end up skating": 0.45}, tail=4.4,
 pop_y=330,
 pops=[dict(at="in Pakistan", text="PAKISTAN", color="yellow", dur=1.0)],
 sfx=[dict(at="if you decide", kind="whoosh", off=-0.05), dict(at="and you travel", file=KIT + "map-route/out/v4-nocollege-map.sfx.wav", off=-0.06, db=0, len=4.8)],
 inserts=[
  dict(after="adopts you for the day", clip=pk("0257"), **{"in": 0.0}, dur=6.85,
       why="the payoff of the hearsay, in his own voice on camera: adopted by a family he met at a hotel",
       caps=[dict(t0=0.05, t1=1.58, text="So today we got adopted"), dict(t0=1.58, t1=2.86, text="by a Pakistani family"), dict(t0=2.86, t1=4.66, text="that we randomly met at a hotel"),
             dict(t0=4.66, t1=6.85, text="where we stayed and made videos")]),
  dict(after="into the city with them", clip=pk("0254"), **{"in": 7.5}, dur=5.4,
       why="no plan for the night, and the kids next to him: 'my two new Pakistani siblings'",
       caps=[dict(t0=0.06, t1=1.6, text="We don't know where"), dict(t0=1.6, t1=2.2, text="we're gonna be sleeping tonight,"), dict(t0=2.2, t1=2.96, text="but we'll figure it out"),
             dict(t0=2.96, t1=5.4, text="These are my two new Pakistani siblings")]),
  dict(after="goodbye at their house", clip=pk("0277"), **{"in": 16.3}, dur=1.5,
       why="the goodbye at the gate, his own words",
       caps=[dict(t0=0.1, t1=1.5, text="My Pakistani mother!")]),
  dict(after="out of high school", clip=pk("0257"), **{"in": 19.6}, dur=4.15, post=0.2,
       why="ends on his own line to camera: the resolution",
       caps=[dict(t0=0.1, t1=0.76, text="This is amazing"), dict(t0=0.76, t1=2.4, text="This is why we travel"), dict(t0=2.4, t1=4.15, text="for moments like this")]),
 ],
 shots=[
  dict(clip=GFX + "nocollege_open.mp4", **{"in": 0.0}, why="hook: Tal standing on camera (still, slow push) as the hearsay starts"),
  dict(clip=GFX + "nocollege_colleges.mp4", **{"in": 0.0}, gfx=True, at="if you decide", why="generic college cards fly away: not going to college (no real names or crests)"),
  dict(clip=MAP, **{"in": 0.0}, gfx=True, nocaps=True, nosplit=True, at="and you travel", why="gfx-kit map-route, skateboard riding the line, ends on Pakistan (illustrative order)"),
  dict(clip="A:/COPY 12/EUROPE TRIP GRADUATION/paris.. south of france/sony videos/MAH00125.MP4", **{"in": 0.5}, at="you'll end up skating", why="his feet on the board in Paris (sharp; the Istanbul skate take was soft)"),
  dict(clip="A:/COPY 12/oman/gopro vlog/DJI_20250817231318_0643_D.MP4", **{"in": 11.2}, at="sleeping wherever", why="the room a stranger gave him in Oman, mattresses on the floor"),
  dict(clip=pk("0254"), **{"in": 13.0}, at="and you might end up", why="the family's kids in the car with him: the family named on the line"),
  dict(insert=0, clip=pk("0257"), **{"in": 0.0}),
  dict(clip=pk("0255"), **{"in": 0.3}, at="So they took us", why="the road down into the city from the car"),
  dict(insert=1, clip=pk("0254"), **{"in": 7.5}),
  dict(clip=pk("0257"), **{"in": 15.6}, at="Then they drove us", why="the viewpoint terrace where they had lunch"),
  dict(clip=pk("0277"), **{"in": 14.2}, at="and when we said goodbye", why="their house gate, continuous into the goodbye"),
  dict(insert=2, clip=pk("0277"), **{"in": 16.3}),
  dict(clip=pk("0258"), **{"in": 13.5}, at="So yeah, that's what", why="the valley view he hitchhiked into next"),
  dict(insert=3, clip=pk("0257"), **{"in": 19.6}),
 ])
json.dump(S, open(HERE + '/edit.json', 'w', encoding='utf8'), indent=1, ensure_ascii=False)
gfx = [
 dict(kind="kb", src="A:/COPY 12/Turkey/iphone clips/IMG_6910.JPEG", out=GFX + "nocollege_open.mp4", dur=4.0, z0=1.0, z1=1.07, x=0.5, y=0.5),
 dict(kind="colleges", out=GFX + "nocollege_colleges.mp4", dur=4.0, fly_at=0.85,
      names=["STATE UNIVERSITY", "CITY COLLEGE", "INSTITUTE OF TECH", "COLLEGE OF ARTS", "SCHOOL OF BUSINESS", "COMMUNITY COLLEGE"]),
]
json.dump(gfx, open(HERE + '/gfx.json', 'w', encoding='utf8'), indent=1)
mapp = {"duration": 4.0, "icon": "skate", "title": "", "pad": 0.55, "curve": 0.22, "seed": 4,
        "points": [{"label": "MIAMI", "lon": -80.19, "lat": 25.76}, {"label": "", "lon": 2.35, "lat": 48.86},
                   {"label": "", "lon": -15.98, "lat": 18.08}, {"label": "", "lon": 31.24, "lat": 30.04},
                   {"label": "", "lon": 36.68, "lat": -3.37}, {"label": "", "lon": 76.27, "lat": 9.93},
                   {"label": "", "lon": 112.6, "lat": -7.9}, {"label": "", "lon": 106.9, "lat": 47.9},
                   {"label": "PAKISTAN", "lon": 74.65, "lat": 36.3}]}
json.dump(mapp, open(HERE + '/map.json', 'w', encoding='utf8'), indent=1)
print('ok')
