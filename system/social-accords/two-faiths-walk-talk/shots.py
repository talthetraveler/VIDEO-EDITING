"""python shots.py [first last]: every shot cut from our clips, framed like the reel, before colour. Finds the exact source frame by comparing with the reel."""
import sys,os,json,subprocess,cv2,numpy as np; P=os.path.dirname(os.path.abspath(__file__)).replace("\\","/"); sys.path.insert(0,P)
from plan import *; from concurrent.futures import ThreadPoolExecutor
cv2.setNumThreads(2); Z={int(k):v for k,v in json.load(open(P+"/zoom.json")).items()}; HDR="zscale=t=linear:npl=203,tonemap=hable,zscale=t=bt709:m=bt709:r=tv,format=yuv420p,"
def dec(p,t,n,vf,w,h):
    b=subprocess.run(["ffmpeg","-v","error","-ss",f"{max(0,t):.4f}","-i",p,"-an","-vf",vf+f"fps=30,scale={w}:{h}:flags=lanczos","-frames:v",str(n),"-f","rawvideo","-pix_fmt","bgr24","-"],capture_output=True).stdout; return np.frombuffer(b,np.uint8).reshape(-1,h,w,3)
def one(i):
    k,s=SRC[i]; n=E[i+1]-E[i]; hdr=k in "bhi"; w,h=(1080,1920) if hdr else (720,1280); PRE=3; st=s-PRE/30; lead=0
    if st<0: lead=round(-st*30); st=0
    X=dec(F+k+".mp4",st,n+2*PRE,("scale=1080:1920," if hdr else "")+(HDR if hdr else ""),w,h); z,cx,cy,r=Z[i+1]; a=np.radians(r); q=z*1080/w; R=q*np.array([[np.cos(a),-np.sin(a)],[np.sin(a),np.cos(a)]]); M=np.c_[R,np.array([540,960])-R@np.array([cx*w,cy*h])]
    T=dec(REF,E[i]/30+.001,min(n,150),"",270,480); g=lambda f:cv2.cvtColor(f,6).astype(np.float32)[np.r_[0:265,355:480]]; m=M*.25
    J=[j for j in np.linspace(2,min(n,150)-3,9).astype(int) if not(1160<E[i]+j<1186)]; V={j:g(T[j]) for j in J if j<len(T)}
    sc={}
    for d in range(-PRE,PRE+1):
        c=[np.corrcoef(g(cv2.warpAffine(X[j+PRE-lead+d],m,(270,480),flags=cv2.INTER_AREA)).ravel(),V[j].ravel())[0,1] for j in V if 0<=j+PRE-lead+d<len(X)]; sc[d]=float(np.mean(c)) if c else -1
    d=max(sc,key=sc.get); o=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s","1080x1920","-r","30","-i","-","-vf",f"lut3d=file='{(P+'/look'+({8:'9',30:'31'}.get(i,''))+'.cube').replace(':',chr(92)+':')}':interp=tetrahedral,unsharp=5:5:{.55 if not hdr else .35}:3:3:0,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p","-c:v","libx264","-preset","veryfast","-crf","14","-colorspace","bt709","-color_range","tv",P+f"/shots/{i+1:02d}.mp4"],stdin=subprocess.PIPE)
    for j in range(n): o.stdin.write(cv2.warpAffine(X[min(max(j+PRE-lead+d,0),len(X)-1)],M,(1080,1920),flags=cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_REPLICATE).tobytes())
    o.stdin.close(); o.wait(); return i+1,k,n,d,round(sc[d],3),"runner-up",round(max(v for e,v in sc.items() if e!=d),3)
a,z=(int(sys.argv[1]),int(sys.argv[2])) if len(sys.argv)>2 else (1,31)
with ThreadPoolExecutor(3) as p:
    for r in p.map(one,range(a-1,z)): print(*r,flush=True)
