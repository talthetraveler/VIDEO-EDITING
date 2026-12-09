# conv.py : convert every finished orig/* (HDR) to sdr/*.mp4 (SDR bt709 1080p), check duration, delete the original. Loops until orig/ is empty.
import os,glob,subprocess,time,json
sizes={a[0]:(a[3],a[2]) for f in glob.glob("b*.json")+["orig.json"] for a in json.load(open(f))}
def probe(f,k): return subprocess.run(["ffprobe","-v","error","-select_streams","v:0","-show_entries",f"stream={k}","-of","csv=p=0",f],capture_output=True,text=True).stdout.strip()
idle=0
while idle<40:
    sizes.update({a[0]:(a[3],a[2]) for f in glob.glob("b*.json") for a in json.load(open(f))})
    done=False
    for o in sorted(glob.glob("orig/*")):
        fn=os.path.basename(o); want=sizes.get(fn)
        if not want or os.path.getsize(o)!=want[0]: continue
        s="sdr/"+fn.rsplit(".",1)[0]+".mp4"; trc=probe(o,"color_transfer")
        tone="zscale=t=linear:npl=100,format=gbrpf32le,zscale=p=bt709,tonemap=tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,lut3d=file='C\:/Users/taldo/Downloads/videos to edit/system/assets-luts/iphone-hlg-hable-to-apple.cube':interp=tetrahedral," if trc in ("arib-std-b67","smpte2084") else ""
        vf=tone+"scale='if(gt(iw,ih),-2,1080)':'if(gt(iw,ih),1080,-2)':flags=lanczos,format=yuv420p,setparams=range=tv:colorspace=bt709:color_primaries=bt709:color_trc=bt709"
        r=subprocess.run(["ffmpeg","-v","error","-y","-i",o,"-vf",vf,"-c:v","libx264","-crf","16","-preset","medium","-color_range","tv","-c:a","aac","-b:a","192k","-movflags","+faststart",s],capture_output=True,text=True)
        d1=float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",s],capture_output=True,text=True).stdout or 0)
        if r.returncode or abs(d1-want[1])>1.5: print(fn,"FAIL",r.stderr[-100:],d1,flush=True); continue
        os.remove(o); print(fn,"ok",trc,os.path.getsize(s)//1000000,"MB",flush=True); done=True
    idle=0 if done else idle+1; time.sleep(15)
