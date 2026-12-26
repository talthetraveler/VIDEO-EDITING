"""python compare.py out.jpg t1 t2 ...  : reel (left) next to ours (right)"""
import sys,subprocess,numpy as np,cv2,os; from concurrent.futures import ThreadPoolExecutor as TP; P=os.path.dirname(os.path.abspath(__file__)).replace("\\","/"); sys.path.insert(0,P); from plan import REF
O=P+"/../Muslim_From_Jaffa_V3_REVIEW.mp4"
def fr(a):
    f,t=a; b=subprocess.run(["ffmpeg","-v","error","-ss",f"{t:.3f}","-i",f,"-frames:v","1","-vf","scale=270:480","-f","rawvideo","-pix_fmt","bgr24","-"],capture_output=True).stdout; return np.frombuffer(b,np.uint8).reshape(480,270,3).copy()
T=[float(x) for x in sys.argv[2:]]
with TP(3) as p: F=list(p.map(fr,[(f,t) for t in T for f in (REF,O)]))
C=[]
for i,t in enumerate(T): x=np.hstack(F[2*i:2*i+2]); cv2.putText(x,f"{t:.2f}",(6,18),0,.55,(0,255,0),2); C.append(np.hstack([x,np.zeros((480,8,3),np.uint8)]))
k=4; C+=[np.zeros_like(C[0])]*(-len(C)%k); cv2.imwrite(sys.argv[1],np.vstack([np.hstack(C[i:i+k]) for i in range(0,len(C),k)]),[1,88])
