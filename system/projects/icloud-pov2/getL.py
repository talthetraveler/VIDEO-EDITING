# getL.py TAG out.json : pull the last 'TAG[[[...]]]' JS result string out of this session's transcript
import json, sys
tag, out = sys.argv[1], sys.argv[2]
p = r"C:\Users\taldo\.claude\projects\C--Users-taldo-Downloads-videos-to-edit\d805ccf2-05d2-4875-8beb-cf55318cf9c8.jsonl"
found = None
for line in open(p, encoding="utf-8"):
    if tag + "[" not in line:
        continue
    try:
        d = json.loads(line)
    except Exception:
        continue
    st = [d]
    while st:
        o = st.pop()
        if isinstance(o, str):
            s = o.strip().split("\n")[0]       # the tool appends "(captured at origin ...)" after the value
            if s.startswith('"'):
                try:
                    s = json.loads(s)
                except Exception:
                    pass
            if isinstance(s, str) and s.startswith(tag + "[[[") and "import json" not in s:
                found = s
        elif isinstance(o, dict):
            st += list(o.values())
        elif isinstance(o, list):
            st += o
arr = json.loads(found[len(tag) + 1:-1])
json.dump(arr, open(out, "w"), indent=0)
print(len(arr), round(sum(a[3] for a in arr) / 1e6), "MB")
