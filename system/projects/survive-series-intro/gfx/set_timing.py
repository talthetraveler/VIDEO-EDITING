"""set_timing.py: after a VO_DRY run has written words.json, fit everything that depends on the voice take.
- shot starts the way vo_build4 computes them (anchor word onset - lead 0.06); any shot under 0.62 s is dropped (the one
  before it holds longer) so the build's 0.6 s assertion cannot fail; logged.
- profile-card params: duration = its shot + 0.3 s, hit_at = the word 'followers' on the graphic's clock.
- promo grid duration (gfx/timing.json, read by promo_grid.py) = its shot + 0.3 s.
- the profile card's SFX stem entry in edit.json (len = duration + 0.8).
- the title overlays (make_overlays.py).
Text/JSON only, no rendering."""
import json, os, re, subprocess, sys

G = os.path.dirname(os.path.abspath(__file__))
P = os.path.dirname(G)
S = json.load(open(f'{P}/edit.json', encoding='utf8'))
W = json.load(open(f'{P}/words.json', encoding='utf8'))
norm = lambda s: re.sub(r"[^a-z0-9']", '', s.lower())
nw = [norm(w[0]) for w in W]


def anchor(ph):
    t = [norm(x) for x in ph.split() if norm(x)]
    h = [i for i in range(len(nw) - len(t) + 1) if nw[i:i + len(t)] == t]
    assert h, ph
    return h[0]


total = round((W[-1][2] + S.get('tail', 0.5)) * 30) / 30
starts = [0.0 if not sh.get('at') else max(0.0, W[anchor(sh['at'])][1] - sh.get('lead', 0.06)) for sh in S['shots']]
keep, ks = [], []
for k, sh in enumerate(S['shots']):
    end = starts[k + 1] if k + 1 < len(starts) else total
    if k > 0 and end - starts[k] < 0.62 and not sh.get('gfx'):
        print(f'DROP shot {k} "{sh.get("at")}" only {end - starts[k]:.2f}s')
        continue
    keep.append(sh)
    ks.append(starts[k])
S['shots'] = keep
ks.append(total)
for k, sh in enumerate(keep):
    print(f'{k:2d} {ks[k]:6.2f}-{ks[k + 1]:6.2f} {ks[k + 1] - ks[k]:5.2f}s  {sh.get("at") or "(open)"}')
    if 'profile-card' in sh['clip']:
        d = round(ks[k + 1] - ks[k] + 0.3, 2)
        hit = round(W[anchor('followers')][1] - ks[k] + 0.05, 2)
        pp = f'{G}/kit/survive-intro-profile.json'
        pj = json.load(open(pp, encoding='utf8'))
        pj.update(duration=max(d, hit + 0.5), hit_at=hit)
        json.dump(pj, open(pp, 'w', encoding='utf8'), indent=1, ensure_ascii=False)
        stem = sh['clip'][:-4] + '.sfx.wav'
        S['sfx'] = [e for e in S.get('sfx', []) if e.get('file') != stem] + [
            dict(at=sh['at'], file=stem, off=-0.06, db=-4, len=round(pj['duration'] + 0.8, 2))]
        print('   profile-card duration', pj['duration'], 'hit_at', hit)
    if 'promo_grid' in sh['clip']:
        d = round(ks[k + 1] - ks[k] + 0.3, 2)
        json.dump(dict(grid_duration=d), open(f'{G}/timing.json', 'w'))
        print('   promo grid duration', d)
json.dump(S, open(f'{P}/edit.json', 'w', encoding='utf8'), indent=1, ensure_ascii=False)
print('total', total, 's,', len(keep), 'shots,', round(len(keep) / total * 60, 1), 'cuts/min')
subprocess.run([sys.executable, f'{G}/make_overlays.py'], check=True)
