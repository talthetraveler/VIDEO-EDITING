import sys,os,json,subprocess,cv2,numpy as np; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lines import load
for n in sys.argv[1:]:
    E,m,W=load(n); L=[];mv=[]
    for x in m.X:
        c=cv2.VideoCapture(f"{E}/mezz/{x[0]}.mp4"); N=int(c.get(7)); c.set(1,N//2); ok,f=c.read(); g=cv2.cvtColor(cv2.resize(f,(108,192)),6); L.append(int(g.mean())); 
        z=[p[1] for p in x[6]] if x[6] else [1]; mv.append(f"{x[0]}:{min(z):.2f}-{max(z):.2f}")
        w=f"{E}/mezz/{x[0]}.wav"
    a=subprocess.run(["ffprobe","-v","error","-show_entries","stream=sample_rate,channels,duration","-of","csv=p=0",w],capture_output=True,text=True).stdout.strip()
    print(n,"mean",L,"wav",a,"dur",round(sum(x[3] for x in m.X),1)); print("  zoom"," ".join(mv))
