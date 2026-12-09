"""gen.py: writes edit.json for survive-day-taiwan. Beats = [alias, in, out, why, extra]; captions from Groq word times
(work/survive-day-taiwan/<clip>.json), 1-3 words, lowercase except I, never under the hook title. Text only, no media."""
import json, re, os
P = os.path.dirname(os.path.abspath(__file__))
WK = 'A:/CLAUDE WORK/reels/shorts/work/survive-day-taiwan'
D = 'A:/COPY 12/taiwan/iphone clips/'
src = {k: D + f'IMG_{k}.MP4' for k in ['9107', '9058', '9059', '9060', '9062', '9064', '9065', '9068', '9069', '9075', '9112', '9141', '9013']}
src['45A7'] = 'A:/COPY 12/taiwan/45A7AAE1-507C-4368-B48A-4311C4CD8CE1.MP4'
for k in ['9105', '9099', '9095']:
    src[k] = D + f'IMG_{k}.MOV'
wname = {k: (os.path.basename(v).rsplit('.', 1)[0]) for k, v in src.items()}
B = [
    # hook: his own line from the sushi counter as a cold open, picture swaps him / the place / the food (ref DccHBfIKiUv 0-3.7 s)
    ['9107', 0.12, 1.22, "HOOK shot 1 (him): grinning at the sushi counter, his own words in sync: 'This is insane.' Title 'can I / survive'", {}],
    ['9107', 1.22, 2.32, "HOOK shot 2 (the place): the east coast of Taiwan, mountains into the sea, on his way to Hualien that day (IMG_9013, same IMG run). His line runs on: 'I cannot believe I'm eating here'", {'picture': {'clip': '9013', 'in': 2.0, 'layout': 'fill', 'x': 0.55}}],
    ['9107', 2.32, 3.12, "HOOK shot 3 (the food being made): the chef slicing the fish at that sushi counter, no face", {'picture': {'clip': '9105', 'in': 1.2, 'hdr': True}}],
    ['9107', 3.12, 4.02, "HOOK shot 4 (the food): a nigiri on the blue plate. Line ends '...for free. Check this out.' (energy dip 4.02)", {'picture': {'clip': '9099', 'in': 1.0, 'hdr': True}}],
    # setup, to camera (ref 3.7-12.8)
    ['45A7', 0.01, 2.22, "SETUP: helmet on, thumbs up on a lit Hualien street: 'Alright, so I hitchhiked, I survived,' (cut at the dip before 'I got a motorbike for free and they're paying me 100 bucks': the paid part is left out, nothing on screen claims zero money)", {}],
    ['45A7', 15.48, 23.75, "SETUP 2, the plan, same take: 'Now I'm gonna go to the best restaurant in town and offer to make them a video. Let's see if I can eat for free. I don't know, but let's go!' = the reference's 'I don't know, but we're about to find out'", {}],
    # stop 1: the best restaurant in town (ref ask 12.8-31.3, kept long and whole)
    ['9058', 26.0, 34.13, "STOP 1, the ask, the owner close in frame (masked): 'Is this something you're interested in?' / 'I don't know, so should I pay you or what?' / 'I don't have time right now.'", {}],
    ['9058', 36.55, 46.19, "the offer: 'I do it for you for free since you don't have time... one meal free and I make you the video free.' / 'Okay, no problem.'", {}],
    ['9058', 50.45, 60.6, "the twist: 'No, no, actually we are fully booked tonight... maybe tomorrow night.' (the no)", {}],
    ['9059', 2.21, 7.77, "his face walking out, half a win: 'So I've got a place to eat tomorrow night for free at least. And now I've got to go to a more fancy restaurant.'", {}],
    # stop 2: the fanciest restaurant (ref stop 2 64.9-104: build-up, the ask, the BIG yes, the reaction walking out)
    ['9060', 0.95, 7.08, "STOP 2 build-up, his face on the night street: 'This is the second most famous restaurant in town. Minimum spending here is $100.' (cut before the wall shot)", {}],
    ['9062', 0.01, 8.49, "the ask to the hostess (fully booked again): 'I can sit in here or sit in here... just put some food. I make one quick video.'", {}],
    ['9064', 0.09, 2.56, "the wait (ref: checking her pulse): 'Alright, she's gonna go ask the chef.' Picture = that chef at his counter (the clip itself is a whip pan)", {'picture': {'clip': '9095', 'in': 0.3, 'hdr': True}}],
    ['9065', 0.0, 7.92, "THE YES: '9 o'clock I come back? Yes. He say okay? Yes. I make the video free and he give the food free.'", {}],
    ['9068', 0.04, 4.55, "his reaction outside (ref 'the best reaction I've ever gotten'): 'Oh my god, I can't believe that I'm eating sushi for free at the fanciest restaurant. Oh my god.' Runs to the last frame", {}],
    # bonus stop while waiting (short)
    ['9069', 1.55, 8.59, "an hour to kill: 'I have an hour to kill before I go for sushi, so I'm going to go up to this last restaurant, maybe I can get something here for free'", {}],
    ['9075', 0.23, 3.71, "third yes, his face at the table: 'So I just got a maximum spend of 800.' (Taiwan dollars; he did not end up eating there, IMG_9161)", {}],
    # payoff + end
    ['9112', 0.1, 5.92, "the payoff: his grin, then the plate: 'This is the fatty tuna, bluefin tuna. Let's go.'", {}],
    ['9141', 12.94, 18.6, "END on his verdict to camera, sharp: 'This is literally the best sushi I've ever had in my life and I'm eating it for free.' (in/out as in the approved sushi reel)", {}],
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


caps = [dict(clip='9141', t0=12.95, t1=13.42, text='this is')]
for k, a, b, why, ex in B:
    if k == '9107':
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
ov = [dict(t0=0.0, t1=0.4, text='can I'), dict(t0=0.4, t1=1.1, text='can I\nsurvive'),
      dict(t0=1.1, t1=1.55, text='a day'), dict(t0=1.55, t1=2.2, text='a day\nin taiwan'),
      dict(t0=2.2, t1=2.6, text='by trading'), dict(t0=2.6, t1=3.0, text='by trading\nmy videos'),
      dict(t0=3.0, t1=3.9, text='for food?')]
for o in ov:
    o['style'] = 'hook'
S = dict(name='survive-day-taiwan', format='survive-a-day (ig-refs-2026-11-17 section L)', reference=['DccHBfIKiUv', 'Dc15VVpKVNy'],
         layout='middle', title_lines=[' '], flag='none', title_hold=0.001, cap_size=46, cap_y=1300,
         src=src, beats=beats, captions=caps, overlays=ov,
         title='Can I survive a day in Taiwan by trading my videos for food?')
json.dump(S, open(f'{P}/edit.json', 'w', encoding='utf8'), ensure_ascii=False, indent=1)
tot = sum(b - a for _, a, b, _, _ in B)
print('beats', len(B), 'dur', round(tot, 2), 'captions', len(caps))
for c in caps:
    print(c['clip'], c['t0'], c['t1'], c['text'])
