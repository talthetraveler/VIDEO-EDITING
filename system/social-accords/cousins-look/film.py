"""python film.py <key> [first last] -> <project>/build/pic.mp4 (or seg.mp4): punch-in framing, the reel's colours, captions + Arabic, big words behind the head, light flashes, gold ending"""
import sys,os,subprocess,json,importlib,cv2,numpy as np; HERE=os.path.dirname(os.path.abspath(__file__)).replace("\\","/"); sys.path.insert(0,HERE)
from plan import plan,R as ROOT; from PIL import Image; cv2.setNumThreads(3)
key=sys.argv[1]; p=plan(key); sp=p["spec"]; OUTRO=os.environ.get("OUTRO") or open(HERE+"/outro.txt").read().strip(); TAIL=54; a0,z0=(int(x) for x in sys.argv[2:4]) if len(sys.argv)>3 else (0,p["end"]+TAIL); D=f"{HERE}/cap/{key}"; NEW=ROOT+sp["new"]; os.makedirs(NEW+"/build",exist_ok=True)
GAM={"Druze":1.06,"Neo":1.0,"Lebanese":1.06,"Pakistan":1.05,"Rabbi":1.16,"Religious":1.05,"Trumpet":.93,"Hava":.93,"Holocaust":1.02}[key]; GP={"0364":1.2,"0361":1.12} if key=="Holocaust" else {}
CUBE=f"lut3d=file='{(HERE+'/look.cube').replace(':',chr(92)+':')}':interp=tetrahedral"
HDR="zscale=tin=arib-std-b67:min=bt2020nc:pin=bt2020:rin=tv:t=linear:npl=120,format=gbrpf32le,zscale=p=bt709,tonemap=tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p,eq=saturation=1.0:gamma=0.97,"
def probe(f):
    st=json.loads(subprocess.run(["ffprobe","-v","error","-select_streams","v:0","-show_entries","stream=width,height,color_transfer:stream_side_data=rotation","-of","json",f],capture_output=True,text=True).stdout)["streams"][0]; w,h=st["width"],st["height"]
    if any(abs(int(d.get("rotation",0)))==90 for d in st.get("side_data_list",[])): w,h=h,w
    return w,h,"arib" in st.get("color_transfer","")
class Rd:
    def __init__(s,f,ss,vf,w,h): s.w,s.h=w,h; s.l=None; s.p=subprocess.Popen(["ffmpeg","-v","error","-ss",f"{max(0,ss):.3f}","-i",f,"-map","0:v:0","-vf",vf,"-f","rawvideo","-pix_fmt","bgr24","-"],stdout=subprocess.PIPE,stderr=subprocess.DEVNULL)
    def rd(s):
        b=s.p.stdout.read(s.w*s.h*3)
        if len(b)==s.w*s.h*3: s.l=np.frombuffer(b,np.uint8).reshape(s.h,s.w,3)
        return s.l
    def end(s): s.p.stdout.close(); s.p.kill()
def at(mv,t):
    for a,b in zip(mv,mv[1:]):
        if t<=b[0]: k=max(0,(t-a[0])/(b[0]-a[0])); k=k*k*(3-2*k) if len(mv)>2 else k+.5*(k*k*(3-2*k)-k); return [a[j]+(b[j]-a[j])*k for j in(1,2,3)]
    return mv[-1][1:]
_c={}
def png(k):
    if k not in _c:
        x=np.array(Image.open(f"{D}/{k}.png")); y,q=np.where(x[...,3]>0); s=(slice(y.min(),y.max()+1),slice(q.min(),q.max()+1)); x=x[s].astype(np.float32); _c[k]=(x[...,2::-1],x[...,3:]/255,int(y.min()),int(q.min()))
    return _c[k]
def lay(f,L,dy=0,al=1.,keep=None):
    c,a,y,x=L; y=y+int(round(dy)); u=max(0,-y); h=min(len(c),f.shape[0]-y)
    if h<=u or al<=0: return
    T=f[y+u:y+h,x:x+c.shape[1]]; q=a[u:h]*al
    if keep is not None: q=q*keep[y+u:y+h,x:x+c.shape[1],None]
    T[:]=(T*(1-q)+c[u:h]*q+.5).astype(np.uint8)
EA=[155,140,118,88,66,48,37,22,11,7,3,0]; AL=[.12,.24,.38,.52,.64,.75,.83,.93,1,1,1,1]; import threading; LOCK=threading.Lock(); LAST=[]; sess=None; FD=cv2.FaceDetectorYN.create("A:/tools/repos/ghost-editor/library/models/face_detection_yunet_2023mar.onnx","",(360,640),.6,.3,50)
def person(F):
    """1 where there is no person, 0 on the person"""
    global sess
    if sess is None:
        import onnxruntime as o; so=o.SessionOptions(); so.intra_op_num_threads=3; sess=o.InferenceSession(os.path.expanduser("~/.cache/hyperframes/background-removal/models/u2net_human_seg.onnx"),so,providers=["CPUExecutionProvider"])
    c=F[180:1380]; x=cv2.cvtColor(cv2.resize(c,(320,320),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2RGB).astype(np.float32); x=(x/x.max()-[.485,.456,.406])/[.229,.224,.225]; m=sess.run(None,{"input.1":x.transpose(2,0,1)[None].astype(np.float32)})[0][0,0]; m=(m-m.min())/(m.max()-m.min()+1e-6)
    m=cv2.resize(m,(1080,1200),interpolation=cv2.INTER_CUBIC); g=cv2.cvtColor(c,6).astype(np.float32)/255
    if hasattr(cv2,"ximgproc"): m=cv2.ximgproc.guidedFilter(g,m,10,1e-4)
    M=np.zeros((1920,1080),np.float32); M[180:1380]=np.clip((m-.35)/.4,0,1)
    with LOCK: _,q=FD.detect(cv2.resize(F,(360,640),interpolation=cv2.INTER_AREA))
    hw,hh={"Rabbi":(1.75,.95),"Druze":(1.0,1.0),"Trumpet":(.72,.42),"Hava":(1.0,.7)}.get(key,(.9,.6))
    if q is None or not any(float(a[3])*3>=120 for a in q):       # a whip or a turn away: keep the last known head area, never chop the letters
        M*=LAST[0] if LAST else np.r_[np.zeros((900,1080),np.float32),np.ones((1020,1080),np.float32)]
    else:            # above the chin only heads count as "in front": poles and flags stay behind the letters
        A=np.zeros_like(M); low=0
        for a in q:
            x,y,w,h=(float(v)*3 for v in a[:4])
            if h<120: continue
            cx=x+w/2; low=max(low,y+h); A[int(max(0,y-hh*h)):,int(max(0,cx-hw*w)):int(min(1080,cx+hw*w))]=1
        A[int(low):]=1; A=cv2.GaussianBlur(A,(0,0),4); LAST[:]=[A]; M*=A
    return 1-M
LK=np.load(HERE+"/leak.npz"); LEAK=[(p["leak"]-int(LK["mid_cut"]),LK["mid"])]+[(p["end"]-int(LK["end_cut"]),LK["end"])]
def glow(F,G): G=cv2.resize(G.astype(np.float32),(1080,1920),interpolation=cv2.INTER_CUBIC); return (F+(255-F)*np.clip(G,0,1)+.5).astype(np.uint8)
fxm=None
if key=="Holocaust":
    sys.path.insert(0,p["E"]); import fx as fxm; fxm.YC=1450; sys.path.pop(0)
class Shot:
    def __init__(s,sh,skip):
        x=sh["x"]; s.sh=sh; s.k=skip; s.mz=bool(getattr(p["m"],"HIDE",{}).get(sh["id"])) or bool(getattr(p["m"],"SIGN",{}).get(sh["id"])); s.mv=x[6] or [[0,1,.5,.5],[9,1,.5,.5]]; f,off=p["m"].src(x[1]); ss=x[2]-off
        if s.mz: f=f"{p['E']}/mezz/{x[0]}.mp4"; ss=0; s.mv=[[0,1,.5,.5],[9,1,.5,.5]]
        w,h,hdr=probe(f); mzm=max(m[1] for m in s.mv)*max(q[2] for q in sh["pieces"]); tw=min(w,int(np.ceil(1080*min(mzm,2)/2)*2)) if w>1080 else w; th=int(round(tw*h/w/2)*2); s.w,s.h=tw,th
        vf=f"fps=30,scale={tw}:{th}:flags=area,"+(HDR if hdr else "")+("null" if sp.get("nograde") else f"eq=gamma={GP.get(str(x[1])[:4],GAM)},"+CUBE)+(",unsharp=7:7:.55:5:5:0" if tw>800 else ",unsharp=5:5:.5:3:3:0"); s.r=Rd(f,ss+skip/30,vf,tw,th)
    def rd(s):
        I=s.r.rd(); t=s.k/30; z,cx,cy=at(s.mv,t); W,H=s.w,s.h; cw=min(W,H*9/16)/z; ch=cw*16/9; l=min(max(cx*W-cw/2,0),W-cw); u=min(max(cy*H-ch/2,0),H-ch)
        q=next((q for q in s.sh["pieces"] if q[0]<=s.k<q[1]),s.sh["pieces"][-1]); s.k+=1; w=cw/q[2]; l,u=l+cw*q[3]-w/2,u+ch*q[4]-w*16/9/2; k=w/1080
        F=cv2.warpAffine(I,np.array([[k,0,l+(k-1)/2],[0,k,u+(k-1)/2]]),(1080,1920),flags=(cv2.INTER_CUBIC if k<1 else cv2.INTER_LINEAR)|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE)
        if fxm and s.sh["x"][7].get("fx"): F=fxm.flags(F,t)
        return F.copy()
    def end(s): s.r.end()
def run(a,z):
    out=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s","1080x1920","-r","30","-i","-","-vf","scale=out_color_matrix=bt709:out_range=tv,format=yuv420p","-c:v","libx264","-preset","veryfast","-crf","18","-g","60","-threads","4","-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709","-color_range","tv",f"{NEW}/build/"+("pic.mp4" if len(sys.argv)<4 else "seg.mp4")],stdin=subprocess.PIPE)
    cur=None; R=None; info={}
    for f in range(a,z):
        i=next((j for j,s in enumerate(p["shots"]) if s["f0"]<=f<s["f0"]+s["n"]),"out")
        if i!=cur:
            if R: R.end()
            cur=i; R=Rd(OUTRO,(f-p["end"])/30,"fps=30,scale=1080:1920",1080,1920) if i=="out" else Shot(p["shots"][i],f-p["shots"][i]["f0"])
        F=R.rd(); F=F.copy() if i=="out" else F
        for n,(s,e,small,big,_) in enumerate(p["big"]):
            if s<=f<e:
                K=person(F)
                if n not in info:        # baseline: the head rises into the lower part of the letters
                    c,al,y,x=png(f"b{n}"); ink=np.where(al[...,0].max(1)>.9)[0]; cap=360-(y+ink.min()); cols=(K[:,300:780]<.5).mean(1)>.10; top=int(np.argmax(cols)) if cols.any() else 700; fl=250+cap+(120 if small else 0); info[n]=(int(np.clip(top+.15*cap,fl,900)),cap); print(key,"big",big,"cap",cap,"head top",top,"baseline",info[n][0],flush=True)
                bl,cap=info[n]; k=min(f-s,11); o=1 if f<e-5 else (e-f)/6; lay(F,png(f"b{n}"),bl-360+EA[k],AL[k]*o,K)
                if small: k2=min(max(f-s-2,0),11); lay(F,png(f"s{n}"),bl-cap-34-120+EA[k2],AL[k2]*o,K)
        for n,(s,e,t,d) in enumerate(p["caps"]):
            if s<=f<e: lay(F,png(f"e{n:03d}"),1219-120+d)
        for n,(s,e,t,d) in enumerate(p["ar"]):
            if s<=f<e: lay(F,png(f"a{n:03d}"),1351-90+d)
        for s,G in LEAK:
            if s<=f<s+len(G): F=glow(F,G[f-s])
        out.stdin.write(F.tobytes())
    out.stdin.close(); out.wait(); print(key,"frames",a,z,"done",flush=True)
if __name__=="__main__": run(a0,z0)
