# download each iCloud ORIGINAL (HDR HEVC), convert to SDR H.264 1080p (tone-mapped), check, delete the HDR file.
import json,os,subprocess,urllib.request,concurrent.futures as cf
arr=json.load(open("orig.json"))
def probe(f,k): return subprocess.run(["ffprobe","-v","error","-select_streams","v:0","-show_entries",f"stream={k}","-of","csv=p=0",f],capture_output=True,text=True).stdout.strip()
def one(x):
    fn,date,dur,size,url=x; base=fn.rsplit(".",1)[0]; o=f"orig/{fn}"; s=f"sdr/{base}.mp4"
    if os.path.exists(s) and os.path.getsize(s)>0: return fn,"have"
    if not (os.path.exists(o) and os.path.getsize(o)==size):
        try: urllib.request.urlretrieve(url,o)
        except Exception as e: return fn,"DL-ERR "+str(e)[:60]
        if os.path.getsize(o)!=size: return fn,f"SIZE {os.path.getsize(o)} vs {size}"
    trc=probe(o,"color_transfer")
    tone="zscale=t=linear:npl=100,format=gbrpf32le,zscale=p=bt709,tonemap=tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv," if trc in ("arib-std-b67","smpte2084") else ""
    vf=tone+"scale='if(gt(iw,ih),-2,1080)':'if(gt(iw,ih),1080,-2)':flags=lanczos,format=yuv420p,setparams=range=tv:colorspace=bt709:color_primaries=bt709:color_trc=bt709"
    r=subprocess.run(["ffmpeg","-v","error","-y","-i",o,"-vf",vf,"-c:v","libx264","-crf","16","-preset","medium","-color_range","tv","-c:a","aac","-b:a","192k","-movflags","+faststart",s],capture_output=True,text=True)
    if r.returncode or not os.path.exists(s): return fn,"FFMPEG "+r.stderr[-120:]
    d1=float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",s],capture_output=True,text=True).stdout or 0)
    if abs(d1-dur)>1.5: return fn,f"DUR {d1} vs {dur}"
    os.remove(o); return fn,f"ok {trc or 'sdr-source'} -> {os.path.getsize(s)//1000000}MB"
with cf.ThreadPoolExecutor(2) as ex:
    for fn,st in ex.map(one,arr): print(fn,st,flush=True)
