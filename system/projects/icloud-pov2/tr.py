# transcribe every med/*.mp4 with Groq whisper-large-v3 (verbose_json, word timestamps); cached in tr/
import os,glob,json,subprocess,sys,time
key=[l.split("=",1)[1].strip().strip('"') for l in open("../../.env") if l.startswith("GROQ_API_KEY=")][0]
for f in sorted(glob.glob("med/*.mp4")):
    n=os.path.basename(f)[:-4]; out=f"tr/{n}.json"
    if os.path.exists(out): continue
    a=f"tr/{n}.mp3"
    subprocess.run(["ffmpeg","-v","error","-y","-i",f,"-vn","-ac","1","-ar","16000","-b:a","48k",a])
    j={}
    lang=["-F","language=en"] if os.path.exists("force_en") else []
    for k in range(3):
        r=subprocess.run(["curl","-s","https://api.groq.com/openai/v1/audio/transcriptions","-H",f"Authorization: Bearer {key}",
            "-F","model=whisper-large-v3","-F","response_format=verbose_json","-F","timestamp_granularities[]=word","-F","timestamp_granularities[]=segment","-F",f"file=@{a}"]+lang,capture_output=True,text=True,encoding="utf-8",errors="replace")
        try:
            j=json.loads(r.stdout)
            if "text" in j: break
        except Exception: pass
        time.sleep(8)
    json.dump(j,open(out,"w",encoding="utf-8"),ensure_ascii=False); os.remove(a)
    print(n, j.get("language"), round(j.get("duration",0)), (j.get("text") or str(j)[:80])[:90].replace("\n"," "), flush=True)
