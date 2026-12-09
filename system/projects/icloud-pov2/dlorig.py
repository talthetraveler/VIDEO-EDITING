# dlorig.py list.json : download originals to orig/ (size-checked), 3 at a time, no conversion
import json,os,sys,urllib.request,concurrent.futures as cf
arr=json.load(open(sys.argv[1]))
def get(x):
    fn,_,_,size,url=x; o="orig/"+fn
    if os.path.exists("sdr/"+fn.rsplit(".",1)[0]+".mp4"): return fn,"have-sdr"
    if os.path.exists(o) and os.path.getsize(o)==size: return fn,"have"
    try: urllib.request.urlretrieve(url,o)
    except Exception as e: return fn,"ERR "+str(e)[:50]
    return fn,"ok" if os.path.getsize(o)==size else "SIZE"
with cf.ThreadPoolExecutor(3) as ex:
    for fn,s in ex.map(get,arr): print(fn,s,flush=True)
