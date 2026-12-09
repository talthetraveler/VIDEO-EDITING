"""gfx_build.py (v5 copy, builder V1 2026-11-10: pops, title and cards moved to the top so the 0.70 H captions stay clear; VO-STYLE-SPEC 11.7): HyperFrames motion-graphics layer for vo-skate-across-the-world, composited over vo_build4's render.

Usage (run through the render queue only, never by hand):
  python gfx_build.py <project_dir>                          -> hf/index.html, <W>/gfx_overlay.mov, <project>/preview_gfx.mp4
  python gfx_build.py <project_dir> --html-only              -> just writes hf/index.html (for lint / snapshot)
  python gfx_build.py <project_dir> --full <in.mp4> <out.mp4> -> composites the (re-rendered) overlay at 1080x1920 onto a REEL_FULL_OUT render

Reads: edit.json (inserts, for the cold-open times), words.json + metrics.json (written by vo_build4 after the voice is cut),
gfx_plan.json (every graphic, anchored to a phrase of the VO or to a time inside a cold-open insert), gfx/ne_110m_land.geojson
(Natural Earth 110m land, public domain). Graphics only: no footage, no audio, no third-party art goes into the overlay.
"""
import json, os, re, subprocess, sys, math

PROJ = os.path.abspath(sys.argv[1])
HTML_ONLY = '--html-only' in sys.argv
FULL = sys.argv[sys.argv.index('--full') + 1:sys.argv.index('--full') + 3] if '--full' in sys.argv else None
S = json.load(open(f'{PROJ}/edit.json', encoding='utf8'))
PLAN = json.load(open(f'{PROJ}/gfx_plan.json', encoding='utf8'))
W = f"A:/CLAUDE WORK/reels/shorts/work/{S['name']}"
HF = f'{PROJ}/hf'
HFV = 'hyperframes@0.8.197'
os.makedirs(W, exist_ok=True)

words = json.load(open(f'{PROJ}/words.json', encoding='utf8'))
metrics = json.load(open(f'{PROJ}/metrics.json', encoding='utf8')) if os.path.exists(f'{PROJ}/metrics.json') else {}
TOTAL = float(metrics.get('total') or round(words[-1][2] + S.get('tail', 0.5), 3))
norm = lambda s: re.sub(r"[^a-z0-9']", '', s.lower())
NW = [norm(w[0]) for w in words]


def anchor(phrase):
    toks = [norm(t) for t in phrase.split() if norm(t)]
    hits = [i for i in range(len(NW) - len(toks) + 1) if NW[i:i + len(toks)] == toks]
    assert hits, f'gfx anchor not found in words.json: {phrase}'
    return hits[0], hits[0] + len(toks) - 1


def t_of(spec, key):
    """'at:<phrase>' = first word start, 'end:<phrase>' = last word end, number = seconds, 'ins<k>+<s>' = insert k start + s."""
    v = spec[key]
    if isinstance(v, (int, float)):
        return float(v)
    off = 0.0
    mo = re.match(r'^((?:at|end):.*?)([+-][\d.]+)$', v)
    if mo:
        v, off = mo.group(1), float(mo.group(2))
    if v.startswith('at:'):
        return words[anchor(v[3:])[0]][1] + off
    if v.startswith('end:'):
        return words[anchor(v[4:])[1]][2] + off
    m = re.match(r'ins(\d+)\+([\d.]+)$', v)
    if m:
        return INS_T0[int(m.group(1))] + float(m.group(2))
    raise ValueError(v)


# cold-open insert starts, the same arithmetic as vo_build4 (open / chain inserts sit back to back from 0)
INS_T0 = []
for e in S.get('inserts', []):
    if e.get('open'):
        INS_T0.append(0.0)
    elif e.get('chain'):
        INS_T0.append(INS_T0[-1] + S['inserts'][len(INS_T0) - 1]['dur'])
    else:
        INS_T0.append(None)

# ---------- map geometry (equirectangular window, drawn into a 1000 x H svg)
MAP = PLAN['map']
LON0, LON1, LAT0, LAT1 = MAP['lon0'], MAP['lon1'], MAP['lat0'], MAP['lat1']
MW = 1000.0
MH = round(MW * (LAT1 - LAT0) / (LON1 - LON0), 1)
px = lambda lon, lat: (round((lon - LON0) / (LON1 - LON0) * MW, 1), round((LAT1 - lat) / (LAT1 - LAT0) * MH, 1))
geo = json.load(open(f'{PROJ}/gfx/ne_110m_land.geojson', encoding='utf8'))
dparts = []
for f in geo['features']:
    g = f['geometry']
    polys = [g['coordinates']] if g['type'] == 'Polygon' else g['coordinates']
    for poly in polys:
        ring = poly[0]
        if not any(LON0 - 20 < x < LON1 + 20 and LAT0 - 20 < y < LAT1 + 20 for x, y in ring):
            continue
        pts = [px(x, y) for x, y in ring]
        dparts.append('M' + ' L'.join(f'{a},{b}' for a, b in pts) + 'Z')
LAND_D = ' '.join(dparts)

# route: Catmull-Rom through the stops, sampled to a polyline (so the skateboard can ride it with no plugin)
stops = [dict(s, xy=px(s['lon'], s['lat'])) for s in MAP['route']]
P = [s['xy'] for s in stops]


def cr(p0, p1, p2, p3, t):
    t2, t3 = t * t, t * t * t
    return tuple(0.5 * ((2 * p1[i]) + (-p0[i] + p2[i]) * t + (2 * p0[i] - 5 * p1[i] + 4 * p2[i] - p3[i]) * t2 + (-p0[i] + 3 * p1[i] - 3 * p2[i] + p3[i]) * t3) for i in (0, 1))


samples, stop_idx = [P[0]], [0]
for i in range(len(P) - 1):
    p0, p1, p2, p3 = P[max(0, i - 1)], P[i], P[i + 1], P[min(len(P) - 1, i + 2)]
    for k in range(1, 13):
        samples.append(cr(p0, p1, p2, p3, k / 12))
    stop_idx.append(len(samples) - 1)
cum = [0.0]
for a, b in zip(samples, samples[1:]):
    cum.append(cum[-1] + math.hypot(b[0] - a[0], b[1] - a[1]))
LEN = cum[-1]
ROUTE_D = 'M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in samples)
SAMPLES = [[round(x, 1), round(y, 1), round(c / LEN, 5)] for (x, y), c in zip(samples, cum)]
STOP_FRAC = [round(cum[i] / LEN, 5) for i in stop_idx]

# ---------- resolve the timeline
items = []
for it in PLAN['items']:
    r = dict(it)
    r['t'] = round(t_of(it, 't'), 3)
    if 'until' in it:
        r['end'] = round(t_of(it, 'until'), 3)
    elif 'dur' in it:
        r['end'] = round(r['t'] + it['dur'], 3)
    for k in ('t2', 't3', 'age_t'):
        if k in it:
            r[k] = round(t_of(it, k), 3)
    if 'cards' in it:
        r['cards'] = [[c[0], round(t_of({'x': c[1]}, 'x'), 3)] for c in it['cards']]
    items.append(r)
items.sort(key=lambda r: r['t'])
# a pop never overlaps the next pop in the same slot
for slot in ('pop',):
    pops = [r for r in items if r.get('slot') == slot]
    for a, b in zip(pops, pops[1:]):
        a['end'] = min(a['end'], b['t'] - 0.02)
for r in items:
    r['end'] = min(r.get('end', TOTAL), TOTAL - 0.05)
    assert r['end'] > r['t'] + 0.15, f"graphic too short: {r}"

DATA = dict(total=TOTAL, items=items, map=dict(w=MW, h=MH, land=LAND_D, route=ROUTE_D, len=round(LEN, 1), samples=SAMPLES,
            stops=[dict(name=s.get('label', ''), x=s['xy'][0], y=s['xy'][1], f=f) for s, f in zip(stops, STOP_FRAC)]))
json.dump(dict(DATA, map=dict(DATA['map'], land='(omitted)', samples=len(SAMPLES))), open(f'{PROJ}/gfx_resolved.json', 'w'), indent=1)

HTML = r"""<!doctype html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=1080, height=1920" />
<title>vo-skate-across-the-world graphics</title>
<script src="gsap.min.js"></script>
<style>
@font-face { font-family: "PoppinsX"; src: url("fonts/Poppins-ExtraBold.ttf") format("truetype"); font-weight: 800; }
@font-face { font-family: "PoppinsB"; src: url("fonts/Poppins-Bold.ttf") format("truetype"); font-weight: 700; }
html, body { margin: 0; padding: 0; background: transparent; }
#root { position: relative; width: 100%; height: 100%; overflow: hidden; background: transparent; }
.layer { position: absolute; inset: 0; pointer-events: none; }
.pop { position: absolute; left: 0; right: 0; top: 250px; height: 170px; display: flex; align-items: center; justify-content: center; opacity: 0; }
.pop .in { display: flex; align-items: center; gap: 18px; }
.pop .txt { font-family: "PoppinsX"; font-size: 104px; line-height: 1; letter-spacing: 2px; color: #fff;
  text-shadow: 0 6px 22px rgba(0,0,0,.55), 0 0 2px rgba(0,0,0,.6); white-space: nowrap; }
.pop.num .txt { color: #FFD60A; }
.pin { width: 46px; height: 62px; display: block; }
#flash { position: absolute; inset: 0; background: #fff; opacity: 0; }
#title { position: absolute; left: 0; right: 0; top: 200px; height: 420px; display: flex; flex-direction: column; align-items: center; justify-content: center; opacity: 0; }
#title .kick { font-family: "PoppinsB"; font-size: 44px; letter-spacing: 10px; color: rgba(255,255,255,.92); text-shadow: 0 4px 16px rgba(0,0,0,.6); }
#title .name { display: flex; gap: 10px; margin-top: 6px; }
#title .name span { display: block; font-family: "PoppinsX"; font-size: 250px; line-height: .95; color: #fff; letter-spacing: 6px;
  text-shadow: 0 10px 34px rgba(0,0,0,.55); }
#title .bar { width: 420px; height: 12px; border-radius: 6px; background: #FFD60A; margin-top: 18px; }
#cards { position: absolute; left: 90px; top: 300px; display: flex; flex-direction: column; gap: 22px; }
.card { display: block; width: max-content; padding: 16px 30px 12px 30px; border-radius: 14px; background: rgba(8,10,16,.78);
  font-family: "PoppinsX"; font-size: 76px; line-height: 1.05; color: #fff; letter-spacing: 1px; opacity: 0; }
.card b { color: #FFD60A; font-weight: 800; }
#mapwrap { position: absolute; left: 0; right: 0; top: 700px; height: 560px; display: flex; align-items: center; justify-content: center; opacity: 0; }
#mapbg { position: absolute; inset: 0; background: linear-gradient(180deg, rgba(4,7,13,0) 0%, rgba(4,7,13,.72) 22%, rgba(4,7,13,.72) 78%, rgba(4,7,13,0) 100%); }
#map { position: relative; display: block; }
.land { fill: rgba(255,255,255,.17); stroke: rgba(255,255,255,.38); stroke-width: 1.1; }
.route { fill: none; stroke: #FFD60A; stroke-width: 5; stroke-linecap: round; stroke-linejoin: round; }
.stop { fill: #fff; stroke: #0a0d14; stroke-width: 2; opacity: 0; }
.home { fill: #FFD60A; stroke: #0a0d14; stroke-width: 2.5; }
.ring { fill: none; stroke: #FFD60A; stroke-width: 3; opacity: 0; }
.mlabel { font-family: "PoppinsB"; font-size: 40px; fill: #fff; letter-spacing: 2px; paint-order: stroke; stroke: rgba(0,0,0,.65); stroke-width: 5px; }
.agetag rect { fill: #FFD60A; } .agetag text { font-family: "PoppinsX"; font-size: 40px; fill: #0a0d14; letter-spacing: 1px; }
#skate2 { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; }
</style>
</head>
<body>
<div id="root" data-composition-id="skategfx" data-start="0" data-width="1080" data-height="1920" data-duration="__TOTAL__">
  <div class="layer" id="pops"></div>
  <div id="title"><div class="kick" id="tkick">HI, MY NAME'S</div><div class="name" id="tname"><span>T</span><span>A</span><span>L</span></div><div class="bar" id="tbar"></div></div>
  <div id="cards"></div>
  <div id="mapwrap"><div id="mapbg"></div>
    <svg id="map" width="1000" height="__MH__" viewBox="0 0 1000 __MH__" overflow="visible">
      <path class="land" d="__LAND__"></path>
      <path class="route" id="route" d="__ROUTE__"></path>
      <g id="stops"></g>
      <circle class="ring" id="ring" r="16"></circle>
      <circle class="home" id="home" r="10"></circle>
      <text class="mlabel" id="homelabel">MIAMI</text>
      <g class="agetag" id="agetag" opacity="0"><rect width="176" height="60" rx="30"></rect><text x="88" y="44" text-anchor="middle">AGE 17</text></g>
      <g id="board" opacity="0"><rect x="-27" y="-7" width="54" height="13" rx="6.5" fill="#FFD60A" stroke="#0a0d14" stroke-width="2.5"></rect>
        <circle cx="-15" cy="10" r="5" fill="#fff" stroke="#0a0d14" stroke-width="2"></circle><circle cx="15" cy="10" r="5" fill="#fff" stroke="#0a0d14" stroke-width="2"></circle></g>
    </svg>
  </div>
  <svg id="skate2" viewBox="0 0 1080 1920" overflow="visible">
    <path id="trail" d="M-80,1560 L1160,1560" fill="none" stroke="rgba(255,255,255,.85)" stroke-width="5" stroke-dasharray="18 16" opacity="0"></path>
    <g id="board2" opacity="0"><rect x="-54" y="-14" width="108" height="26" rx="13" fill="#FFD60A" stroke="#0a0d14" stroke-width="4"></rect>
      <circle cx="-30" cy="20" r="10" fill="#fff" stroke="#0a0d14" stroke-width="3"></circle><circle cx="30" cy="20" r="10" fill="#fff" stroke="#0a0d14" stroke-width="3"></circle></g>
  </svg>
  <div id="flash"></div>
</div>
<script>
const D = __DATA__;
const tl = gsap.timeline({ paused: true });
const PIN = '<svg class="pin" viewBox="0 0 46 62"><path d="M23 2C11.4 2 2 11.2 2 22.6 2 38 23 60 23 60S44 38 44 22.6C44 11.2 34.6 2 23 2z" fill="#FFD60A" stroke="#0a0d14" stroke-width="3"/><circle cx="23" cy="22" r="7.5" fill="#0a0d14"/></svg>';
const popsEl = document.getElementById('pops');
const M = D.map;
const route = document.getElementById('route');
route.setAttribute('stroke-dasharray', M.len);
route.setAttribute('stroke-dashoffset', M.len);
const home = M.stops[0];
document.getElementById('home').setAttribute('cx', home.x); document.getElementById('home').setAttribute('cy', home.y);
document.getElementById('ring').setAttribute('cx', home.x); document.getElementById('ring').setAttribute('cy', home.y);
const hl = document.getElementById('homelabel'); hl.setAttribute('x', home.x + 18); hl.setAttribute('y', home.y + 50);
document.getElementById('agetag').setAttribute('transform', 'translate(' + (home.x + 18) + ',' + (home.y - 92) + ')');
const stopsG = document.getElementById('stops');
M.stops.slice(1).forEach(function (s, i) {
  const c = document.createElementNS('http://www.w3.org/2000/svg', 'circle');
  c.setAttribute('class', 'stop'); c.setAttribute('id', 'stop' + (i + 1)); c.setAttribute('cx', s.x); c.setAttribute('cy', s.y); c.setAttribute('r', 6.5);
  stopsG.appendChild(c);
});
const board = document.getElementById('board');
function placeBoard(f) {
  const S = M.samples; let k = 1;
  while (k < S.length - 1 && S[k][2] < f) k++;
  const a = S[k - 1], b = S[k], span = (b[2] - a[2]) || 1, u = Math.min(1, Math.max(0, (f - a[2]) / span));
  const x = a[0] + (b[0] - a[0]) * u, y = a[1] + (b[1] - a[1]) * u;
  const ang = Math.atan2(b[1] - a[1], b[0] - a[0]) * 180 / Math.PI;
  board.setAttribute('transform', 'translate(' + x.toFixed(1) + ',' + (y - 12).toFixed(1) + ') rotate(' + ang.toFixed(1) + ')');
}
placeBoard(0);
const wrap = document.getElementById('mapwrap');
let mapShown = false;
D.items.forEach(function (it, n) {
  const t = it.t, e = it.end;
  if (it.type === 'pop') {
    const el = document.createElement('div');
    el.className = 'pop' + (it.style === 'num' ? ' num' : ''); el.id = 'pop' + n;
    el.innerHTML = '<div class="in" id="popin' + n + '">' + (it.pin ? PIN : '') + '<div class="txt"' + (it.size ? ' style="font-size:' + it.size + 'px"' : '') + '>' + it.text + '</div></div>';
    popsEl.appendChild(el);
    tl.fromTo(el, { opacity: 0 }, { opacity: 1, duration: 0.12, ease: 'none' }, t);
    tl.fromTo('#popin' + n, { y: 34, scale: 0.86 }, { y: 0, scale: 1, duration: 0.32, ease: 'back.out(2.2)' }, t);
    tl.to(el, { opacity: 0, duration: 0.14, ease: 'none' }, e - 0.14);
  } else if (it.type === 'flash') {
    tl.fromTo('#flash', { opacity: 0 }, { opacity: 0.8, duration: 0.05, ease: 'none' }, t);
    tl.to('#flash', { opacity: 0, duration: 0.22, ease: 'power2.out' }, t + 0.05);
  } else if (it.type === 'title') {
    tl.fromTo('#title', { opacity: 0 }, { opacity: 1, duration: 0.1, ease: 'none' }, t);
    tl.fromTo('#tkick', { y: 24, opacity: 0 }, { y: 0, opacity: 1, duration: 0.3, ease: 'power3.out' }, t);
    tl.fromTo('#tname span', { y: 140, opacity: 0, rotation: 8 }, { y: 0, opacity: 1, rotation: 0, duration: 0.42, ease: 'back.out(1.8)', stagger: 0.07 }, t + 0.08);
    tl.fromTo('#tbar', { scaleX: 0 }, { scaleX: 1, duration: 0.35, ease: 'power3.out', transformOrigin: '50% 50%' }, t + 0.3);
    tl.to('#tname span', { y: -60, opacity: 0, duration: 0.2, ease: 'power2.in', stagger: 0.03 }, e - 0.24);
    tl.to(['#tkick', '#tbar'], { opacity: 0, duration: 0.18, ease: 'none' }, e - 0.2);
    tl.to('#title', { opacity: 0, duration: 0.05, ease: 'none' }, e - 0.03);
  } else if (it.type === 'cards') {
    const box = document.getElementById('cards');
    it.cards.forEach(function (c, j) {
      const el = document.createElement('div'); el.className = 'card'; el.id = 'card' + n + '_' + j;
      el.innerHTML = c[0].replace(/^(NO|ONE)\s/, '<b>$1</b> ');
      box.appendChild(el);
      tl.fromTo(el, { opacity: 0, x: -70 }, { opacity: 1, x: 0, duration: 0.26, ease: 'power3.out' }, c[1]);
      tl.to(el, { opacity: 0, x: 40, duration: 0.18, ease: 'power2.in' }, e - 0.2 + j * 0.03);
    });
  } else if (it.type === 'map_home') {
    tl.fromTo(wrap, { opacity: 0 }, { opacity: 1, duration: 0.25, ease: 'none' }, t);
    tl.fromTo('#home', { attr: { r: 0 } }, { attr: { r: 10 }, duration: 0.35, ease: 'back.out(3)' }, t + 0.1);
    tl.fromTo('#ring', { attr: { r: 10 }, opacity: 0.9 }, { attr: { r: 44 }, opacity: 0, duration: 0.8, ease: 'power2.out' }, t + 0.25);
    tl.fromTo('#homelabel', { opacity: 0 }, { opacity: 1, duration: 0.2, ease: 'none' }, t + 0.2);
    if (it.age_t) tl.fromTo('#agetag', { opacity: 0, scale: 0.6 }, { opacity: 1, scale: 1, duration: 0.28, ease: 'back.out(2.5)', transformOrigin: '0% 100%' }, it.age_t);
    tl.to(wrap, { opacity: 0, duration: 0.22, ease: 'none' }, e - 0.22);
    tl.set('#agetag', { opacity: 0 }, e);
  } else if (it.type === 'map_route') {
    const drawEnd = it.t2;
    tl.fromTo(wrap, { opacity: 0 }, { opacity: 1, duration: 0.2, ease: 'none' }, t);
    tl.fromTo(board, { opacity: 0 }, { opacity: 1, duration: 0.12, ease: 'none' }, t + 0.1);
    const pr = { f: 0 };
    tl.fromTo(pr, { f: 0 }, { f: 1, duration: drawEnd - t - 0.1, ease: 'power1.inOut',
      onUpdate: function () { route.setAttribute('stroke-dashoffset', (M.len * (1 - pr.f)).toFixed(1)); placeBoard(pr.f); } }, t + 0.1);
    M.stops.slice(1).forEach(function (s, i) {
      // ease power1.inOut: invert approximately by sampling, so each dot pops as the board passes it
      let u = 0; for (let k = 0; k <= 200; k++) { const x = k / 200; const y = x < 0.5 ? 2 * x * x : 1 - Math.pow(-2 * x + 2, 2) / 2; if (y >= s.f) { u = x; break; } }
      tl.fromTo('#stop' + (i + 1), { opacity: 0, attr: { r: 0 } }, { opacity: 1, attr: { r: 6.5 }, duration: 0.18, ease: 'back.out(3)' }, t + 0.1 + u * (drawEnd - t - 0.1));
    });
    tl.to(wrap, { opacity: 0, duration: 0.22, ease: 'none' }, e - 0.22);
  } else if (it.type === 'skate_out') {
    const b2 = document.getElementById('board2'); const pr2 = { x: -120 };
    tl.fromTo('#trail', { opacity: 0 }, { opacity: 0.85, duration: 0.15, ease: 'none' }, t);
    tl.fromTo(b2, { opacity: 0 }, { opacity: 1, duration: 0.1, ease: 'none' }, t);
    tl.fromTo('#trail', { attr: { 'stroke-dashoffset': 0 } }, { attr: { 'stroke-dashoffset': -340 }, duration: e - t, ease: 'none' }, t);
    tl.fromTo(pr2, { x: -120 }, { x: 1200, duration: e - t, ease: 'power1.in',
      onUpdate: function () { b2.setAttribute('transform', 'translate(' + pr2.x.toFixed(1) + ',1532) rotate(' + (Math.sin(pr2.x / 60) * 3).toFixed(2) + ')'); } }, t);
    tl.to('#trail', { opacity: 0, duration: 0.2, ease: 'none' }, e - 0.2);
  }
});
tl.set({}, {}, D.total);
window.__timelines = window.__timelines || {};
window.__timelines["skategfx"] = tl;
</script>
</body>
</html>
"""
html = (HTML.replace('__TOTAL__', f'{TOTAL:.3f}').replace('__MH__', str(MH)).replace('__LAND__', LAND_D)
        .replace('__ROUTE__', ROUTE_D).replace('__DATA__', json.dumps(DATA)))
os.makedirs(HF, exist_ok=True)
open(f'{HF}/index.html', 'w', encoding='utf8').write(html)
print('wrote', f'{HF}/index.html', 'total', TOTAL, 'items', len(items), 'map', MW, 'x', MH, 'route len', round(LEN))
for r in items:
    print(f"  {r['t']:6.2f}-{r['end']:6.2f} {r['type']:10s} {r.get('text', '')}")
if HTML_ONLY:
    sys.exit(0)


def run(c, **k):
    print('+', ' '.join(c) if isinstance(c, list) else c, flush=True)
    return subprocess.run(c, stdin=subprocess.DEVNULL, check=True, **k)


NPX = 'npx.cmd' if os.name == 'nt' else 'npx'
OV = f'{W}/gfx_overlay.mov'
import hashlib
key = hashlib.sha1(html.encode('utf8')).hexdigest()
old = open(OV + '.k').read() if os.path.exists(OV + '.k') else ''
if not os.path.exists(OV) or old != key:
    run([NPX, '--yes', HFV, 'lint', HF])
    run([NPX, '--yes', HFV, 'render', HF, '--format', 'mov', '--fps', '30', '--workers', '1', '--output', OV])
    open(OV + '.k', 'w').write(key)
pf = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=codec_name,pix_fmt,width,height:format=duration', '-of', 'json', OV],
                    capture_output=True, text=True).stdout
print('overlay', pf.replace('\n', ' '))
_pix = json.loads(pf)['streams'][0]['pix_fmt']
assert _pix.startswith(('yuva', 'rgba', 'bgra', 'argb', 'abgr', 'gbrap')) or 'a' in _pix.split('p')[0][-1:], f'overlay has no alpha channel: {_pix}'


def composite(src, out, w, h, crf):
    dec = ['-c:v', 'libvpx-vp9'] if OV.endswith('.webm') else []
    fc = (f"[1:v]fps=30,scale={w}:{h}:flags=lanczos:out_color_matrix=bt709:out_range=tv,format=yuva420p[g];"
          f"[0:v][g]overlay=0:0:eof_action=pass:format=auto,format=yuv420p[v]")
    run(['ffmpeg', '-v', 'error', '-y', '-i', src, *dec, '-i', OV, '-filter_complex', fc, '-map', '[v]', '-map', '0:a', '-c:v', 'libx264', '-preset', 'medium',
         '-crf', str(crf), '-r', '30', '-color_range', 'tv', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-c:a', 'copy',
         '-movflags', '+faststart', out])
    d = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', out], capture_output=True, text=True).stdout.strip()
    print('done', out, d, 's', round(os.path.getsize(out) / 1e6, 2), 'MB')


if FULL:
    composite(FULL[0], FULL[1], 1080, 1920, 18)
else:
    composite(f'{PROJ}/preview.mp4', f'{PROJ}/preview_gfx.mp4', 540, 960, 26)
