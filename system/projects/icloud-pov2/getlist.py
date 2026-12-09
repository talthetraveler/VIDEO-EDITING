# getlist.py TAG out.json : pull the last "TAG[[...]]" JS result out of this session's transcript
import json,sys
tag,out=sys.argv[1],sys.argv[2]
p=r"C:\Users\taldo\.claude\projects\C--Users-taldo-Downloads-videos-to-edit\d805ccf2-05d2-4875-8beb-cf55318cf9c8.jsonl"
key=tag+'[[\\"IMG_'; found=None
for line in open(p,encoding="utf-8"):
    if tag not in line: continue
    try: d=json.loads(line)
    except: continue
    st=[d]
    while st:
        o=st.pop()
        if isinstance(o,str):
            if key in o and 'import json' not in o: found=o
        elif isinstance(o,dict): st+=list(o.values())
        elif isinstance(o,list): st+=o
i=found.find(key)+len(tag); j=found.find(']]"',i)
arr=json.loads(json.loads('"'+found[i:j+2]+'"')); json.dump(arr,open(out,"w"),indent=0); print(len(arr), round(sum(a[3] for a in arr)/1e9,2),"GB")
