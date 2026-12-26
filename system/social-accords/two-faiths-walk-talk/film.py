"""python film.py [first last]  -> build/seg_<first>.mp4 : shots + titles behind the heads + captions + light leaks + gold ending"""
import sys,os,subprocess,cv2,numpy as np,glob; P=os.path.dirname(os.path.abspath(__file__)).replace("\\","/"); sys.path.insert(0,P)
from plan import *; from PIL import Image; cv2.setNumThreads(2); os.makedirs(P+"/build",exist_ok=True)
OUTRO=os.environ["OUTRO"]; END=2470; a0,z0=(int(x) for x in sys.argv[1:3]) if len(sys.argv)>2 else (0,END)
class Rd:
    def __init__(s,p,ss,vf="",w=1080,h=1920): s.w,s.h=w,h; s.p=subprocess.Popen(["ffmpeg","-v","error","-ss",f"{ss:.4f}","-i",p,"-an","-vf",vf+f"scale={w}:{h}:in_color_matrix=bt709","-f","rawvideo","-pix_fmt","bgr24","-"],stdout=subprocess.PIPE); s.l=None
    def rd(s):
        b=s.p.stdout.read(s.w*s.h*3)
        if len(b)==s.w*s.h*3: s.l=np.frombuffer(b,np.uint8).reshape(s.h,s.w,3)
        return s.l
def png(p):
    x=np.array(Image.open(p)); y,q=np.where(x[...,3]>0)
    if not len(y): return None
    s=(slice(y.min(),y.max()+1),slice(q.min(),q.max()+1)); x=x[s].astype(np.float32); return x[...,2::-1],x[...,3:]/255,y.min(),q.min()
def lay(f,L,dy=0,al=1.,keep=None):
    if L is None or al<=0: return
    c,a,y,x=L; y=y+int(round(dy)); h=min(len(c),f.shape[0]-y); R=f[y:y+h,x:x+c.shape[1]]; q=a[:h]*al
    if keep is not None: q=q*keep[y:y+h,x:x+c.shape[1],None]
    R[:]=(R*(1-q)+c[:h]*q+.5).astype(np.uint8)
C=lambda i:png(f"{P}/cap/c{i:03d}.png"); T={k:png(f"{P}/cap/{k}.png") for k in ("exhi","exlo","ram","wedo","days","n30","yom","youh")}
c,a,y,x=T["n30"]; yy=np.arange(len(c))+y; T["n30"]=(c,a*np.interp(yy,[430,600,840],[1,.80,0])[:,None,None].astype(np.float32),y,x)
EA=[155,140,118,88,66,48,37,22,11,7,3,0]; AL=[.12,.24,.38,.52,.64,.75,.83,.93,1,1,1,1]
def ani(L,f,s,o0,o1,keep,F):      # rise + fade in from frame s, fade out o0..o1
    if f<s or f>=o1: return
    k=min(f-s,11); lay(F,L,EA[k],AL[k]*(1 if f<o0 else 1-(f-o0+1)/(o1-o0+1)),keep)
sess=None
def heads(F):
    global sess
    if sess is None:
        import onnxruntime as o; so=o.SessionOptions(); so.intra_op_num_threads=3; sess=o.InferenceSession(os.path.expanduser("~/.cache/hyperframes/background-removal/models/u2net_human_seg.onnx"),so,providers=["CPUExecutionProvider"])
    c=F[640:1540,60:1020]; x=cv2.cvtColor(cv2.resize(c,(320,320),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2RGB).astype(np.float32); x=(x/x.max()-[.485,.456,.406])/[.229,.224,.225]; m=sess.run(None,{"input.1":x.transpose(2,0,1)[None].astype(np.float32)})[0][0,0]; m=(m-m.min())/(m.max()-m.min()+1e-6)
    m=cv2.resize(m,(960,900),interpolation=cv2.INTER_CUBIC); g=cv2.cvtColor(c,6).astype(np.float32)/255; m=np.clip(cv2.ximgproc.guidedFilter(g,m,10,1e-4),0,1) if hasattr(cv2,"ximgproc") else m; M=np.zeros((1920,1080),np.float32); M[640:1540,60:1020]=np.clip((m-.35)/.4,0,1); return 1-M
LK=[(1160,1192),(2401,2440)]
def leak(F,r):                   # the reel's own light, blurred to a pure glow, screened over our picture
    s=(54,96); b=cv2.GaussianBlur(cv2.resize(F,s,interpolation=cv2.INTER_AREA).astype(np.float32),(0,0),2.2); q=cv2.GaussianBlur(cv2.resize(r,s,interpolation=cv2.INTER_AREA).astype(np.float32),(0,0),2.2)
    G=np.clip((q-b)/np.maximum(255-b,6),0,1); G[G<.02]=0; G=cv2.resize(cv2.GaussianBlur(G,(0,0),1.5),(1080,1920),interpolation=cv2.INTER_CUBIC); return (F+(255-F)*np.clip(G,0,1)+.5).astype(np.uint8)
def run(a,z):
    out=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s","1080x1920","-r","30","-i","-","-vf","scale=out_color_matrix=bt709:out_range=tv,format=yuv420p","-c:v","libx264","-preset","veryfast","-crf","17","-g","60","-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709","-color_range","tv",f"{P}/build/seg_{a:04d}.mp4"],stdin=subprocess.PIPE)
    R=None; si=-1; ci=None; cap=None; ref=None
    for f in range(a,z):
        n=next((i for i in range(31) if E[i]<=f<E[i+1]),31)
        if n!=si: si=n; R=Rd(f"{P}/shots/{n+1:02d}.mp4",(f-E[n])/30) if n<31 else Rd(OUTRO,(f-E[31])/30,"fps=30,")
        F=R.rd().copy()
        if 5<=f<30: lay(F,T["exhi"])
        if 30<=f<54: lay(F,T["exlo"])
        if 371<=f<455:
            K=heads(F); ani(T["ram"],f,371,396,406,K,F); ani(T["wedo"],f,373,395,400,K,F); ani(T["n30"],f,397,420,425,K,F); ani(T["days"],f,401,420,425,K,F); ani(T["yom"],f,429,999,1000,K,F); ani(T["youh"],f,431,999,1000,K,F)
        i=len(CAP) if 5<=f<54 else max([k for k,x in enumerate(CAP) if x[0]<=f],default=None)
        if i is not None:
            if i!=ci:
                ci=i; q=C(i); cap=(q[0],q[1],q[2]+1040,q[3]) if q else None
            lay(F,cap)
        for u,v in LK:
            if u<=f<v:
                if ref is None or f==u: ref=Rd(REF,f/30)
                F=leak(F,ref.rd())
        out.stdin.write(F.tobytes())
    out.stdin.close(); out.wait(); print("frames",a,z,flush=True)
if __name__=="__main__": run(a0,z0)
