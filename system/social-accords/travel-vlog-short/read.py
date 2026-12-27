"""python read.py <from> [to] : transcripts of clips by number"""
import json,glob,os,sys; sys.stdout.reconfigure(encoding="utf8"); a=int(sys.argv[1]); b=int(sys.argv[2]) if len(sys.argv)>2 else 9999
for f in sorted(glob.glob("txt/*.json")):
    k=int(os.path.basename(f)[15:19])
    if not a<=k<=b: continue
    j=json.load(open(f,encoding="utf8"))
    if "bad" in j: print("==",k,"bad"); continue
    i=j["info"]; print(f"== {k:04d} {i['dur']:.0f}s {'VERTICAL' if i['h']>i['w'] else ''} {j['lang']}")
    for s in j["seg"]: print(f"{s[0]:6.1f} {s[2]}"[:260])
