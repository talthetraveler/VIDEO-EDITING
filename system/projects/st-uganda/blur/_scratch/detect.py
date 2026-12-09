import sys, time
from common import *
from deface.centerface import CenterFace
clip=sys.argv[1]
cf=CenterFace(backend='auto')
res={}; t0=time.time(); n=0
for i,t,f in frames(clip):
    if not inrange(clip,t): continue
    if n%2==1:
        res[i]={'t':round(t,4),'d':[],'skip':1}; n+=1; continue
    up=upright(f)
    big=cv2.resize(up,None,fx=2,fy=2,interpolation=cv2.INTER_CUBIC)
    d,_=cf(big,threshold=0.2)
    res[i]={'t':round(t,4),'d':[[round(float(v)/2,1) for v in r[:4]]+[round(float(r[4]),3)] for r in d]}
    n+=1
    if n%200==0: print(n,t,time.time()-t0,flush=True)
json.dump(res,open(f'det_{clip}.json','w'))
print('done',n,time.time()-t0)
