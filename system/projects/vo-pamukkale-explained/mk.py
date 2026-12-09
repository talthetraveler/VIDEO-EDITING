import json, os
HERE = os.path.dirname(os.path.abspath(__file__)).replace('\\', '/')
T = "A:/COPY 12/Turkey/iphone clips/"
D = "A:/COPY 12/Turkey/drone clipas/"
G = "A:/CLAUDE WORK/reels/shorts/work/V4gfx/out/pam_"
text = ("This is Pamukkale, in Turkey, and no, that's not snow. "
        "The name means cotton castle, and it's made by hot springs full of calcium. "
        "As the water runs down the hill, it leaves the calcium behind, layer after layer, "
        "and that builds these white terraces, called travertines. "
        "And the rule here is, you walk it barefoot, so your shoes come off, and you walk up through the water. "
        "Then at the top, there's a whole ancient city called Hierapolis, with a huge theater built into the hill. "
        "And right next to it is the antique pool, where you swim over pieces of ancient columns lying in the water. "
        "So if you go, go early in the morning or at sunset, because the middle of the day gets really crowded. "
        "And honestly, it really does feel like walking on clouds.")
S = dict(name="vo-pamukkale-explained", text=text, look="B",
 voice_settings=dict(stability=0.22, similarity_boost=0.8, style=0.6, use_speaker_boost=True, speed=1.12),
 gap_max=9.0, gap_in=9.0, split_vid=999, split_over=999, cap_y=1344, cap_size=54, cap_stroke=4, breaths={},
 hook="This isn't snow", hook_key="SNOW", hook_color="red", hook_y=330,
 pop_y=330,
 pops=[dict(at="cotton castle", text="COTTON CASTLE", color="yellow", dur=1.1),
       dict(at="barefoot", text="BAREFOOT", color="yellow", dur=1.0),
       dict(at="called Hierapolis", text="HIERAPOLIS", color="yellow", dur=1.0),
       dict(at="early in the morning", text="SUNRISE OR SUNSET", color="yellow", dur=1.3)],
 sfx=[dict(at="these white terraces", kind="whoosh", off=-0.05), dict(at="a huge theater", kind="whoosh", off=-0.05),
      dict(at="ancient columns", kind="whoosh", off=-0.05)],
 inserts=[],
 shots=[
  dict(clip=G + "open.mp4", **{"in": 0.0}, why="hook: Tal on camera on the white terraces, title on top"),
  dict(clip=D + "DJI_0983.MP4", **{"in": 1.0}, at="The name means", why="the whole white hill: the cotton castle"),
  dict(clip=D + "DJI_0978.MP4", **{"in": 1.0}, at="As the water runs", why="water pooling and running down the terraces from above"),
  dict(clip=G + "terraces.mp4", **{"in": 0.0}, at="and that builds these", why="red arrow on one terrace pool: the travertines"),
  dict(clip=G + "shoes.mp4", **{"in": 0.0}, at="And the rule here", why="Tal barefoot on the white, shoes in his hand"),
  dict(clip=D + "DJI_0981.MP4", **{"in": 2.0}, at="so your shoes come off", why="people walking up the water channel"),
  dict(clip="A:/COPY 12/Turkey/iphone clips/IMG_6914.MP4", **{"in": 0.3}, at="Then at the top", why="the ancient city on top"),
  dict(clip=G + "theater.mp4", **{"in": 0.0}, at="with a huge theater", why="red arrow on the theater"),
  dict(clip=G + "antique.mp4", **{"in": 0.0}, at="And right next to it", why="Tal at the antique pool, thumbs up: the face anchor"),
  dict(clip=G + "columns.mp4", **{"in": 0.0}, at="where you swim", why="red arrow on the stones in the pool"),
  dict(clip=G + "sun.mp4", **{"in": 0.0}, at="So if you go", why="Tal on the terraces with the low sun"),
  dict(clip=G + "crowd.mp4", **{"in": 0.0}, at="because the middle", why="the crowd walking the white"),
  dict(clip=G + "close.mp4", **{"in": 0.0}, at="And honestly", why="close: Tal with his arms up on the white"),
 ])
json.dump(S, open(HERE + '/edit.json', 'w', encoding='utf8'), indent=1, ensure_ascii=False)
ARROWS = json.load(open(HERE + '/arrows.json', encoding='utf8')) if os.path.exists(HERE + '/arrows.json') else {}
def A(k):
    return ARROWS.get(k)
gfx = [
 dict(kind="kb", src=T + "IMG_6953.JPEG", out=G + "open.mp4", dur=5.0, z0=1.0, z1=1.07),
 dict(kind="arrow", src=D + "DJI_0973.MP4", ss=1.0, dur=5.0, out=G + "terraces.mp4", arrow=A('terraces')),
 dict(kind="kb", src=T + "IMG_6929.JPEG", out=G + "shoes.mp4", dur=4.0, z0=1.0, z1=1.06),
 dict(kind="arrow", src=T + "IMG_6919.MP4", ss=0.3, dur=4.5, out=G + "theater.mp4", arrow=A('theater')),
 dict(kind="kb", src=T + "IMG_6903.JPEG", out=G + "antique.mp4", dur=4.0, z0=1.0, z1=1.06),
 dict(kind="arrow", src=T + "IMG_6902.MP4", ss=0.0, dur=2.95, out=G + "columns.mp4", arrow=A('columns')),
 dict(kind="kb", src=T + "IMG_6925.JPEG", out=G + "sun.mp4", dur=4.0, z0=1.0, z1=1.06),
 dict(kind="kb", src=T + "IMG_6933.JPEG", out=G + "crowd.mp4", dur=4.0, z0=1.0, z1=1.06),
 dict(kind="kb", src=T + "IMG_6946.JPEG", out=G + "close.mp4", dur=4.5, z0=1.0, z1=1.07),
]
json.dump(gfx, open(HERE + '/gfx.json', 'w', encoding='utf8'), indent=1)
print('ok')
