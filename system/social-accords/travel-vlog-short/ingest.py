"""python ingest.py : watches the download folder; per finished clip makes a 540-wide preview (GPU), a transcript with word times (Groq) and frames every few seconds. Safe to run again."""
import sys,os,json,subprocess,uuid,urllib.request,time,glob; sys.stdout.reconfigure(encoding="utf8")
S=os.environ.get("VLOG_FOOTAGE","A:/NEW CAMERA FOOTAGE/SHOOT/"); P=os.environ.get("VLOG_WORK","./"); WANT=int(sys.argv[1]) if len(sys.argv)>1 else 144
kk=[l.split("=",1)[1].strip().strip('"') for l in open("C:/Users/taldo/Downloads/videos to edit/system/.env",encoding="utf8") if l.startswith("GROQ_API_KEY")][0]
for d in ("prox","txt","aud"): os.makedirs(P+d,exist_ok=True)
def groq(mp3):
    u=uuid.uuid4().hex; F=[("model","whisper-large-v3"),("response_format","verbose_json"),("timestamp_granularities[]","word"),("timestamp_granularities[]","segment")]
    B=b"".join([f'--{u}\r\nContent-Disposition: form-data; name="{q}"\r\n\r\n{v}\r\n'.encode() for q,v in F])+f'--{u}\r\nContent-Disposition: form-data; name="file"; filename="a.mp3"\r\nContent-Type: audio/mpeg\r\n\r\n'.encode()+open(mp3,"rb").read()+f"\r\n--{u}--\r\n".encode()
    for n in range(8):
        try: return json.load(urllib.request.urlopen(urllib.request.Request("https://api.groq.com/openai/v1/audio/transcriptions",B,{"Authorization":"Bearer "+kk,"Content-Type":"multipart/form-data; boundary="+u,"User-Agent":"curl/8"}),timeout=120))
        except urllib.error.HTTPError as e:
            if e.code not in(429,500,502,503): raise
            time.sleep(min(90,float(e.headers.get("retry-after") or 12)+1))
    raise SystemExit("groq limit")
while True:
    L=sorted(glob.glob(S+"*.MP4")); todo=[f for f in L if not os.path.exists(P+"txt/"+os.path.basename(f)[4:-6]+".json")]
    if not todo:
        if len(L)>=WANT: break
        time.sleep(15); continue
    for f in todo:
        k=os.path.basename(f)[4:-6]; t=time.time()
        try:
            j=json.loads(subprocess.run(["ffprobe","-v","error","-show_streams","-show_format","-of","json",f],capture_output=True,text=True).stdout); v=next((s for s in j.get("streams",[]) if s["codec_type"]=="video"),None)
            if not v: json.dump({"bad":1},open(P+f"txt/{k}.json","w")); print(k,"NO VIDEO"); continue
            rot=next((int(d["rotation"]) for d in v.get("side_data_list",[]) if "rotation" in d),0); w,h=v["width"],v["height"]; 
            if rot%180: w,h=h,w
            dur=float(j["format"]["duration"]); info=dict(w=w,h=h,rot=rot,dur=dur,codec=v["codec_name"],pix=v.get("pix_fmt"),trc=v.get("color_transfer"),fps=v["r_frame_rate"],aud=sum(s["codec_type"]=="audio" for s in j["streams"]))
            r={"text":"","segments":[],"words":[],"language":""}
            W,H=(h,w) if rot%180 else (w,h); z=540/min(W,H); pw,ph=int(W*z/2)*2,int(H*z/2)*2; o=P+f"prox/{k}.mp4"; m=P+f"aud/{k}.mp3"; A=info["aud"] and dur>1
            if not os.path.exists(o) or (A and not os.path.exists(m)):
                c=["ffmpeg","-v","error","-y","-hwaccel","cuda","-hwaccel_output_format","cuda","-i",f,"-map","0:v:0","-map","0:a:0?","-vf",f"scale_cuda={pw}:{ph}:format=yuv420p,hwdownload,format=yuv420p,fps=30","-c:v","libx264","-preset","ultrafast","-crf","25","-threads","3","-c:a","aac","-b:a","128k",o+".tmp.mp4"]+(["-map","0:a:0","-vn","-ac","1","-ar","16000","-b:a","48k",m+".tmp.mp3"] if A else [])
                subprocess.run(c,check=True); os.replace(o+".tmp.mp4",o); A and os.replace(m+".tmp.mp3",m)
            if A: r=groq(m)
            json.dump(dict(info=info,lang=r.get("language"),seg=[[s["start"],s["end"],s["text"].strip(),round(s.get("no_speech_prob",0),2)] for s in r.get("segments") or []],words=[[q["word"].strip(),q["start"],q["end"]] for q in r.get("words") or []]),open(P+f"txt/{k}.json","w",encoding="utf8"),ensure_ascii=False)
            print(k,f"{w}x{h}",info["fps"],info["codec"],info["pix"],info["trc"],f"{dur:.0f}s",r.get("language"),len(r.get("words") or []),"words",f"{time.time()-t:.0f}s",flush=True)
        except Exception as e: print(k,"ERROR",type(e).__name__,str(e)[:160],flush=True); time.sleep(3); os.path.exists(f) and time.time()-t<4 and time.sleep(10)
print("ALL DONE",len(L))
