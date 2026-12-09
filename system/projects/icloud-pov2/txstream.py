# txstream.py rows.json : transcribe iCloud clips straight from their signed URLs (audio only, nothing saved but the transcript)
import json, os, subprocess, sys, time, concurrent.futures as cf, urllib.request
HERE = os.path.dirname(os.path.abspath(__file__)); TR = os.path.join(HERE, "tr")
K = [l.split("=",1)[1].strip().strip('"') for l in open(os.path.join(HERE, "../../.env"), encoding="utf-8") if l.startswith("GROQ_API_KEY=")][0]
rows = json.load(open(sys.argv[1]))
seen = {}
for r in rows:                      # two iCloud assets can share a name (IMG_6298.mov + IMG_6298.MOV): give the second its own file
    st = r[0].rsplit(".", 1)[0]; seen[st] = seen.get(st, 0) + 1
    if seen[st] > 1: r[0] = f"{st}_{seen[st]}.{r[0].rsplit(chr(46), 1)[1]}"
def one(r):
    fn, date, dur, size, url = r; n = fn.rsplit(".",1)[0]; out = os.path.join(TR, n + ".json")
    if os.path.exists(out) and '"text"' in open(out, encoding="utf-8", errors="ignore").read(): return n, "have"
    mp3 = os.path.join(TR, n + ".mp3")
    p = subprocess.run(["ffmpeg","-v","error","-y","-i",url,"-vn","-ac","1","-ar","16000","-b:a","32k",mp3], capture_output=True, text=True)
    if p.returncode or not os.path.exists(mp3): return n, "AUDIO FAIL " + p.stderr[-120:].strip()
    for t in range(3):
        q = subprocess.run(["curl","-s","https://api.groq.com/openai/v1/audio/transcriptions","-H","Authorization: Bearer "+K,"-F","file=@"+mp3,
             "-F","model=whisper-large-v3","-F","response_format=verbose_json","-F","timestamp_granularities[]=segment","-F","timestamp_granularities[]=word"], capture_output=True, text=True)
        if '"text"' in q.stdout:
            j = json.loads(q.stdout); j["_date"] = date; open(out,"w",encoding="utf-8").write(json.dumps(j))
            try: os.remove(mp3)
            except OSError: pass
            return n, "ok"
        time.sleep(15)
    os.remove(mp3); return n, "GROQ FAIL " + q.stdout[:120]
with cf.ThreadPoolExecutor(4) as ex:
    for n, st in ex.map(one, rows): print(n, st, flush=True)
