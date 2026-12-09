"""gen.py: writes edit.json for survive-week-taiwan. Beats = [alias, in, out, why, extra]; captions from Groq word times
(work/survive-week-taiwan/<clip>.json), 1-3 words, lowercase except I, never under the hook title. Text only, no media."""
import json, re, os
P = os.path.dirname(os.path.abspath(__file__))
WK = 'A:/CLAUDE WORK/reels/shorts/work/survive-week-taiwan'
D = 'A:/COPY 12/taiwan/iphone clips/'
src = {k: D + f'IMG_{k}.MP4' for k in ['8891', '9847', '8951', '8690', '8681', '8815', '8812', '8831', '8890', '9306', '9363', '9518', '9520', '9845']}
wname = {k: (os.path.basename(v).rsplit('.', 1)[0]) for k, v in src.items()}
B = [
    # hook: his own line at the glamping tent ("So I'm in Taiwan right now. I'm staying in this tent for free by making them a promotional video"), picture swaps him / the place / the food
    ['8891', 0.21, 1.45, "HOOK shot 1 (him): grinning, pointing at the tent he got for a video, his own words in sync: 'What's up guys? So I'm in Taiwan'. Title 'can I / survive'", {}],
    ['8891', 1.45, 2.65, "HOOK shot 2 (the place): mountains over the farm stay where the week ends (IMG_9847 @21, no face). Line runs on: 'right now. I'm staying in this'", {'picture': {'clip': '9847', 'in': 20.6}}],
    ['8891', 2.65, 3.8, "HOOK shot 3 (the food): his free dinner on the table at the tent (IMG_8951). Line: 'tent for free'", {'picture': {'clip': '8951', 'in': 4.0}}],
    ['8891', 3.8, 5.84, "his face again, in sync: 'by making them a promotional video.' (dip 5.81)", {}],
    # the setback first (ref NYC: the setback in the middle; here it is where the week starts)
    ['8690', 0.07, 8.62, "SETBACK, night, with a friend: 'Alright, so I didn't find a place to stay for free. I just arrived at this hostel. We've arrived at five hostels. Everything has been fully booked.'", {}],
    ['8681', 27.86, 34.12, "the turn, his face on the night street: 'Oh my god, one more woman just said that I can live at her house right now. I don't know where to sleep, so I might go sleep with a local.'", {}],
    # next morning: breakfast
    ['8815', 0.08, 4.48, "next stop, to camera with friends at a cafe: 'Alright, first stop for today is breakfast. Let's see if I can get it for free.'", {}],
    ['8812', 32.68, 36.7, "the ask (his phone hangs on his chest, so the picture is the table that came out, IMG_8831 5.0-9.0, no face): 'And in exchange, I won't pay for the food. I'll make you the video, and then after we can speak more.'", {'picture': {'clip': '8831', 'in': 5.0}}],
    ['8831', 0.62, 4.87, "the yes, at the table with his friend: 'Let's go, got all this food for free by making them a promotional video.'", {}],
    # the glamping tent by the sea
    ['8890', 0.3, 7.26, "inside the tent: 'Oh my God, let's go. Staying in this tent for free with the food. Now check this out. This is the seaside view.'", {}],
    ['8951', 0.07, 3.5, "his free dinner at the tent: 'Let's go, having my free dinner right now.' (the plates)", {}],
    # more yeses, fast
    ['9306', 0.09, 2.51, "the go-kart track, him and a friend grinning: 'Let's go, just got go-karting for free.'", {}],
    ['9363', 0.02, 3.91, "a restaurant: 'Bro, I cannot believe this. They just brought out all this food for free for me.' (cut long before 'for free and getting paid' at 18.2)", {}],
    ['9518', 1.16, 8.01, "Jiufen, the deal with the hostel man (on screen, Tal's voice): 'So I'll make a video showing Jiufen Street, showing the nightlife area. Stay one night free, and tomorrow I'll give you the video.'", {}],
    ['9520', 0.73, 3.18, "the bunk: 'Let's go. Got a place to stay for free tonight.' (out after 'tonight', before the camera swings)", {}],
    # the end: a farm stay in the mountains, room + dinner + breakfast
    ['9845', 0.4, 6.45, "the last deal, on the phone in the mountains: 'Okay, perfect. So I will make the video. He will provide me the free room, and you can make the food for me.'", {}],
    ['9847', 8.37, 19.9, "END, walking out to the view: 'This is unreal. I cannot believe we just arrived here without a plan from hitchhiking with some random guy. And we got a free place to stay. We got free dinner tonight and free breakfast tomorrow. Let's go.'", {}],
]
FIX = {'$100.': 'a hundred dollars', '$100': 'a hundred dollars', '$800.': 'eight hundred', '$800': 'eight hundred'}


def words(k):
    r = json.load(open(f'{WK}/{wname[k]}.json', encoding='utf8'))
    return r.get('words') or [w for s in r['segments'] for w in s.get('words', [])]


def low(t):
    out = []
    for w in t.split():
        lw = w.lower()
        out.append('I' + lw[1:] if re.match(r"^i('m|'ve|'ll|'d)?[,.!?]*$", lw) else lw)
    return ' '.join(out)


caps = [dict(clip='9847', t0=8.37, t1=8.74, text='this')]
for k, a, b, why, ex in B:
    if k == '8891' and a < 3.7:
        continue   # no small captions under the hook title (as in the reference)
    ws = [w for w in words(k) if w['start'] >= a - 0.1 and w['start'] < b - 0.08 and w['end'] <= b + 0.06]   # a word the out-point cuts is not captioned
    grp = []

    def flush():
        if grp:
            t = ' '.join(w['word'].strip() for w in grp).rstrip(',.')
            for a_, b_ in FIX.items():
                t = t.replace(a_, b_)
            caps.append(dict(clip=k, t0=round(max(a, grp[0]['start']), 2), t1=round(min(b, grp[-1]['end'] + 0.15), 2), text=low(t)))
        grp.clear()
    for w in ws:
        if grp and (w['start'] - grp[-1]['end'] > 0.3 or len(grp) >= 3):
            flush()
        grp.append(w)
        if re.search(r'[.?!,]$', w['word'].strip()) and len(grp) >= 2:
            flush()
    flush()
caps = [c for c in caps if not (' ' not in c['text'] and c['t1'] - c['t0'] < 0.3 and c['text'] not in ('this',))]   # a lone clipped word
beats = []
for k, a, b, why, ex in B:
    bt = {'clip': k, 'in': a, 'out': b, 'why': why}
    bt.update(ex)
    beats.append(bt)
ov = [dict(t0=0.0, t1=0.5, text='can I'), dict(t0=0.5, t1=1.24, text='can I\nsurvive'),
      dict(t0=1.24, t1=1.75, text='a week'), dict(t0=1.75, t1=2.44, text='a week\nin taiwan'),
      dict(t0=2.44, t1=2.95, text='with no'), dict(t0=2.95, t1=3.59, text='with no\nmoney?')]
for o in ov:
    o['style'] = 'hook'
S = dict(name='survive-week-taiwan', format='survive-a-day (ig-refs-2026-11-17 section L)', reference=['DccHBfIKiUv', 'Dc15VVpKVNy'],
         layout='middle', title_lines=[' '], flag='none', title_hold=0.001, cap_size=46, cap_y=1300,
         src=src, beats=beats, captions=caps, overlays=ov,
         title='Can I survive a week in Taiwan with no money?')
json.dump(S, open(f'{P}/edit.json', 'w', encoding='utf8'), ensure_ascii=False, indent=1)
tot = sum(b - a for _, a, b, _, _ in B)
print('beats', len(B), 'dur', round(tot, 2), 'captions', len(caps))
for c in caps:
    print(c['clip'], c['t0'], c['t1'], c['text'])
