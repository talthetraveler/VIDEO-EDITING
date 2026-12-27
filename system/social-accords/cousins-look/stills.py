"""python stills.py <key>: one still in the middle of every framing + every big word (low cost check before the full picture)"""
import sys,os; key=sys.argv[1]; only="--big" in sys.argv; sys.argv=[sys.argv[0],key]
from film import *
def grab(f):
    s=next(s for s in p["shots"] if s["f0"]<=f<s["f0"]+s["n"]); S=Shot(s,f-s["f0"]); F=S.rd(); S.end()
    for n,(a,e,small,big,_) in enumerate(p["big"]):
        if a<=f<e:
            K=person(F); c,al,y,x=png(f"b{n}"); ink=np.where(al[...,0].max(1)>.9)[0]; cap=360-(y+ink.min()); cols=(K[:,300:780]<.5).mean(1)>.10; top=int(np.argmax(cols)) if cols.any() else 700; bl=int(np.clip(top+.15*cap,250+cap+(120 if small else 0),900)); lay(F,png(f"b{n}"),bl-360,1,K)
            if small: lay(F,png(f"s{n}"),bl-cap-154,1,K)
    for n,(a,e,t,d) in enumerate(p["caps"]):
        if a<=f<e: lay(F,png(f"e{n:03d}"),1219-120+d)
    for n,(a,e,t,d) in enumerate(p["ar"]):
        if a<=f<e: lay(F,png(f"a{n:03d}"),1351-90+d)
    return cv2.resize(F,(216,384),interpolation=cv2.INTER_AREA)
L=[s["f0"]+int(q[0]+(q[1]-q[0])*.55) for s in p["shots"] for q in s["pieces"]]+[min(b[0]+24,b[1]-7) for b in p["big"]]; L=[f for b in p["big"] for f in (b[0]+8,(b[0]+b[1])//2,b[1]-7)] if only else L; L.sort()
from concurrent.futures import ThreadPoolExecutor
with ThreadPoolExecutor(3) as ex: I=list(ex.map(grab,L))
for f,im in zip(L,I): cv2.putText(im,f"{f/30:.1f}",(4,16),0,.5,(0,255,255),2)
c=9; I+=[np.zeros((384,216,3),np.uint8)]*(-len(I)%c); cv2.imwrite(f"{HERE}/{'bg' if only else 'st'}_{key}.jpg",np.vstack([np.hstack(I[i:i+c]) for i in range(0,len(I),c)]),[1,84]); print(key,len(L),"stills")
