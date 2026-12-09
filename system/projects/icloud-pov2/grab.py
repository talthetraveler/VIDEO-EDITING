# grab.py TAG out.json : pull the last "TAG[[...]]" JS result out of this session's transcript (no retyping signed URLs)
import json, sys
p = r"C:\Users\taldo\.claude\projects\C--Users-taldo-Downloads-videos-to-edit\7387fdd2-9d07-4873-92b2-2d6024b3fa82.jsonl"
tag, out = sys.argv[1], sys.argv[2]; found = None
for line in open(p, encoding="utf-8"):
    if tag not in line: continue
    try: d = json.loads(line)
    except Exception: continue
    st = [d]
    while st:
        o = st.pop()
        if isinstance(o, str):
            if tag + "[[" in o and "JSON.stringify" not in o: found = o
        elif isinstance(o, dict): st += list(o.values())
        elif isinstance(o, list): st += o
s = found
if s.lstrip().startswith('"'): s = json.JSONDecoder().raw_decode(s.lstrip())[0]
s = s[s.find(tag) + len(tag):]
arr = json.JSONDecoder().raw_decode(s)[0]
json.dump(arr, open(out, "w"), indent=0); print(tag, len(arr), "rows,", sum(a[2] for a in arr), "s")
