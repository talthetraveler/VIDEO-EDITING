# Word-level transcripts with Groq whisper-large-v3.
#   python groq_tx.py <out_dir> <media...>    cached; key read from system/.env, never printed
import sys, os, json, subprocess, tempfile, time, requests
from concurrent.futures import ThreadPoolExecutor
KEY = next(l.split("=", 1)[1].strip().strip('"') for l in open(r"C:/Users/taldo/Downloads/videos to edit/system/.env", encoding="utf-8") if l.startswith("GROQ_API_KEY="))
out = sys.argv[1]; os.makedirs(out, exist_ok=True); CH = 600
def one(p):
    n = os.path.splitext(os.path.basename(p))[0]; jp = os.path.join(out, n + ".json")
    if os.path.exists(jp): return f"cached {n}"
    d = float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",p],capture_output=True,text=True).stdout or 0)
    S, W = [], []
    for k in range(int(d // CH) + 1):
        a = k * CH
        if d - a < .3: break
        fd, w = tempfile.mkstemp(suffix=".flac"); os.close(fd)
        r = subprocess.run(["ffmpeg","-v","error","-y","-ss",str(a),"-t",str(CH),"-i",p,"-map","0:a:0","-ac","1","-ar","16000","-af","loudnorm=I=-18:TP=-2","-ar","16000",w],capture_output=True,text=True)
        if r.returncode: os.remove(w); return f"NO AUDIO {n}: {r.stderr[-120:]}"
        for tr in range(5):
            with open(w,"rb") as fh:
                q = requests.post("https://api.groq.com/openai/v1/audio/transcriptions", headers={"Authorization":"Bearer "+KEY}, timeout=180,
                    files={"file":("a.flac",fh)}, data={"model":"whisper-large-v3","language":"en","response_format":"verbose_json","temperature":"0","timestamp_granularities[]":["word","segment"]})
            if q.status_code == 200: break
            time.sleep(8 * (tr + 1))
        os.remove(w)
        if q.status_code != 200: return f"FAILED {n}: {q.status_code}"
        j = q.json()
        S += [{"s":round(x["start"]+a,2),"e":round(x["end"]+a,2),"t":x["text"].strip(),"ns":round(x.get("no_speech_prob",0),2)} for x in j.get("segments") or []]
        W += [{"w":x["word"].strip(),"s":round(x["start"]+a,2),"e":round(x["end"]+a,2)} for x in j.get("words") or []]
    json.dump({"file":os.path.basename(p),"duration":d,"segments":S,"words":W}, open(jp,"w",encoding="utf-8"), ensure_ascii=False)
    with open(os.path.join(out,n+".txt"),"w",encoding="utf-8") as f:
        for x in S: f.write(f"[{x['s']:7.2f}-{x['e']:7.2f}] {x['t']}\n")
    return f"done {n} {d:.0f}s {len(W)} words"
with ThreadPoolExecutor(3) as ex:
    for r in ex.map(one, sys.argv[2:]): print(r, flush=True)
