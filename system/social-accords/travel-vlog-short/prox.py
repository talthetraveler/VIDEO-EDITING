"""python prox.py <a> <of> : 540-wide preview of every clip that has a transcript (graphics card decodes and shrinks)"""
import sys,os,json,glob,subprocess,time; S=os.environ.get("VLOG_FOOTAGE","A:/NEW CAMERA FOOTAGE/SHOOT/"); P=os.environ.get("VLOG_WORK","./"); a,of=int(sys.argv[1]),int(sys.argv[2]); WANT=144; bad=set()
while True:
    T=sorted(glob.glob(P+"txt/*.json")); todo=[]
    for n,t in enumerate(T):
        k=os.path.basename(t)[:-5]
        if n%of==a and not os.path.exists(P+f"prox/{k}.mp4") and k not in bad: todo.append(k)
    if not todo:
        if len(T)>=WANT: break
        time.sleep(8); continue
    k=todo[0]; J=json.load(open(P+f"txt/{k}.json",encoding="utf8"))
    if "bad" in J: bad.add(k); continue
    i=J["info"]; f=S+f"DJI_{k}_D.MP4"; W,H=(i["h"],i["w"]) if i["rot"]%180 else (i["w"],i["h"]); z=540/min(W,H); w,h=int(W*z/2)*2,int(H*z/2)*2; o=P+f"prox/{k}.tmp.mp4"
    r=subprocess.run(["ffmpeg","-v","error","-y","-hwaccel","cuda","-hwaccel_output_format","cuda","-i",f,"-map","0:v:0","-map","0:a:0?","-vf",f"scale_cuda={w}:{h}:format=yuv420p,hwdownload,format=yuv420p,fps=30","-c:v","libx264","-preset","ultrafast","-crf","25","-threads","2","-c:a","aac","-b:a","128k",o],capture_output=True,text=True)
    if r.returncode: bad.add(k); print(k,"FAILED",r.stderr[-200:],flush=True); continue
    os.replace(o,P+f"prox/{k}.mp4"); print(k,flush=True)
print("PREVIEWS DONE",a,"failed",sorted(bad))
