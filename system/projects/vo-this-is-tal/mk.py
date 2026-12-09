import json
C="A:/COPY 12/"
MAU=C+"a. Mauritania/sahara. mauritnia. vids 1/M4ROOT/CLIP/"
AF1=C+"Africa Tour - Ethiopia, tanz, vic falls/sd card 1/SD CARD 1/CLIP/Mp4 vids/"
AF2=C+"Africa Tour - Ethiopia, tanz, vic falls/sd card 2/PRIVATE/M4ROOT/CLIP/"
AFi=C+"Africa Tour - Ethiopia, tanz, vic falls/iCloud Photos/"
EC=C+"Ecuador/sony videos/"
BLACK="C:/Users/taldo/Downloads/videos to edit/system/projects/vo-this-is-tal/black.png"
text=("This is Tal. He left Miami at seventeen with a backpack, a skateboard and a camera, "
"and he's crossed nearly fifty countries, almost never paying for food, a bed or a ride. "
"Wait. How does that work? "
"So he asks. A hotel gets a video, and he gets a bed. "
"And his thumb does the rest. Strangers feed him, drive him, and wave him into their homes. "
"In Albania, he messaged a car rental company about making content, "
"In Ecuador, he skated toward the Amazon, holding onto the back of whatever was moving, and a family deep in the jungle took him in, "
"and an elder handed him a blowgun. "
"He messaged a hundred and seventy-six tour agencies, and that's how his eighty-two-year-old grandpa ended up in Africa, with a cheetah jumping on their car. "
"At Victoria Falls, he called tour companies, offering videos, "
"and he ended up sitting on the edge of the waterfall. "
"None of it was luck. He just asked, and he had something to give. "
"Oh, and yeah... that's me.")
S=dict(name="vo-this-is-tal", text=text, look="B",
 voice_settings=dict(stability=0.22, similarity_boost=0.8, style=0.6, use_speaker_boost=True, speed=1.12),
 gap_max=9.0, gap_in=9.0, split_vid=999, split_over=999, cap_y=1344, cap_size=54, cap_stroke=4,
 breaths={"Oh, and yeah": 0.6},
 pop_y=330,
 pops=[dict(at="seventeen", text="17", color="yellow", dur=0.9),
       dict(at="In Albania", text="ALBANIA", color="yellow", dur=1.0),
       dict(at="In Ecuador", text="ECUADOR", color="yellow", dur=1.0),
       dict(at="eighty-two-year-old", text="82", color="yellow", dur=1.0),
       dict(at="At Victoria Falls", text="VICTORIA FALLS", color="yellow", dur=1.0)],
 sfx=[dict(at="He messaged a hundred", file="A:/CLAUDE WORK/reels/shorts/gfx-kit/phone-scroll-list/out/v4-tal176.sfx.wav", off=-0.06, db=0, len=4.4)],
 inserts=[
  dict(after="into their homes", clip=C+"Egypt/sony vidoes vlog/C0811.MP4", **{"in":2.76}, dur=3.81,
       why="a stranger says his own line (Rule 0): the host and his dinner for guests",
       caps=[dict(t0=1.3,t1=2.8,text="dinner for us"),dict(t0=2.8,t1=3.81,text="This is for guests")]),
  dict(after="about making content", clip=C+"albania/gopro vlog/DJI_20250925152356_0082_D.MP4", **{"in":0.0}, dur=5.05,
       why="the result in his own words, daylight, sharp (the night Porsche clips read near-black); out before the money line",
       caps=[dict(t0=0.05,t1=1.4,text="So that's how I got"),dict(t0=1.4,t1=2.76,text="a free Porsche"),dict(t0=2.76,t1=4.16,text="for the next three days"),dict(t0=4.16,t1=5.05,text="with my best friends")]),
  dict(after="him a blowgun", clip=EC+"00099 (1).MTS", **{"in":57.36}, dur=3.6,
       why="his real voice at the peak, the first plant for the reveal; the face anchor near the middle",
       caps=[dict(t0=0.12,t1=1.6,text="I hit it on my first try"),dict(t0=1.6,t1=2.4,text="No way!"),dict(t0=2.4,t1=3.6,text="Oh my God!")]),
  dict(after="offering videos", clip=AF1+"C0896.MP4", **{"in":172.72}, dur=5.77,
       why="his real voice at 2 am: the yes after a night of calls, the second plant",
       caps=[dict(t0=0.12,t1=1.42,text="It's 2 in the morning"),dict(t0=1.42,t1=2.94,text="I've been calling places"),dict(t0=2.94,t1=3.44,text="all night"),dict(t0=3.44,t1=5.0,text="Finally, just got a place"),dict(t0=5.0,t1=5.77,text="to say yes")]),
 ],
 shots=[
  dict(clip=MAU+"C0406 clips and after/C2772.MP4", **{"in":4.4}, why="hook: his face turning to the lens in the desert"),
  dict(clip=C+"miami/all content/DJI_0192.MP4", **{"in":0.0}, at="He left Miami", why="Miami from the air, named as it's said"),
  dict(clip=C+"EUROPE TRIP GRADUATION/paris.. south of france/sony videos/MAH00125.MP4", **{"in":0.5}, at="with a backpack", why="feet on the board, the start"),
  dict(clip=C+"a. Mauritania/Iron train GoPro/DJI_20250316072831_0509_D.mp4", **{"in":0.5}, at="and he's crossed", why="the iron ore train, the scale of the trip"),
  dict(clip=MAU+"C0087.MP4", **{"in":9.3}, at="almost never paying", why="a tajine lands on the table: food"),
  dict(clip=C+"oman/gopro vlog/DJI_20250816132557_0497_D.MP4", **{"in":13.5}, at="a bed or a ride", why="thumb out on an empty road: a ride"),
  dict(clip=MAU+"C0406 clips and after/C2788.MP4", **{"in":6.0}, at="Wait", why="Tal walking the empty desert road, arm out: the question on a real shot"),
  dict(clip=C+"china/gopro vlog/DJI_20250728132121_0083_D.MP4", **{"in":6.0}, at="So he asks", why="Tal with his phone out, making the ask (sharp; the iPhone hostel clips were soft)"),
  dict(clip=C+"japan/iphone clips/IMG_3492.MOV", **{"in":0.5}, at="and he gets a bed", why="the payoff bed: the glass dome he got by messaging hotels"),
  dict(clip=C+"Egypt/sony vidoes vlog/C0145.MP4", **{"in":7.5}, at="And his thumb", why="thumb out"),
  dict(clip=C+"a pakistan/gopro 1 vlog/DJI_20250802192807_0082_D.MP4", **{"in":0.0}, at="Strangers feed him", why="a car full of smiling locals"),
  dict(clip=AF1+"C0052.MP4", **{"in":0.0}, at="and wave him into", why="the Ethiopian family waving him in"),
  dict(insert=0, clip=C+"Egypt/sony vidoes vlog/C0811.MP4", **{"in":2.76}),
  dict(clip=C+"albania/gopro vlog/DJI_20250925152333_0081_D.MP4", **{"in":1.0}, at="In Albania", why="the payoff of 'messaged': his laptop chat with the company"),
  dict(insert=1, clip=C+"albania/gopro vlog/DJI_20250925152356_0082_D.MP4", **{"in":0.0}),
  dict(clip=C+"Ecuador/iphone clips/IMG_5934.MP4", **{"in":0.0}, at="In Ecuador", why="the skate tow"),
  dict(clip=EC+"00090 (1).MTS", **{"in":9.5}, at="and a family deep", why="Tal with the Waorani elder, both grinning, daylight (the night hut shots read near-black)"),
  dict(clip=EC+"00097 (1).MTS", **{"in":1.2}, at="and an elder handed", why="the elder and the blowgun"),
  dict(insert=2, clip=EC+"00099 (1).MTS", **{"in":57.36}),
  dict(clip="A:/CLAUDE WORK/reels/shorts/gfx-kit/phone-scroll-list/out/v4-tal176.mp4", **{"in":0.0}, gfx=True, nocaps=True, nosplit=True, at="He messaged a hundred", why="gfx-kit phone scroll: 176 tour agencies messaged (his own number, Tanzania)"),
  dict(clip="A:/CLAUDE WORK/reels/shorts/work/V4gfx/out/tal_grandpa.mp4", **{"in":0.0}, at="and that's how his", why="the payoff: his grandpa in an Addis Ababa street (his own photo DSC00363, slow push; C0056 was soft and dark)"),
  dict(clip=AFi+"IMG_6667.MP4", **{"in":7.6}, at="with a cheetah", why="the cheetah on the roof"),
  dict(clip=AFi+"IMG_5856-1.MP4", **{"in":2.6}, at="At Victoria Falls", why="the falls"),
  dict(insert=3, clip=AF1+"C0896.MP4", **{"in":172.72}),
  dict(clip=AFi+"IMG_5856-1.MP4", **{"in":12.0}, at="and he ended up", why="him on the edge of the falls, the visual peak"),
  dict(clip=C+"albania/gopro vlog/DJI_20250925152419_0083_D.MP4", **{"in":0.0}, at="None of it was luck", why="him pitching a hotel: the method"),
  dict(clip=AFi+"IMG_5857.MP4", **{"in":8.4}, at="Oh, and yeah", why="the reveal: his grin into the lens on the lip of the falls"),
 ])
json.dump(S, open(__file__.replace('mk.py','edit.json'),'w',encoding='utf8'), indent=1, ensure_ascii=False)
gfx=[dict(kind="kb", src=AF1.replace("CLIP/Mp4 vids/","100MSDCF/")+"DSC00363.JPG", out="A:/CLAUDE WORK/reels/shorts/work/V4gfx/out/tal_grandpa.mp4", dur=4.0, z0=1.0, z1=1.07)]
json.dump(gfx, open(__file__.replace('mk.py','gfx.json'),'w',encoding='utf8'), indent=1)
print('ok')
