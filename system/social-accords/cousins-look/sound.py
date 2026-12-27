"""python sound.py <key> -> <project>/build/mix.wav : cleaned voices (70% clean + 30% raw), every line at the same level, music in sections like the reel, swell before each flash, -14 LUFS"""
import sys,os,subprocess,re,numpy as np,soundfile as sf; HERE=os.path.dirname(os.path.abspath(__file__)).replace("\\","/"); sys.path.insert(0,HERE)
from plan import plan,R as ROOT
SYS="C:/Users/taldo/Downloads/videos to edit/"; MUS=(os.environ.get("SA_MUSIC") or __import__("glob").glob("A:/CLAUDE WORK/The_Social_Accords/Montana_*_Family/Assets/music/")[0].replace("\\","/")); X=SYS+"skills/tal-video-editor/assets/sfx/"; SR=48000; key=sys.argv[1]; p=plan(key); sp=p["spec"]; m=p["m"]; B_=ROOT+sp["new"]+"/build"; SN=HERE+"/snd/"+key; os.makedirs(B_,exist_ok=True); os.makedirs(SN,exist_ok=True)
T=p["end"]/30; END=T+1.8; N=int(END*SR); rms=lambda x:float(np.sqrt((np.asarray(x,float)**2).mean())+1e-9); dB=lambda v:20*np.log10(max(v,1e-9))
def rd(f,a=0,d=None,ch=2): return np.frombuffer(subprocess.run(["ffmpeg","-v","error","-ss",f"{a:.4f}"]+(["-t",f"{d:.4f}"] if d else [])+["-i",f,"-ac",str(ch),"-ar",str(SR),"-f","f32le","-"],capture_output=True).stdout,np.float32).reshape(-1,ch).copy()
JO={x[0]:x[7]["join"] for x in m.X if "join" in x[7]}
RAW={}; PAD=1.2; JOBS=[]
def raw(f):               # always read from the start of the file (jumping into cut .mov pieces moves the sound)
    if f not in RAW: RAW[f]=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f,"-map","0:a:0","-ac","1","-af",f"aresample={SR}:async=1:first_pts=0","-f","f32le","-"],capture_output=True).stdout,np.float32)
    return RAW[f]
def span(s):
    """(source key, seconds inside its file) of one shot's sound"""
    x=s["x"]; src=x; ain=x[5]
    if s["id"] in JO: src=next(q for q in m.X if q[0]==JO[s["id"]]); r0=[q for q in p["shots"] if q["id"]==JO[s["id"]]][0]; ain=src[5]+(s["f0"]-r0["f0"])/30
    if not src[4]: return None
    f,off=m.src(src[4]); return f,ain-off
for s in p["shots"]:      # only what the film uses goes through the voice cleaner, 1.2 s extra on both sides
    q=span(s)
    if not q: continue
    d=s["n"]/30; tag=f"{SN}/{s['id']}_{q[1]:.2f}_{d:.2f}"; s["wav"]=tag
    if not os.path.exists(tag+".dn.wav"):
        y=raw(q[0]); u=int(round((q[1]-PAD)*SR)); n=int(round((d+2*PAD)*SR)); z=np.zeros(n,np.float32); g=y[max(0,u):max(0,u+n)]; z[max(0,-u):max(0,-u)+len(g)]=g; sf.write(tag+".wav",z,SR,subtype="PCM_16"); JOBS+=[tag+".wav",tag+".dn.wav","14"]
if JOBS: subprocess.run([SYS+"system/tools/venv-dpdfnet/Scripts/python.exe",SYS+"system/scripts/dpdfnet-clean.py"]+JOBS,check=True,capture_output=True)
if "--clean" in sys.argv: print(key,"voices cleaned",len(JOBS)//3); raise SystemExit(0)
V=np.zeros(N); fd=int(.012*SR); LOUD=10**(-16/20); GL=[]; busy=[]
def loud(x):
    k=int(.05*SR); x=x[:len(x)//k*k]
    if not len(x): return 1e-4
    q=np.sqrt((x.reshape(-1,k)**2).mean(1))+1e-9; return float(np.sqrt((q[q>q.max()*.25]**2).mean()))
for s in p["shots"]:
    x=s["x"]; i=s["id"]; a=s["f0"]/30; d=s["n"]/30
    if "wav" not in s: continue
    r=sf.read(s["wav"]+".wav")[0]; c=sf.read(s["wav"]+".dn.wav")[0]; n=min(len(r),len(c)); r,c=r[:n],c[:n]; nat=i in sp.get("natural",()); y=r if nat or not s["sent"] else .3*r+.7*c; u=int(PAD*SR)-fd; n=int(round(d*SR))+2*fd; z=y[u:u+n].copy()
    if nat: g=np.full(n,10**(-19/20)/rms(z))
    elif not s["sent"]: g=np.full(n,min(3,10**(-31/20)/rms(z)))
    else:
        K=[0.]; L=[]
        for h,e in enumerate(s["sent"]):
            t0,t1=e["chunks"][0][1],e["chunks"][-1][2]; b0,b1=int(t0*SR)+fd,int(t1*SR)+fd; L.append(LOUD/max(loud(z[b0:b1]),1e-4)); busy.append((a+t0-.1,a+t1+.15))
            if h: K.append((s["sent"][h-1]["chunks"][-1][2]+t0)/2)
        L=np.clip(L,.35,5.6); GL+=[(i,round(dB(v))) for v in L]; tt=np.arange(n)/SR-.012; xs,ys=[],[]
        for h,v in enumerate(L): xs+=[K[h]+.03,(K[h+1] if h+1<len(L) else d+1)-.03]; ys+=[v,v]
        g=np.interp(tt,xs,ys)
    w=np.ones(n); w[:2*fd]=np.linspace(0,1,2*fd); w[-2*fd:]=np.linspace(1,0,2*fd); z=z*g*w; o=int(round(a*SR))-fd
    if o<0: z=z[-o:]; o=0
    z=z[:N-o]; V[o:o+len(z)]+=z
print(key,"line gains dB from",min(v for _,v in GL),"to",max(v for _,v in GL),"| strongest lifts",sorted(GL,key=lambda q:-q[1])[:4])
# ---- music: steady level under talk, up where nobody talks, away on the heavy line
M=np.zeros((N,2)); at=p["at"]
for n,(f,ip,a,z,db) in enumerate(sp["music"]):
    last=not z; a=at[a]/30-(.5 if n else 0); a=max(a,0); z=(at[z]/30+.7) if z else END; d=z-a; fn=MUS+f+".wav"
    if f=="to_build_a_home":
        one=rd(fn,2.8,20.85); h=int(.5*SR); r=np.linspace(0,1,h)[:,None]; one[-h:]*=1-r; x=np.zeros((int((d+22)*SR),2)); o=0
        while o<d*SR: w=one.copy(); w[:h]*=(r if o else 1); x[o:o+len(w)]+=w; o+=len(one)-h
        x=x[:int(d*SR)]
    else: x=rd(fn,ip,d).astype(float)
    if len(x)<(d-.3)*SR: raise SystemExit(f"{key}: {f} from {ip} is too short: {len(x)/SR:.1f} of {d:.1f}s")
    k=SR; e=np.array([rms(x[max(0,j-k):j+2*k]) for j in range(0,len(x),k)]); g=np.clip(10**(-29/20)/e,0,6); x*=np.interp(np.arange(len(x)),np.arange(len(e))*k+k/2,g)[:,None]*10**(db/20)
    q=int((.8 if n else 1.2)*SR); x[:q]*=np.linspace(0,1,q)[:,None]; q=int((1.6 if last else .9)*SR); x[-q:]*=np.linspace(1,0,q)[:,None]; o=int(a*SR); x=x[:N-o]; M[o:o+len(x)]+=x
tg=np.arange(0,END,.02); env=np.full(len(tg),6.5)
for a,b in busy: env[(tg>=a)&(tg<=b)]=0
for a,b in p["quiet"]: env[(tg>=a)&(tg<=b)]=-15
win=np.hanning(33); win/=win.sum(); env=np.convolve(np.pad(env,16,"edge"),win,"valid"); M*=10**(np.interp(np.arange(N)/SR,tg,env)/20)[:,None]
F=np.zeros((N,2))
def put(x,t,g):
    o=int(t*SR); x=x[-o:] if o<0 else x; o=max(o,0); x=x[:N-o]; F[o:o+len(x)]+=x*g
sw=sf.read(HERE+"/swell.wav",always_2d=True)[0]; put(sw,p["leak"]/30-1.86,.55); put(sw,T-1.86,.5)
nz=lambda f:(lambda x:x/np.abs(x).max())(rd(X+f)); spk,wh=nz("sparkle.mp3"),nz("whoosh-cinematic.mp3")
for a,*_ in p["big"]: put(spk,a/30,.035); put(wh,a/30-.25,.045)
mix=V[:,None]+M+F; sf.write(B_+"/raw.wav",mix.astype(np.float32),SR,subtype="FLOAT")
sp_=[(a,b) for a,b in busy if (b-a)>.8]; print("voice",round(np.median([dB(rms(V[int(a*SR):int(b*SR)])) for a,b in sp_]),1),"music under it",round(np.median([dB(rms(M[int(a*SR):int(b*SR)])) for a,b in sp_]),1))
lufs=lambda f:float(re.findall(r"I:\s+(-?[\d.]+) LUFS",subprocess.run(["ffmpeg","-hide_banner","-nostats","-i",f,"-af","ebur128","-f","null","-"],capture_output=True,text=True).stderr)[-1]); g=-14-lufs(B_+"/raw.wav")
for _ in range(4):
    subprocess.run(["ffmpeg","-v","error","-y","-i",B_+"/raw.wav","-af",f"volume={g:.2f}dB,alimiter=limit=0.82:attack=3:release=60:level=false,afade=t=out:st={END-.6:.3f}:d=0.6","-ar","48000",B_+"/mix.wav"],check=True); l=lufs(B_+"/mix.wav")
    if abs(-14-l)<.3: break
    g+=-14-l
print(key,"loudness",l)
