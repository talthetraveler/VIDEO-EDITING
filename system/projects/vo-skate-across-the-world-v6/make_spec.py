"""make_spec.py (v6, gfx-kit builder 2026-11-11): Tal's new opener on top of the v5 skate reel.
  his REAL cold open (5 countries + "So wait, let me explain.", measured by the v1 builder) ->
  "I'm traveling to every country in the world" = gfx-kit countries-pop -> swish -> "with absolutely zero dollars" = zero-dollars-card ->
  "No money for food" (real food) -> "No money for hotels" (real bed) -> "And getting around? I use my skateboard." (real skate) ->
  "You're already wondering how I got here." (cloned: no real clip of it exists) -> the v5 story, past tense, take-A voice,
  with his REAL Tanzania sync (176 agencies) set up by the gfx-kit phone-scroll-list.
Writes edit.json (vo_build4), gfx_plan.json (gfx_build overlay) and gfx/kit/*.json (one gfx-kit params file per graphic shot).
KIT_DUR (kit_dur.json) holds each graphic's length: the shot's length on the real voice take (dry run 2026-11-11, voice_45c7cbc2d876) + 0.10 s;
head_at / hit_at put the slams on the spoken 'country' (1.10 s into the shot) and 'zero' (0.92 s). Re-run the dry run if the text changes."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__)).replace('\\', '/')
C12 = 'A:/COPY 12/'
AF = 'A:/COPY 12/Africa Tour - Ethiopia, tanz, vic falls/iCloud Photos/'
AFSD = 'A:/COPY 12/Africa Tour - Ethiopia, tanz, vic falls/sd card 1/SD CARD 1/CLIP/Mp4 vids/'
MAU = 'A:/COPY 12/a. Mauritania/sahara. mauritnia. vids 1/M4ROOT/CLIP/'
JOR = 'A:/CLAUDE WORK/frameio-only-dl/Jordan q/iCloud missing originals (Tab, Oct 23 2026)/'
VN = 'A:/CLAUDE WORK/insv-models/x3_vn954/VID_20240203_132053_00_954_9x16_960.mp4'
KIT = 'A:/CLAUDE WORK/reels/shorts/gfx-kit'

text = ("I'm traveling to every country in the world with absolutely zero dollars. No money for food. No money for hotels. "
        "And getting around? I use my skateboard. You're already wondering how I got here. "
        "Hi, my name's Tal. I left Miami at seventeen with a backpack, a skateboard and a camera, and nearly fifty countries later, "
        "I still almost never pay for anything, because every hotel and restaurant out there needs videos, and I make videos. "
        "Like when I wanted a safari in Tanzania. "
        "Then in China, one video got me two nights in a hostel, and another got me two burgers. "
        "When skating got too slow, I held onto the back of whatever was moving, or stuck my thumb out. "
        "In Pakistan, a guy I'd met twenty minutes before took me home, three of us on one motorbike. "
        "In Mongolia, I asked every car company for a Porsche, and one said yes. "
        "In the Amazon, a family took me in, and an elder handed me his blowgun. "
        "And at Victoria Falls, I ended up sitting right on the edge. "
        "None of it was luck. I just asked, and I had something to give. "
        "And I'm not done skating yet, so follow along.")

# graphic shots: name -> (kit graphic, params). duration is filled from KIT_DUR (dry run on the real take)
KIT_DUR = json.load(open(HERE + '/kit_dur.json')) if os.path.exists(HERE + '/kit_dur.json') else {}
KITS = {
    'skate-v6-countries': ('countries-pop', dict(headline=["EVERY", "COUNTRY"], swish_out=True, head_at=1.12)),
    'skate-v6-zero': ('zero-dollars-card', dict(kicker="WITH ABSOLUTELY", big="$0", enter="swish", hit_at=0.92)),
    'skate-v6-agencies': ('phone-scroll-list', dict(number=176, label="TOUR AGENCIES", sublabel="MESSAGED IN TANZANIA")),
}
os.makedirs(HERE + '/gfx/kit', exist_ok=True)
for nm, (g, p) in KITS.items():
    p = dict(p, duration=round(KIT_DUR.get(nm, 3.0), 3))
    json.dump(p, open(f'{HERE}/gfx/kit/{nm}.json', 'w', encoding='utf8'), indent=1)
kmp4 = lambda nm: f'{KIT}/{KITS[nm][0]}/out/{nm}.mp4'
kwav = lambda nm: f'{KIT}/{KITS[nm][0]}/out/{nm}.sfx.wav'


def I(clip, i, dur, **k):
    d = dict(clip=clip, dur=dur, **k)
    d['in'] = i
    return d


ins = [
    I(C12 + 'a pakistan/gopro 1 vlog/DJI_20250802191346_0076_D.MP4', 0.00, 2.30, open=True, post=0.03,
      caps=[dict(t0=0.10, t1=0.72, text="I'm right now"), dict(t0=0.72, t1=2.28, text="skateboarding through Pakistan")]),
    I(C12 + 'taiwan/iphone clips/IMG_9484.MP4', 1.06, 1.90, chain=True, post=0.0,
      caps=[dict(t0=0.0, t1=0.80, text="skateboarding through"), dict(t0=0.80, t1=1.88, text="the highway of Taiwan")]),
    I(C12 + 'china/gopro vlog/DJI_20250729085600_0127_D.MP4', 2.96, 1.44, chain=True, post=0.0,
      caps=[dict(t0=0.0, t1=1.42, text="skateboarding throughout China")]),
    I(C12 + 'oman/gopro vlog/DJI_20250815195010_0432_D.MP4', 1.36, 1.38, chain=True, post=0.0,
      caps=[dict(t0=0.0, t1=1.36, text="skateboarding through Oman")]),
    I(JOR + 'IMG_9926.MOV', 1.62, 2.58, chain=True, post=0.0,
      caps=[dict(t0=0.0, t1=1.10, text="skating throughout Jordan"), dict(t0=1.10, t1=2.56, text="with no plan.")]),
    I(JOR + '311E0152-4C8E-4A6F-B9A1-69D5F7651055.mov', 5.72, 1.66, chain=True, post=0.32,
      caps=[dict(t0=0.05, t1=0.72, text="So wait,"), dict(t0=0.74, t1=1.64, text="let me explain.")]),
    # his real Tanzania line (vo-africa-grandpa insert 0, same in/out/caps); the phone graphic before it counts to the 176 he then says
    I(AFSD + 'C0002.MP4', 10.72, 7.76, after='a safari in Tanzania', pre=0.15, post=0.2,
      caps=[dict(t0=0.04, t1=1.2, text="After reaching out"), dict(t0=1.2, t1=2.76, text="to 176 different"), dict(t0=2.76, t1=4.3, text="tour agencies in Tanzania,"),
            dict(t0=4.3, t1=6.2, text="I was able to get a free safari"), dict(t0=6.2, t1=7.76, text="for six days.")]),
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


def gfx(at, nm, why):
    return dict(at=at, clip=kmp4(nm), why=why, gfx=True, nocaps=True, nosplit=True, **{'in': 0.0})


shots = [
    ish(0, "cold open 1: his own words on his face while he skates in Skardu; sets the line"),
    ish(1, "cold open 2: same line, new country (Taiwan highway), face to lens"),
    ish(2, "cold open 3: China mountain road selfie; GoPro held sideways, rotated upright", rot='transpose=1'),
    ish(3, "cold open 4: Oman selfie skating; sideways, rotated upright", rot='transpose=1'),
    ish(4, "cold open 5: Jordan flag in hand; the button 'with no plan'"),
    dict(insert=5, clip=HERE + '/gfx/freeze_jordan.png', zoom=1.06, **{'in': 0},
         why="freeze on his Jordan grin while his REAL voice says 'So wait, let me explain' (his own reel 311E0152, clean VO, no music)"),
    gfx("I'm traveling to every country", 'skate-v6-countries',
        "Tal 2026-11-10: 'travel every country -> pop in a bunch of countries': chips of the countries he has footage from fill the frame, EVERY COUNTRY slams, then the frame swishes out left"),
    gfx("with absolutely zero dollars", 'skate-v6-zero',
        "Tal: '...and then like swish with absolutely $0': the card whips in from the right (continuing the swish), $0 slams on 'zero'"),
    sh("No money for food", MAU + 'C0087.MP4', 8.5, "a dish of his on the table in Mauritania, his hand on the bottle (seen @8.8); food, shown as it's said", x=0.38),
    sh("No money for hotels", C12 + 'japan/iphone clips/IMG_3492.MOV', 0.5, "the glass-dome room in Japan (seen @0.8; vo-japan-mom): a place to sleep he didn't pay for"),
    sh("And getting around", C12 + 'Vietnam/iphone clips/IMG_7373.MP4', 3.0, "him skating a mountain road in Vietnam (seen @3.3): 'I use my skateboard', the list's 0.45 s beat lands before it"),
    sh("You're already wondering", C12 + 'a. Mauritania/Iron train GoPro/DJI_20250316072831_0509_D.mp4', 2.0, "riding the iron-ore train through the Sahara in goggles (seen @2.3): the most 'how did he get here' picture he has"),
    sh("Hi, my name's Tal", MAU + 'C0406 clips and after/C2772.MP4', 4.4, "his face turning to the lens in the desert (seen @4.6; vo-this-is-tal row 1); title TAL lands here", nosplit=True),
    sh("I left Miami", C12 + 'miami/all content/DJI_0192.MP4', 0.5, "Miami from the air, named as it's said; map pin MIAMI + AGE 17"),
    sh("with a backpack", C12 + 'oman/gopro vlog/DJI_20250815172236_0421_D.MP4', 18.5, "Tal with his backpack and skateboard on his back (seen @18.8; vo-17-not-going-to-college)"),
    sh("and nearly fifty countries", C12 + 'indonesia/drone/DJI_0366.MP4', 4.0, "world burst under the route map (EP01 burst)"),
    sh("I still almost never", C12 + 'china/gopro vlog/DJI_20250727152259_0016_D.MP4', 9.0, "his hand filming a restaurant's dishes on his phone: what pays, shown (vo-china-v5)"),
    sh("because every hotel", C12 + 'albania/gopro vlog/DJI_20250925152419_0083_D.MP4', 1.0, "pitching a hotel (approved #4 row 4)"),
    sh("and I make videos", C12 + 'china/gopro vlog/DJI_20250727172518_0034_D.MP4', 0.5, "him talking through the edit (vo-china 'the edit takes me'; seen @1.0)"),
    gfx("Like when I wanted a safari", 'skate-v6-agencies',
        "Tal: 'B-rolls like 176 agencies ... a phone scrolling through a bunch of agencies': the counter lands on 176 just before his own voice says it"),
    ish(6, "SYNC (his real voice, to camera on the plane): 176 agencies, a free safari for six days - the fact in his own words (vo-africa-grandpa)"),
    sh("Then in China, one video", C12 + 'china/iphone clips/IMG_3704.MP4', 0.5, "walks into the hostel and asks (vo-china)"),
    sh("two nights", C12 + 'china/iphone clips/IMG_3712.MP4', 0.5, "the yes, two nights free (vo-china)"),
    sh("and another got me", C12 + 'china/iphone clips/IMG_3684.MP4', 0.5, "two burgers for one video (vo-china)"),
    sh("When skating got too slow", VN, 8.8, "Ha Giang skate just before he grabs the motorbike (reframed 360, 540 px source; seen @8.2 by v1)"),
    sh("I held onto the back", C12 + 'Ecuador/iphone clips/IMG_5934.MP4', 0.5, "the skate tow, holding onto a moving truck (approved #12)"),
    sh("or stuck my thumb out", C12 + 'Egypt/sony vidoes vlog/C0145.MP4', 8.0, "thumb out on the road (seen @8.0 by v1)"),
    sh("In Pakistan, a guy", C12 + 'a pakistan/gopro 1 vlog/DJI_20250804204926_0298_D.MP4', 0.5, "the stranger with his arm round him, mountains behind (seen @0.5 by v1)"),
    sh("three of us on one motorbike", C12 + 'a pakistan/gopro 1 vlog/DJI_20250804204926_0298_D.MP4', 3.81, "same take, contiguous with the shot before (no jump cut); three on one motorbike (v5)"),
    sh("In Mongolia", C12 + 'a mongolia/sony clips/C0064.MP4', 7.0, "him on the airport bench (EP36; seen @8.0 by v1)"),
    sh("and one said yes", C12 + 'a mongolia/drone/DJI_20240403232021_0087_D.MP4', 7.0, "the white car alone on the plain (seen @8.0 by v1)"),
    sh("In the Amazon", C12 + 'Ecuador/iphone clips/IMG_6230.MP4', 1.0, "Tal in the Waorani village in daylight (v5, seen @1.0)"),
    sh("and an elder handed me", C12 + 'Ecuador/sony videos/00090 (1).MTS', 10.0, "the elder with the blowgun (approved build framing)", zoom=1.5, x=0.6, y=0.05),
    ish(7, "his real reaction on his first blowgun shot: the live payoff", zoom=1.5, x=0.5, y=0.1),
    sh("And at Victoria Falls", AF + 'IMG_5856-1.MP4', 10.5, "Victoria Falls, the edge (approved #5)"),
    sh("None of it was luck", C12 + 'china/gopro vlog/DJI_20250728132121_0083_D.MP4', 6.0, "him asking, face to face (approved #4 row 10)"),
    sh("and I had something to give", C12 + 'japan/iphone clips/IMG_3637.MP4', 0.5, "shows the owner his phone (vo-japan-mom)"),
    sh("And I'm not done skating", VN, 3.0, "still skating, Ha Giang; the skateboard icon rolls across under it"),
    sh("so follow along", AF + 'IMG_5857.MP4', 8.6, "grin straight into the lens at the falls (seen on a sheet by vo-this-is-tal); end on his face", nosplit=True),
]
# each graphic's own sound design (gfx-kit stem: whoosh in, hits on the lands), on the shot's first frame (shot lead = 0.06 s)
sfx = [dict(at=at, file=kwav(nm), off=-0.06, db=0, len=round(KIT_DUR.get(nm, 3.0) + 0.8, 2))
       for at, nm in (("I'm traveling to every country", 'skate-v6-countries'), ("with absolutely zero dollars", 'skate-v6-zero'),
                      ("Like when I wanted a safari", 'skate-v6-agencies'))]
spec = dict(name='vo-skate-across-the-world-v6', text=text, inserts=ins, shots=shots, sfx=sfx, look='C', tail=0.6, allow_short=True,
            gap_max=0.28, gap_in=0.15, split_vid=999, split_over=999, cap_y=1344, cap_size=54, cap_stroke=4,
            breaths={"No money for hotels": 0.36, "And getting around": 0.45},
            voice_settings={"stability": 0.3, "similarity_boost": 0.8, "style": 0.45, "use_speaker_boost": True, "speed": 1.05},
            voice_take='A (Tal 2026-11-10): eleven_multilingual_v2, stability 0.30, style 0.45, speed 1.05',
            kit=[dict(name=nm, graphic=g, params=f'{HERE}/gfx/kit/{nm}.json', mp4=kmp4(nm), sfx=kwav(nm)) for nm, (g, p) in KITS.items()],
            style_notes="v6 = v5 + Tal's 2026-11-10 opener (countries-pop -> swish -> $0 -> food / hotels / skate) built from gfx-kit; the swish is the ONE whip in the reel (Tal asked for it, VO-STYLE-SPEC 11.9 allows one into a card); graphics shots are gfx (no grade, no dark drop) and nocaps (they carry their own words)")
json.dump(spec, open(HERE + '/edit.json', 'w', encoding='utf8'), indent=1, ensure_ascii=False)

stops = [("MIAMI", -80.19, 25.76), ("", -82.37, 23.11), ("", -77.3, 18.1), ("", -77.0, -0.5), ("", -15.95, 23.7), ("", -13.05, 20.5),
         ("", 25.86, -17.92), ("", 35.7, -6.2), ("", 38.7, 9.0), ("", 31.24, 30.04), ("", 35.42, 29.58), ("", 32.86, 39.93), ("", 23.73, 37.98),
         ("", 19.82, 41.33), ("", 44.8, 41.7), ("", 58.4, 23.6), ("", 74.6, 36.3), ("", 79.8, 11.9), ("", 80.7, 7.3), ("", 112.9, -7.9),
         ("", 98.9, 8.1), ("", 102.1, 19.9), ("", 104.98, 22.8), ("", 108.0, 34.0), ("", 106.9, 47.9), ("", 121.5, 25.0), ("", 139.7, 35.7)]
pop = lambda text, t, until=None, dur=None, pin=True, style='place', size=None: {k: v for k, v in dict(
    type='pop', slot='pop', text=text, t=t, until=until, dur=dur, pin=pin, style=style, size=size).items() if v is not None}
plan = dict(
    map=dict(lon0=-95, lon1=145, lat0=-28, lat1=58, route=[dict(label=a, lon=b, lat=c) for a, b, c in stops],
             note="illustrative sweep through countries he has footage from (folders in A:/COPY 12); NOT his travel order; no pin in Israel or the West Bank"),
    items=[
        pop('PAKISTAN', 'ins0+1.50', until='ins1+0'),
        pop('TAIWAN', 'ins1+1.36', until='ins2+0'),
        pop('CHINA', 'ins2+0.84', until='ins3+0'),
        pop('OMAN', 'ins3+0.78', until='ins4+0'),
        pop('JORDAN', 'ins4+0.70', until='ins5+0'),
        dict(type='title', t="at:Hi, my name's Tal", until='at:I left Miami'),
        dict(type='map_home', t='at:I left Miami', age_t='at:seventeen', until='at:with a backpack'),
        dict(type='map_route', t='at:and nearly fifty', t2='end:countries later', until='at:I still almost'),
        pop('CHINA', 'at:Then in China', dur=1.0),
        pop('2 NIGHTS', 'at:two nights', dur=1.0, pin=False, style='num'),
        pop('2 BURGERS', 'at:two burgers', dur=1.0, pin=False, style='num'),
        pop('PAKISTAN', 'at:In Pakistan', dur=1.1),
        pop('MONGOLIA', 'at:In Mongolia', dur=1.1),
        pop('THE AMAZON', 'at:In the Amazon', dur=1.1),
        pop('VICTORIA FALLS', 'at:Victoria Falls', dur=1.2, size=78),
        dict(type='skate_out', t='at:not done skating', dur=1.6),
    ])
json.dump(plan, open(HERE + '/gfx_plan.json', 'w', encoding='utf8'), indent=1)
print('VO words', len(text.split()), 'shots', len(shots), 'inserts', len(ins), 'gfx items', len(plan['items']), 'kit', {k: KIT_DUR.get(k) for k in KITS})
