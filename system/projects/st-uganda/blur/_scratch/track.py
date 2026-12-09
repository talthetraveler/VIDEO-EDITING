import sys
from common import *
clip=sys.argv[1]
det={int(k):v for k,v in json.load(open(f'det_{clip}.json')).items()}
keys=json.load(open(f'keys_{clip}.json')) if os.path.exists(f'keys_{clip}.json') else {}
# keys: {"off":[[t0,t1],...], "pts":[[t,x,y,w,h],...], "manual":[[t0,t1],...] , "reject":[[t0,t1],..]}
OFF=keys.get('off',[]); PTS=sorted(keys.get('pts',[])); MAN=keys.get('manual',[]); REJ=keys.get('reject',[])
UN=[]
LIM=float(keys.get('lim',3.0))
MAXAGE=int(keys.get('maxage',45))
def isin(t,L): return any(a<=t<=b for a,b in L)
def strong(i):
    d=[x for x in det[i]['d'] if (x[2]-x[0])>=18]
    best=None; Q=[]
    for b in d:
        bw=b[2]-b[0]; bh=b[3]-b[1]; bx=(b[0]+b[2])/2; by=(b[1]+b[3])/2
        if bw>110: continue
        for w in d:
            if w is b: continue
            ww=w[2]-w[0]; wh=w[3]-w[1]; wx=(w[0]+w[2])/2; wy=(w[1]+w[3])/2
            if ww>200: continue
            if bw<1.1*ww and by-wy>0.6*wh and abs(bx-wx)<1.6*ww and by-wy<LIM*wh:
                if b not in Q: Q.append(b)
                if best is None or by>(best[1]+best[3])/2: best=b
    if best is not None and keys.get('union'):
        bw=best[2]-best[0]; bh=best[3]-best[1]
        for c in Q:
            if c is best: continue
            cw=c[2]-c[0]
            if cw<1.25*bw and abs((c[0]+c[2])/2-(best[0]+best[2])/2)<1.0*bw and 0<(best[1]+best[3])/2-(c[1]+c[3])/2<2.0*bh:
                UN.append(det[i]['t'])
                best=[min(best[0],c[0]),min(best[1],c[1]),max(best[2],c[2]),max(best[3],c[3]),best[4]]
    return best
LK=dict(winSize=(21,21),maxLevel=3,criteria=(cv2.TERM_CRITERIA_EPS|cv2.TERM_CRITERIA_COUNT,20,0.03))
def flow(g0,g1,cx,cy,w,h):
    # half-res grays; cx.. in full-res
    x,y=cx/2,cy/2; rw=max(w/2*0.9,18); rh=max(h/2*0.9,18)
    H,W=g0.shape
    x0,x1=int(max(0,x-rw)),int(min(W,x+rw)); y0,y1=int(max(0,y-rh)),int(min(H,y+rh))
    if x1-x0<6 or y1-y0<6: return None
    p=cv2.goodFeaturesToTrack(g0[y0:y1,x0:x1],30,0.01,3)
    if p is None or len(p)<4:
        gx,gy=np.meshgrid(np.linspace(x0+2,x1-2,5),np.linspace(y0+2,y1-2,5)); p=np.stack([gx.ravel(),gy.ravel()],1).astype(np.float32).reshape(-1,1,2)
    else: p=p+np.array([x0,y0],np.float32)
    q,st,_=cv2.calcOpticalFlowPyrLK(g0,g1,p,None,**LK)
    r,st2,_=cv2.calcOpticalFlowPyrLK(g1,g0,q,None,**LK)
    ok=(st.ravel()==1)&(st2.ravel()==1)&(np.linalg.norm((r-p).reshape(-1,2),axis=1)<1.5)
    if ok.sum()<3: return None
    d=np.median((q-p).reshape(-1,2)[ok],axis=0)*2
    return float(d[0]),float(d[1])
def run(idxs,grays):
    """one directional pass; returns dict i->(cx,cy,w,h,kind,age)"""
    out={}; st=None; age=0; fail=0
    for k,i in enumerate(idxs):
        t=det[i]['t']
        if st is not None and k>0:
            d=flow(grays[idxs[k-1]],grays[i],*st)
            if d: st=(st[0]+d[0],st[1]+d[1],st[2],st[3]); fail=0
            else: fail+=1
            age+=1
            edge=min(st[0],575-st[0],1023-st[1])
            if edge<0 or (edge<40 and fail>=3) or fail>=12: st=None
        man=isin(t,MAN) or isin(t,REJ)
        b=None if man else strong(i)
        kind='det'
        if b is None and st is not None and not man:
            # weak association
            cand=[x for x in det[i]['d'] if (x[2]-x[0])>=16 and (x[2]-x[0])<1.6*st[2]+10 and (x[2]-x[0])>0.5*st[2]]
            cand=[x for x in cand if abs((x[0]+x[2])/2-st[0])<0.7*st[2] and abs((x[1]+x[3])/2-st[1])<0.7*st[3]]
            if cand:
                b=min(cand,key=lambda x:abs((x[0]+x[2])/2-st[0])+abs((x[1]+x[3])/2-st[1])); kind='weak'
        if b is not None and st is not None and age<=3 and kind=='det':
            # reject strong candidate that jumps far from a fresh track (wrong face)
            if abs((b[0]+b[2])/2-st[0])>2.5*st[2] or abs((b[1]+b[3])/2-st[1])>2.5*st[3]: b=None
        if b is not None:
            st=((b[0]+b[2])/2,(b[1]+b[3])/2,b[2]-b[0],b[3]-b[1]); age=0
            out[i]=st+(kind,0)
        elif st is not None:
            if age>MAXAGE: st=None
            else: out[i]=st+('flow',age)
    return out
c=av.open(os.path.join(SRC,clip+'.mp4')); vs=c.streams.video[0]
allframes=[]  # (idx,t)
segs={}; grays={}
for i,t,f in frames(clip):
    allframes.append((i,t))
    if i in det:
        g=cv2.cvtColor(cv2.resize(upright(f),None,fx=0.5,fy=0.5,interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2GRAY)
        grays[i]=g
res={}
ms=merged(clip)
for a,b in ms:
    idxs=[i for i,t in allframes if i in det and a<=t<=b]
    fw=run(idxs,grays); bw=run(idxs[::-1],grays)
    for i in idxs:
        F=fw.get(i); B=bw.get(i)
        if F and F[4]!='flow': r=F
        elif B and B[4]!='flow': r=B
        elif F and B:
            wF=1/(F[5]+0.5); wB=1/(B[5]+0.5); s=wF+wB
            r=tuple((F[k]*wF+B[k]*wB)/s for k in range(4))+('flow',min(F[5],B[5]))
            if abs(F[0]-B[0])>0.8*r[2] or abs(F[1]-B[1])>0.8*r[3]:
                N=F if F[5]<=B[5] else B; r=N[:4]+('split',N[5])
        else: r=F or B
        if r: res[i]=r
# manual keyframes: interpolate inside MAN ranges (and anywhere a pts exists within 0.02s -> override)
T={i:t for i,t in allframes}
def interp(t):
    P=PTS
    if not P: return None
    if t<=P[0][0]: return P[0][1:]
    if t>=P[-1][0]: return P[-1][1:]
    for a,b in zip(P,P[1:]):
        if a[0]<=t<=b[0]:
            if b[0]-a[0]>2.5: return None
            u=(t-a[0])/(b[0]-a[0]); return [a[k]+(b[k]-a[k])*u for k in range(1,5)]
for i in list(det):
    t=T[i]
    if isin(t,MAN):
        v=interp(t)
        if v: res[i]=tuple(v)+('man',0)
        else: res.pop(i,None)
    if isin(t,OFF): res.pop(i,None)
# smooth size (median over +-7 frames of det sizes) and build ellipse
ids=sorted(k for k in res if isinstance(k,int))
out=[]
for n,i in enumerate(ids):
    nb=[res[j] for j in ids[max(0,n-8):n+9] if abs(j-i)<=8]
    w=float(np.median([x[2] for x in nb])); h=float(np.median([x[3] for x in nb]))
    # light position smoothing over +-1 frame
    nb1=[res[j] for j in ids[max(0,n-1):n+2] if abs(j-i)<=1]
    cx=float(np.mean([x[0] for x in nb1])); cy=float(np.mean([x[1] for x in nb1]))
    r=res[i]
    urx=max(26.0,1.0*w); ury=max(30.0,1.0*h)
    if r[4] in('flow','split'): urx*=1.0+min(0.5,r[5]*0.02); ury*=1.0+min(0.5,r[5]*0.02)
    cyb=cy-0.08*h
    out.append(dict(frame=i,time=round(T[i],4),ux=round(cx,1),uy=round(cyb,1),urx=round(urx,1),ury=round(ury,1),
        cx=round(cyb,1),cy=round(575-cx,1),rx=round(ury,1),ry=round(urx,1),src=r[4],age=int(r[5])))
json.dump(out,open(f'trk_{clip}.json','w'))
# report
have={r['frame'] for r in out}
import itertools
print('frames in range',len(det),'tracked',len(out),{k:sum(1 for r in out if r['src']==k) for k in ('det','weak','flow','split','man')})
miss=[T[i] for i in sorted(det) if i not in have]
def runs(ts,gap=0.08):
    R=[]
    for t in ts:
        if R and t-R[-1][1]<=gap: R[-1][1]=t
        else: R.append([t,t])
    return R
print('untracked:',[(round(a,2),round(b,2)) for a,b in runs(miss)])
fl=[r['time'] for r in out if r['src'] in('flow','split') and r['age']>6]
print('long flow:',[(round(a,2),round(b,2)) for a,b in runs(fl)])
J=[]
for a,b in zip(out,out[1:]):
    if b['frame']-a['frame']==1 and (abs(a['ux']-b['ux'])>45 or abs(a['uy']-b['uy'])>45): J.append(b['time'])
print('jumps:',[round(a,2) for a,b in runs(J,0.5)])

print('unions:',[(round(a,2),round(b,2)) for a,b in runs(sorted(set(UN)),0.3)])
