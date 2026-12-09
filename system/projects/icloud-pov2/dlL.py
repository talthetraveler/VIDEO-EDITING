# dlL.py list.json : download Apple's 1080p SDR renditions ([name, date, dur, size, url] rows) into large/, size-checked
import json, urllib.request, os, sys, concurrent.futures as cf
HERE = os.path.dirname(os.path.abspath(__file__))
arr = json.load(open(sys.argv[1]))
def get(x):
    fn, date, dur, size, url = x
    out = os.path.join(HERE, "large", fn.rsplit(".", 1)[0] + ".mp4")
    if os.path.exists(out) and os.path.getsize(out) == size:
        return fn, "have"
    try:
        urllib.request.urlretrieve(url, out + ".part")
        s = os.path.getsize(out + ".part")
        if s == size:
            os.replace(out + ".part", out)
            return fn, "ok"
        return fn, f"SIZE {s} vs {size}"
    except Exception as e:
        return fn, "ERR " + str(e)[:80]
with cf.ThreadPoolExecutor(3) as ex:
    for fn, st in ex.map(get, arr):
        print(fn, st, flush=True)
