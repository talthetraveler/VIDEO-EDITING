"""make_spec.py: writes edit.json (vo_build4 spec) and gfx_plan.json (gfx_build.py plan) for vo-skate-across-the-world.
Every in-point below is either measured here (cold open: Groq large-v3 word timings + speech-band envelope, then the cut segment
re-transcribed to prove no word is clipped) or taken from an approved/built spec (named in 'why')."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__)).replace('\\', '/')
C12 = 'A:/COPY 12/'
AF = 'A:/COPY 12/Africa Tour - Ethiopia, tanz, vic falls/iCloud Photos/'
MAU = 'A:/COPY 12/a. Mauritania/sahara. mauritnia. vids 1/M4ROOT/CLIP/'
JOR = 'A:/CLAUDE WORK/frameio-only-dl/Jordan q/iCloud missing originals (Tab, Oct 23 2026)/'
VN = 'A:/CLAUDE WORK/insv-models/x3_vn954/VID_20240203_132053_00_954_9x16_960.mp4'

text = ("Hi, my name's Tal, and I'm skateboarding across the world with no money, no plan, using my camera. "
        "I left Miami at seventeen with a backpack, a skateboard and a camera, and nearly fifty countries later, I almost never pay for a bed, a meal or a ride. "
        "Because every hotel and restaurant out there needs videos, and I make videos. "
        "In China, one video got me two nights in a hostel, and another got me two burgers. "
        "To get around, I hold onto the back of whatever's moving, or I stick my thumb out. "
        "In Pakistan, a guy I'd met twenty minutes before took me home, three of us on one motorbike. "
        "In Mongolia, I asked every car company for a Porsche, and one said yes. "
        "In the Amazon, a family took me in, and an elder handed me his blowgun. "
        "And at Victoria Falls, I ended up sitting right on the edge. "
        "None of it was luck. I just asked, and I had something to give. "
        "And I'm not done skating yet, so follow along.")


def I(clip, i, dur, **k):
    d = dict(clip=clip, dur=dur, **k)
    d['in'] = i
    return d


ins = [
    I(C12 + 'a pakistan/gopro 1 vlog/DJI_20250802191346_0076_D.MP4', 0.00, 2.30, open=True, post=0.03,  # post > 0 so the first VO word sits past the next chain's t0 and gets shifted (vo_build4 uses a strict >)
     
      caps=[dict(t0=0.10, t1=0.72, text="I'm right now"), dict(t0=0.72, t1=2.28, text="skateboarding through Pakistan")]),
    I(C12 + 'taiwan/iphone clips/IMG_9484.MP4', 1.06, 1.90, chain=True, post=0.0,
      caps=[dict(t0=0.0, t1=0.80, text="skateboarding through"), dict(t0=0.80, t1=1.88, text="the highway of Taiwan")]),
    I(C12 + 'china/gopro vlog/DJI_20250729085600_0127_D.MP4', 2.96, 1.44, chain=True, post=0.0,
      caps=[dict(t0=0.0, t1=1.42, text="skateboarding throughout China")]),
    I(C12 + 'oman/gopro vlog/DJI_20250815195010_0432_D.MP4', 1.36, 1.38, chain=True, post=0.0,
      caps=[dict(t0=0.0, t1=1.36, text="skateboarding through Oman")]),
    I(JOR + 'IMG_9926.MOV', 1.62, 2.58, chain=True, post=0.0,
      caps=[dict(t0=0.0, t1=1.10, text="skating throughout Jordan"), dict(t0=1.10, t1=2.56, text="with no plan.")]),
    I(JOR + '311E0152-4C8E-4A6F-B9A1-69D5F7651055.mov', 5.72, 1.66, chain=True, post=0.42,
      caps=[dict(t0=0.05, t1=0.72, text="So wait,"), dict(t0=0.74, t1=1.64, text="let me explain.")]),
    I(C12 + 'Ecuador/sony videos/00099 (1).MTS', 57.5, 3.75, after='handed me his blowgun',
      caps=[dict(t0=0.0, t1=2.05, text='I hit it on my first try.'), dict(t0=2.05, t1=3.7, text='No way! Oh my god!')]),
]


def sh(at, clip, i, why, **k):
    d = dict(clip=clip, why=why, **k)
    d['in'] = i
    if at:
        d['at'] = at
    return d


def ish(k, why, **kw):
    d = dict(insert=k, clip=ins[k]['clip'], why=why, **kw)
    d['in'] = ins[k]['in']
    return d


shots = [
    ish(0, "cold open 1: his own words on his face while he skates in Skardu; sets the line"),
    ish(1, "cold open 2: same line, new country (Taiwan highway), face to lens"),
    ish(2, "cold open 3: China mountain road selfie; GoPro held sideways, rotated upright", rot='transpose=1'),
    ish(3, "cold open 4: Oman selfie skating; sideways, rotated upright", rot='transpose=1'),
    ish(4, "cold open 5: Jordan flag in hand; the button 'with no plan'"),
    dict(insert=5, clip=HERE + '/gfx/freeze_jordan.png', zoom=1.06, **{'in': 0},
         why="freeze on his Jordan grin while his REAL voice says 'So wait, let me explain' (his own reel 311E0152, clean VO, no music)"),
    sh("Hi, my name's Tal", MAU + 'C0406 clips and after/C2772.MP4', 4.4, "his face turning to the lens (vo-this-is-tal row 1); title TAL lands here", nosplit=True),
    sh("skateboarding across the world", C12 + 'Vietnam/iphone clips/IMG_7373.MP4', 3.0, "literally skateboarding, Vietnam mountain road (seen @3.0)"),
    sh("with no money", C12 + 'oman/gopro vlog/DJI_20250816132557_0497_D.MP4', 13.5, "alone with his thumb out on an empty road (vo-this-is-tal row 8); NO MONEY and NO PLAN cards land on it (a separate no-plan shot would be under 0.6 s)"),
    sh("using my camera", AF + 'IMG_5857.MP4', 4.4, "camera in hand (approved #4 row 11); ONE CAMERA card", nosplit=True),
    sh("I left Miami", C12 + 'miami/all content/DJI_0192.MP4', 0.5, "Miami from the air, named as it's said; map pin MIAMI + AGE 17"),
    sh("with a backpack", C12 + 'EUROPE TRIP GRADUATION/paris.. south of france/sony videos/MAH00125.MP4', 0.0, "feet on the board (seen @0.5); the clip is 1.5 s, so nosplit", nosplit=True),
    sh("and a camera", C12 + 'china/gopro vlog/DJI_20250728132121_0083_D.MP4', 1.0, "him on camera making his pitch (approved #4 row 10)"),
    sh("and nearly fifty countries", C12 + 'a. Mauritania/Iron train GoPro/DJI_20250316072831_0509_D.mp4', 2.0, "world burst under the route map (EP01 burst)"),
    sh("countries later", C12 + 'indonesia/drone/DJI_0366.MP4', 4.0, "second burst shot under the map (EP01 burst)"),
    sh("I almost never", C12 + 'japan/iphone clips/IMG_3492.MOV', 0.5, "the glass-dome bed with Fuji (vo-japan-mom); runs through 'a meal' too, since a meal shot alone measured 0.43 s on the real take"),
    sh("a ride", C12 + 'a pakistan/gopro 1 vlog/DJI_20250802192807_0082_D.MP4', 0.5, "car full of smiling locals who picked him up (vo-pakistan-hospitality)"),
    sh("Because every hotel", C12 + 'albania/gopro vlog/DJI_20250925152419_0083_D.MP4', 1.0, "pitching a hotel (approved #4 row 4)"),
    sh("and I make videos", C12 + 'china/gopro vlog/DJI_20250727172518_0034_D.MP4', 0.5, "him talking through the edit (vo-china 'the edit takes me'; seen @1.0)"),
    sh("In China, one video", C12 + 'china/iphone clips/IMG_3704.MP4', 0.5, "walks into the hostel and asks (vo-china)"),
    sh("two nights", C12 + 'china/iphone clips/IMG_3712.MP4', 0.5, "the yes, two nights free (vo-china)"),
    sh("and another got me", C12 + 'china/iphone clips/IMG_3684.MP4', 0.5, "two burgers for one video (vo-china)"),
    sh("To get around", VN, 8.8, "Ha Giang skate just before he grabs the motorbike (reframed 360, 540 px source; seen @8.2)"),
    sh("I hold onto the back", C12 + 'Ecuador/iphone clips/IMG_5934.MP4', 0.5, "the skate tow on the way to the Amazon (approved #12)"),
    sh("or I stick my thumb out", C12 + 'Egypt/sony vidoes vlog/C0145.MP4', 8.0, "thumb out on the road (seen @8.0)"),
    sh("In Pakistan, a guy", C12 + 'a pakistan/gopro 1 vlog/DJI_20250804204926_0298_D.MP4', 0.5, "the stranger with his arm round him, mountains behind (seen @0.5)"),
    sh("three of us on one motorbike", C12 + 'a pakistan/gopro 1 vlog/DJI_20250804204926_0298_D.MP4', 6.5, "three on one motorbike (seen @6.5)"),
    sh("In Mongolia", C12 + 'a mongolia/sony clips/C0064.MP4', 7.0, "him on the airport bench (EP36; seen @8.0)"),
    sh("and one said yes", C12 + 'a mongolia/drone/DJI_20240403232021_0087_D.MP4', 7.0, "the white car alone on the plain (seen @8.0)"),
    sh("In the Amazon", C12 + 'Ecuador/sony videos/00034 (1).MTS', 30.0, "the family on arrival (approved vo-ecuador-tribe build; kids wide only, CHECK)",
       alt=[{'clip': C12 + 'Ecuador/sony videos/00034 (1).MTS', 'in': 5.0}, {'clip': C12 + 'Ecuador/iphone clips/IMG_5934.MP4', 'in': 8.0}]),
    sh("and an elder handed me", C12 + 'Ecuador/sony videos/00090 (1).MTS', 10.0, "the elder with the blowgun (approved build framing)", zoom=1.5, x=0.6, y=0.05),
    ish(6, "his real reaction on his first blowgun shot: the live payoff", zoom=1.5, x=0.5, y=0.1),
    sh("And at Victoria Falls", AF + 'IMG_5856-1.MP4', 10.5, "Victoria Falls, the edge (approved #5)"),
    sh("sitting right on the edge", AF + 'IMG_5856-1.MP4', 14.0, "sitting on the edge, the visual peak (approved #5)"),
    sh("None of it was luck", C12 + 'china/gopro vlog/DJI_20250728132121_0083_D.MP4', 6.0, "him asking, face to face (approved #4 row 10)"),
    sh("and I had something to give", C12 + 'japan/iphone clips/IMG_3637.MP4', 0.5, "shows the owner his phone (vo-japan-mom)"),
    sh("And I'm not done skating", VN, 3.0, "still skating, Ha Giang; the skateboard icon rolls across under it"),
    sh("so follow along", AF + 'IMG_5857.MP4', 8.6, "grin straight into the lens at the falls (seen on a sheet by vo-this-is-tal); end on his face", nosplit=True),
]
spec = dict(name='vo-skate-across-the-world', text=text, inserts=ins, shots=shots, look='C', target_wps=3.9, gap_cap=0.3, tail=0.6, allow_short=True,
            voice_settings={"stability": 0.4, "similarity_boost": 0.8, "style": 0.2, "use_speaker_boost": True, "speed": 1.05})
json.dump(spec, open(HERE + '/edit.json', 'w', encoding='utf8'), indent=1, ensure_ascii=False)

stops = [("MIAMI", -80.19, 25.76), ("", -82.37, 23.11), ("", -77.3, 18.1), ("", -77.0, -0.5), ("", -15.95, 23.7), ("", -13.05, 20.5),
         ("", 25.86, -17.92), ("", 35.7, -6.2), ("", 38.7, 9.0), ("", 31.24, 30.04), ("", 35.42, 29.58), ("", 32.86, 39.93), ("", 23.73, 37.98),
         ("", 19.82, 41.33), ("", 44.8, 41.7), ("", 58.4, 23.6), ("", 74.6, 36.3), ("", 79.8, 11.9), ("", 80.7, 7.3), ("", 112.9, -7.9),
         ("", 98.9, 8.1), ("", 102.1, 19.9), ("", 104.98, 22.8), ("", 108.0, 34.0), ("", 106.9, 47.9), ("", 121.5, 25.0), ("", 139.7, 35.7)]
pop = lambda text, t, until=None, dur=None, pin=True, style='place', size=None: {k: v for k, v in dict(
    type='pop', slot='pop', text=text, t=t, until=until, dur=dur, pin=pin, style=style, size=size).items() if v is not None}
plan = dict(
    map=dict(lon0=-95, lon1=145, lat0=-28, lat1=58,
             route=[dict(label=a, lon=b, lat=c) for a, b, c in stops],
             note="illustrative sweep through countries he has footage from (folders in A:/COPY 12); NOT his travel order; no pin in Israel or the West Bank"),
    items=[
        pop('PAKISTAN', 'ins0+1.50', until='ins1+0'),
        pop('TAIWAN', 'ins1+1.36', until='ins2+0'),
        pop('CHINA', 'ins2+0.84', until='ins3+0'),
        pop('OMAN', 'ins3+0.78', until='ins4+0'),
        pop('JORDAN', 'ins4+0.70', until='ins5+0'),
        dict(type='flash', t='ins5+0', dur=0.3),
        dict(type='title', t="at:Hi, my name's Tal", until='at:skateboarding across the world'),
        dict(type='cards', t='at:no money', until='end:using my camera+0.1',
             cards=[['NO MONEY', 'at:money'], ['NO PLAN', 'at:plan'], ['ONE CAMERA', 'at:my camera']]),
        dict(type='map_home', t='at:I left Miami', age_t='at:seventeen', until='at:with a backpack'),
        dict(type='map_route', t='at:and nearly fifty', t2='end:countries later', until='at:a bed'),
        pop('CHINA', 'at:In China', dur=1.0),
        pop('2 NIGHTS', 'at:two nights', dur=1.0, pin=False, style='num'),
        pop('2 BURGERS', 'at:two burgers', dur=1.0, pin=False, style='num'),
        pop('PAKISTAN', 'at:In Pakistan', dur=1.1),
        pop('MONGOLIA', 'at:In Mongolia', dur=1.1),
        pop('THE AMAZON', 'at:In the Amazon', dur=1.1),
        pop('VICTORIA FALLS', 'at:Victoria Falls', dur=1.2, size=78),
        dict(type='skate_out', t='at:not done skating', dur=1.6),
    ])
json.dump(plan, open(HERE + '/gfx_plan.json', 'w', encoding='utf8'), indent=1)
print('VO words', len(text.split()), 'shots', len(shots), 'inserts', len(ins), 'gfx items', len(plan['items']))
