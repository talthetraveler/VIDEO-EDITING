"""python declick.py <in.mp4> <out.mp4> t1 t2 ..: rebuilds only the few ms around each click from the sound on both sides (LPC style), picture copied"""
import sys,subprocess,numpy as np
from scipy.linalg import solve_toeplitz
f,o=sys.argv[1:3]; T=[float(t) for t in sys.argv[3:]]; SR=48000
x=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f,"-vn","-ac","2","-ar",str(SR),"-f","f32le","-"],capture_output=True,check=True).stdout,np.float32).reshape(-1,2).astype(float).copy()
def fill(s,a,b,p=64):
    c=np.r_[s[a-2400:a],s[b:b+2400]]; c=c-c.mean(); r=np.correlate(c,c,"full")[len(c)-1:len(c)+p]; r[0]*=1.0005
    h=np.r_[-solve_toeplitz(r[:p],r[1:p+1]),]; g=np.r_[1,h]; n=b-a; M=np.zeros((n+p,n+2*p))
    for i in range(n+p): M[i,i:i+p+1]=g[::-1]
    y=s[a-p:b+p].copy(); u=np.arange(p,p+n); k=np.r_[0:p,p+n:n+2*p]
    y[u]=np.linalg.lstsq(M[:,u],-M[:,k]@y[k],rcond=None)[0]; return y[p:p+n]
for t in T:
    m=x.mean(1); i=int(t*SR); d=np.abs(np.diff(m[i-1500:i+1500])); pk=i-1500+d.argmax(); base=np.median(d)*8
    J=np.where(d>max(base,.12*d.max()))[0]+i-1500; J=J[abs(J-pk)<240]; a,b=J.min()-12,J.max()+14
    print("click %.4f  rebuilt %.1f ms  step %.3f ->"%(pk/SR,(b-a)/48,d.max()),end=" ")
    for c in (0,1): x[a:b,c]=fill(x[:,c],a,b)
    print("%.3f"%np.abs(np.diff(x.mean(1)[a-50:b+50])).max(),"| normal nearby %.3f"%np.quantile(d,.99))
subprocess.run(["ffmpeg","-v","error","-y","-i",f,"-f","f32le","-ar",str(SR),"-ac","2","-i","-","-map","0:v","-map","1:a","-c:v","copy","-c:a","aac","-b:a","256k","-movflags","+faststart",o],input=x.astype(np.float32).tobytes(),check=True)
