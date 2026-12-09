import sys
from common import *
clip=sys.argv[1]; only=[int(x) for x in sys.argv[2:]]
trk=json.load(open(f'trk_{clip}.json')); tt=np.array([r['time'] for r in trk])
path=os.path.join(OUT,clip+'.mp4')
S=200; Z=2; cols=8
tiles={n:[] for n in range(len(RANGES[clip]))}; nxt={n:RANGES[clip][n][0]-M for n in tiles}
for i,t,f in frames(clip,path):
    for n,(a,b) in enumerate(RANGES[clip]):
        if only and n+1 not in only: continue
        if a-M<=t<=b+M and t>=nxt[n]-1e-6:
            nxt[n]=max(nxt[n]+0.25,t+0.12)
            up=upright(f)
            k=int(np.argmin(np.abs(tt-t))); r=trk[k]; on=abs(r['time']-t)<0.02
            cx,cy=r['ux'],r['uy']
            x0=int(min(max(0,cx-S/2),576-S)); y0=int(min(max(0,cy-S/2),1024-S))
            if on: cr=cv2.resize(up[y0:y0+S,x0:x0+S],None,fx=Z,fy=Z,interpolation=cv2.INTER_CUBIC)
            else:
                cr=np.zeros((S*Z,S*Z,3),np.uint8); sm=cv2.resize(up,(S*Z*576//1024,S*Z),interpolation=cv2.INTER_AREA); cr[:,:sm.shape[1]]=sm
            lab=f'{t:.2f}'+('' if on else ' NOBLUR')
            cv2.putText(cr,lab,(5,22),0,0.7,(0,0,0),4); cv2.putText(cr,lab,(5,22),0,0.7,(0,255,255) if on else (0,0,255),2)
            tiles[n].append(cr)
for n,T in tiles.items():
    if not T: continue
    rows=[]
    for k in range(0,len(T),cols):
        r=T[k:k+cols]
        while len(r)<cols: r.append(np.zeros_like(T[0]))
        rows.append(np.hstack(r))
    # split very tall sheets into pages of 5 rows
    for pg in range(0,len(rows),5):
        suffix='' if len(rows)<=5 else chr(ord('a')+pg//5)
        cv2.imwrite(os.path.join(OUT,f'proof_{clip}_{n+1}{suffix}.jpg'),np.vstack(rows[pg:pg+5]),[cv2.IMWRITE_JPEG_QUALITY,88])
    print(n+1,len(T))
