import json,urllib.request,os,concurrent.futures as cf
arr=json.load(open("cand4.json"))
def get(x):
    fn,date,dur,size,url=x; out="med/"+fn.rsplit('.',1)[0]+".mp4"
    if os.path.exists(out) and os.path.getsize(out)==size: return fn,"have"
    try:
        urllib.request.urlretrieve(url,out); s=os.path.getsize(out)
        return fn, "ok" if s==size else f"SIZE {s} vs {size}"
    except Exception as e: return fn,"ERR "+str(e)[:80]
with cf.ThreadPoolExecutor(2) as ex:
    for fn,st in ex.map(get,arr): print(fn,st,flush=True)
