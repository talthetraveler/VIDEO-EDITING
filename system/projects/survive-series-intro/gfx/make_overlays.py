"""make_overlays.py: write edit.json["overlays"] for survive_overlay.py from the build's own words.json (timeline seconds).
The four questions are word-chunked like DccHBfIKiUv: each chunk appears on its first spoken word and holds until the next
chunk; the last chunk of a question holds 0.25 s past its last word (never past the next question's first word).
Pure text/JSON, no rendering. Run after a VO_DRY or full build has written words.json."""
import json, os, re

P = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = json.load(open(f'{P}/edit.json', encoding='utf8'))
W = json.load(open(f'{P}/words.json', encoding='utf8'))
norm = lambda s: re.sub(r"[^a-z0-9']", '', s.lower())
nw = [norm(w[0]) for w in W]
# (question index, [(first word of chunk as it is spoken, on-screen text)])
Q = [
    [('can', 'can I'), ('survive', 'can I\nsurvive'), ('two', 'two years'), ('traveling', 'traveling\nthe world'), ('with', 'with no\nmoney?')],
]
starts = [i for i in range(len(nw) - 2) if nw[i:i + 3] == ['can', 'i', 'survive']]
assert len(starts) == len(Q), starts
ov = []
for q, chunks in enumerate(Q):
    i, end_q = starts[q], (starts[q + 1] if q + 1 < len(Q) else None)
    last_word = (end_q - 1) if end_q else next(j for j in range(i, len(nw)) if W[j][0].endswith('?'))
    times = []
    for first, text in chunks:
        while nw[i] != first:
            i += 1
        times.append((W[i][1], text))
        i += 1
    for k, (t0, text) in enumerate(times):
        if k + 1 < len(times):
            t1 = times[k + 1][0]
        else:
            t1 = W[last_word][2] + 0.25
            if end_q is not None:
                t1 = min(t1, W[end_q][1] - 0.02)
        ov.append(dict(t0=round(max(0.0, t0 - 0.04), 3), t1=round(t1, 3), text=text, style='hook'))
ov[0]['t0'] = 0.0
S['overlays'] = ov
json.dump(S, open(f'{P}/edit.json', 'w', encoding='utf8'), indent=1, ensure_ascii=False)
for o in ov:
    print(f"{o['t0']:6.2f}-{o['t1']:6.2f}  {o['text']!r}")
