"""python pops.py <file.mp4>.. : finds pops (much sharper than the sound around them, under 1 ms) and rebuilds ~2 ms from both sides. Picture copied, file replaced."""
import sys,subprocess,os,numpy as np
from scipy.linalg import solve_toeplitz
SR=48000
def fill(s,a,b,p=64):
    c=np.r_[s[a-2400:a],s[b:b+2400]]; r=np.correlate(c,c,"full")[len(c)-1:len(c)+p]; r[0]*=1.0005; g=np.r_[1,-solve_toeplitz(r[:p],r[1:p+1])]; n=b-a; M=np.zeros((n+p,n+2*p))
    for i in range(n+p): M[i,i:i+p+1]=g[::-1]
    y=s[a-p:b+p].copy(); u=np.arange(p,p+n); k=np.r_[0:p,p+n:n+2*p]; return np.linalg.lstsq(M[:,u],-M[:,k]@y[k],rcond=None)[0]
def find(m):
    d=np.abs(np.diff(m,2)); T=[]; h=480
    for i in range(0,len(d)-h,h//2):
        w=d[i:i+h]; k=int(w.argmax()); pk=w[k]
        if pk<.075: continue
        z=d[max(0,i+k-480):i+k+480]
        if pk>38*np.median(z) and (z>pk*.3).sum()<30 and (not T or i+k-T[-1]>200): T.append(i+k)
    return T
def fixarr(y):
    T=[t for t in find(y.mean(1)) if 3000<t<len(y)-3000]
    for t in T:
        for c in range(y.shape[1]): y[t-40:t+56,c]=fill(y[:,c],t-40,t+56)
    return T
def fixwav(p):
    import soundfile as sf
    x,r=sf.read(p,always_2d=True); y=x.copy(); T=fixarr(y)
    if T: sf.write(p,y.astype(np.float32),r,subtype="FLOAT")
    return [round(t/r,2) for t in T]
for f in (sys.argv[1:] if __name__=="__main__" else []):
    x=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f,"-vn","-ac","2","-ar",str(SR),"-f","f32le","-"],capture_output=True,check=True).stdout,np.float32).reshape(-1,2).astype(float).copy(); n0=0; first=None
    for _ in range(3):
        T=[t for t in find(x.mean(1)) if 3000<t<len(x)-3000]
        if first is None: first=[round(t/SR,2) for t in T]
        if not T: break
        for t in T:
            for c in (0,1): x[t-40:t+56,c]=fill(x[:,c],t-40,t+56)
    left=[round(t/SR,2) for t in find(x.mean(1))]
    if first:
        o=f[:-4]+".tmp.mp4"; subprocess.run(["ffmpeg","-v","error","-y","-i",f,"-f","f32le","-ar",str(SR),"-ac","2","-i","-","-map","0:v","-map","1:a","-c:v","copy","-c:a","aac","-b:a","256k" if "REVIEW" in f else "192k","-movflags","+faststart",o],input=x.astype(np.float32).tobytes(),check=True); os.replace(o,f)
    print(os.path.basename(f),"pops",first,"left",left)
