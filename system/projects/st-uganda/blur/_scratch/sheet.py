# sheet.py clip t0 t1 step out [scale] [cols]  : full upright frames with detections + track drawn
import sys
from common import *
clip=sys.argv[1]; t0=float(sys.argv[2]); t1=float(sys.argv[3]); step=float(sys.argv[4]); out=sys.argv[5]
sc=float(sys.argv[6]) if len(sys.argv)>6 else 0.5; cols=int(sys.argv[7]) if len(sys.argv)>7 else 6
det=json.load(open(f'det_{clip}.json')) if os.path.exists(f'det_{clip}.json') else {}
trk={}
if os.path.exists(f'trk_{clip}.json'):
    trk={r['frame']:r for r in json.load(open(f'trk_{clip}.json'))}
tiles=[]; nxt=t0
c=av.open(os.path.join(SRC,clip+'.mp4')); vs=c.streams.video[0]
# need frame index: build pts list
pts=sorted(p.pts for p in c.demux(vs) if p.pts is not None)
idx={p:i for i,p in enumerate(pts)}
c.seek(int(max(0,t0-1)*600),stream=vs)
for f in c.decode(vs):
    t=float(f.pts*vs.time_base)
    if t>t1: break
    if t<nxt: continue
    nxt=max(nxt+step, t+step*0.5) if step>0 else t
    i=idx[f.pts]; up=upright(f)
    for d in det.get(str(i),{}).get('d',[]):
        cv2.rectangle(up,(int(d[0]),int(d[1])),(int(d[2]),int(d[3])),(0,255,0),1)
        cv2.putText(up,f'{d[4]:.2f}',(int(d[0]),int(d[1])-3),0,0.4,(0,255,0),1)
    if i in trk:
        r=trk[i]; cv2.ellipse(up,(int(r['ux']),int(r['uy'])),(int(r['urx']),int(r['ury'])),0,0,360,(0,0,255),1)
    up=cv2.resize(up,None,fx=sc,fy=sc,interpolation=cv2.INTER_AREA)
    cv2.putText(up,f'{t:.2f} #{i}',(4,16),0,0.5,(0,0,0),3); cv2.putText(up,f'{t:.2f} #{i}',(4,16),0,0.5,(0,255,255),1)
    tiles.append(up)
rows=[]
for k in range(0,len(tiles),cols):
    r=tiles[k:k+cols]
    while len(r)<cols: r.append(np.zeros_like(tiles[0]))
    rows.append(np.hstack(r))
cv2.imwrite(out,np.vstack(rows),[cv2.IMWRITE_JPEG_QUALITY,85]); print(len(tiles))
