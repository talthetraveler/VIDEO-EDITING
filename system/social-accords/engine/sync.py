# is every shot's sound the sound of its picture? the dialogue stem matched against the ORIGINAL clip around the shot's own seconds: the offset must be 0
import sys,subprocess,wave,numpy as np
import build as b
from shots import *
q=wave.open("build/stem_dialogue.wav"); y=np.frombuffer(q.readframes(q.getnframes()),np.int16).reshape(-1,2).mean(1)[::6]/32768
env=lambda s: np.convolve(np.abs(s),np.ones(80)/80,"same")[::40]
bad=0
for x in X:
    if not x[4]: print(x[0],"no sync sound"); continue
    f,o=src(x[4]); d=x[3]; a=x[5]-o; st=max(0,a-2.5); r=b.clip(f,st,a-st+d+2.5).mean(1)[::6]
    s=int(b.AT[x[0]]*8000); u=env(y[s+400:s+int(d*8000)-400]); r=env(r); u=np.log(u+2e-3); r=np.log(r+2e-3); n=len(u); c=[np.corrcoef(u,r[i:i+n])[0,1] for i in range(len(r)-n)]; i=int(np.argmax(c)); off=i*40/8000+st-a-.05
    w=abs(off)>.05; bad+=w; print(f"{x[0]:4s} offset {off:+.3f}s  match {max(c):.2f}","<< OUT OF SYNC" if w else "")
print("shots out of sync:",bad)
