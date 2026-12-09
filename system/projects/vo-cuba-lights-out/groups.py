# Reproduces vo_build4's caption grouping on the cached voice words, then merges "Thank you," + "me." into one caption
# (render 1: "me." got 4 frames and vanished, killing the joke). Writes captions_override into edit.json; rerun after mk.py.
import json, re
S = json.load(open('edit.json', encoding='utf8'))
words = json.load(open('words.json', encoding='utf8'))
words = words if isinstance(words, list) else words['words']
CAPWORDS = S.get('cap_words', 4)
groups, cur = [], []
for i, w in enumerate(words):
    cur.append(i)
    sent = bool(re.search(r'[.!?…]["\']?$', w[0])); comma = bool(re.search(r'[,;:—-]$', w[0])) or w[0].endswith('"')
    nxt = words[i + 1] if i + 1 < len(words) else None
    long_ = nxt and len(' '.join(words[j][0] for j in cur + [i + 1])) > 26
    gap_ = nxt and nxt[1] - w[2] > 0.4
    if sent or (comma and len(cur) >= 2) or len(cur) >= CAPWORDS or (long_ and len(cur) >= 2) or nxt is None or gap_:
        groups.append(cur); cur = []
k = next(i for i, g in enumerate(groups) if words[g[0]][0] == 'Thank')
assert words[groups[k + 1][0]][0] == 'me.', [words[j][0] for j in groups[k + 1]]
groups[k] = groups[k] + groups.pop(k + 1)
S['captions_override'] = groups
json.dump(S, open('edit.json', 'w', encoding='utf8'), indent=1, ensure_ascii=False)
print('groups', len(groups), '| merged:', ' '.join(words[j][0] for j in groups[k]))
