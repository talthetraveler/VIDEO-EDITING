"""python sound.py -> build/mix.wav : clean voices at the reel's own levels + our music in the reel's sections + light-flash sounds"""
import sys,os,subprocess,numpy as np,soundfile as sf; P=os.path.dirname(os.path.abspath(__file__)).replace("\\","/"); sys.path.insert(0,P)
from plan import *; from scipy.signal import butter,sosfilt
SR=48000; M=(os.environ.get("SA_MUSIC") or __import__("glob").glob("A:/CLAUDE WORK/The_Social_Accords/Montana_*_Family/Assets/music/")[0].replace("\\","/")); X="C:/Users/taldo/Downloads/videos to edit/skills/tal-video-editor/assets/sfx/"; T=2416/30; END=T+1.8; N=int(END*SR); os.makedirs(P+"/build",exist_ok=True)
OFF=dict(eval(open(P+"/offsets.json").read())) if os.path.exists(P+"/offsets.json") else {}
def rd(f,a=0,d=None): return np.frombuffer(subprocess.run(["ffmpeg","-v","error","-ss",f"{a:.4f}"]+(["-t",f"{d:.4f}"] if d else [])+["-i",f,"-ac","2","-ar",str(SR),"-f","f32le","-"],capture_output=True).stdout,np.float32).reshape(-1,2).copy()
rms=lambda x:float(np.sqrt((np.asarray(x,float)**2).mean())+1e-9); dB=lambda v:20*np.log10(v)
def ref(n): x,s=sf.read(P+f"/{n}_ref.wav",always_2d=True); return x if s==SR else rd(P+f"/{n}_ref.wav")
VR,BR=ref("voice"),ref("bed"); V=np.zeros((N,2)); f=int(.012*SR); log=[]
def loud(x):          # level of the talking only
    k=int(.05*SR); q=np.sqrt((x[:len(x)//k*k].reshape(-1,k,x.shape[1])**2).mean((1,2)))+1e-9; return float(np.sqrt((q[q>q.max()*.2]**2).mean()))
G=[]
for i,(k,s) in enumerate(SRC):
    a,b=E[i]/30,E[i+1]/30; s=s+OFF.get(i+1,0)/30; x,sr=sf.read(P+f"/snd/{k}.dn.wav"); assert sr==SR; rw=sf.read(P+f"/snd/{k}.wav")[0][:len(x)]; x=rw*(1. if i in (17,18) else .3)+x[:len(rw)]*(0. if i in (17,18) else .7); u=int(round(s*SR))-f; y=x[max(u,0):int(round(s*SR))+int((b-a)*SR)+f]; y=np.r_[np.zeros(max(-u,0)),y]
    g=np.clip(loud(VR[int(a*SR):int(b*SR)])/loud(y[:,None]),.4,6); g=10**(5/20) if i==17 else g; G.append(g); w=np.ones(len(y)); w[:2*f]=np.linspace(0,1,2*f); w[-2*f:]=np.linspace(1,0,2*f); o=int(a*SR)-f; y=y*w*g
    if o<0: y=y[-o:]; o=0
    V[o:o+len(y)]+=y[:N-o,None]
print("voice gains dB",[round(dB(g),1) for g in G])
B=np.zeros((N,2)); BD=[("mile_marker",0.0,7.47,32.6,.05,.4),("mile_marker",60.0,32.4,36.2,.2,.03),("purity",62.0,39.2,51.0,.8,1.2),("the_wisp_sings",128.0,50.6,END,1.2,2.0)]
for n,ip,a,b,fi,fo in BD:
    x=rd(M+n+".wav",ip,b-a); k=int(1.0*SR); c=np.arange(0,len(x),k); r=[]
    for j in c:           # follow the reel's own music level second by second
        t0=int(a*SR)+j; r.append(np.clip((rms(BR[t0:t0+k]) if t0+k<int(80*SR) else 10**(-33/20))/rms(x[max(0,j-k):j+2*k]),0,4))
    g=np.interp(np.arange(len(x)),c+k/2,np.convolve(np.pad(r,1,mode="edge"),[.25,.5,.25],"valid")); w=np.ones(len(x)); q=int(fi*SR); w[:q]=np.linspace(0,1,q); q=int(fo*SR); w[-q:]*=np.linspace(1,0,q); o=int(a*SR); x=(x*(g*w)[:,None])[:N-o]; B[o:o+len(x)]+=x; print(n,a,"-",b,"level",round(dB(rms(x)),1),"reel",round(dB(rms(BR[o:o+len(x)])),1))
S=np.zeros((N,2)); rng=np.random.default_rng(3)
def put(x,t,g):
    o=int(t*SR)
    if o<0: x=x[-o:]; o=0
    x=x[:N-o]; S[o:o+len(x)]+=x*g
def riser(d,tail):        # noise sweep + shimmer that climbs to a peak and falls away
    n=int((d+tail)*SR); t=np.arange(n)/SR; e=np.where(t<d,(t/d)**2.4,np.exp(-(t-d)/.32)); z=rng.standard_normal((n,2)); lo=sosfilt(butter(2,[250,1800],"bandpass",fs=SR,output="sos"),z,axis=0); hi=sosfilt(butter(2,[2500,9000],"bandpass",fs=SR,output="sos"),z,axis=0); u=np.clip(t/d,0,1)[:,None]
    sh=sum(np.sin(2*np.pi*q*t+p)*(1+.4*np.sin(2*np.pi*r*t)) for q,p,r in ((2900,0,5),(5020,1,7),(8010,2,6)))[:,None]*.05; x=(lo*(1-.6*u)+hi*.7*u+sh*u**2)*e[:,None]; return x/np.abs(x).max()
hit=rd(X+"impact-bass-1.mp3"); hit/=np.abs(hit).max(); spk=rd(X+"sparkle.mp3"); spk/=np.abs(spk).max(); wh=rd(X+"whoosh-cinematic.mp3"); wh/=np.abs(wh).max()
SW=sf.read(P+"/swell.wav")[0]; put(SW,0,1.); put(SW,39.13-1.86,.62); put(SW,80.5-1.86,.6)
def huh():               # the comic "huh" before "Screw them": a short low voice-like honk that slides up, made here, not copied
    d=.36; t=np.arange(int(d*SR))/SR; f0=np.interp(t,[0,.08,.2,d],[112,124,146,182]); ph=2*np.pi*np.cumsum(f0)/SR; F=[(620,130),(1150,200),(2500,350)]; x=0
    for h in range(1,28): x=x+np.sin(h*ph)*sum(np.exp(-((h*f0-c)/w)**2)*a for (c,w),a in zip(F,(1,.6,.25)))/h**.35
    x=x+sosfilt(butter(2,[900,5200],"bandpass",fs=SR,output="sos"),rng.standard_normal(len(t)))*.35; e=np.interp(t,[0,.05,.12,.24,d],[0,.7,1,.8,0]); x=x*e; return np.repeat((x/np.abs(x).max())[:,None],2,1)
put(huh(),36.28,.42)
for t in (12.4,13.3,14.27): put(spk,t,.035); put(wh,t-.25,.045)
for a,b in ((0,1.9),(37.6,39.1)): print("flash sound",a,"level",round(dB(rms((S+B)[int(a*SR):int(b*SR)])),1),"reel",round(dB(rms(BR[int(a*SR):int(b*SR)])),1))
mix=V+B+S; sf.write(P+"/build/raw.wav",mix.astype(np.float32),SR,subtype="FLOAT"); sf.write(P+"/build/voice.wav",V.astype(np.float32),SR,subtype="FLOAT")
import re
def lufs(f): return float(re.findall(r"I:\s+(-?[\d.]+) LUFS",subprocess.run(["ffmpeg","-hide_banner","-nostats","-i",f,"-af","ebur128","-f","null","-"],capture_output=True,text=True).stderr)[-1])
g=-14-lufs(P+"/build/raw.wav")
for _ in range(3):      # one steady gain (no pumping) + a limiter, until it reads -14
    subprocess.run(["ffmpeg","-v","error","-y","-i",P+"/build/raw.wav","-af",f"volume={g:.2f}dB,alimiter=limit=0.82:attack=3:release=60:level=false,afade=t=out:st={END-.6:.3f}:d=0.6","-ar","48000",P+"/build/mix.wav"],check=True); l=lufs(P+"/build/mix.wav"); print("gain",round(g,1),"loudness",l); g+=-14-l
    if abs(-14-l)<.3: break
