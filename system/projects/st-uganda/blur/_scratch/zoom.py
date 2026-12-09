# zoom.py clip t0 t1 step x0 y0 w h zoom out [cols]  -- source frames, crop, grid every 50px, track ellipse
import sys
from common import *
clip=sys.argv[1]; t0,t1,step=map(float,sys.argv[2:5]); x0,y0,w,h=map(int,sys.argv[5:9]); z=float(sys.argv[9]); out=sys.argv[10]
cols=int(sys.argv[11]) if len(sys.argv)>11 else 8
trk={r['frame']:r for r in json.load(open(f'trk_{clip}.json'))} if os.path.exists(f'trk_{clip}.json') else {}
c=av.open(os.path.join(OUT if os.environ.get('FROMOUT') else SRC,clip+'.mp4')); vs=c.streams.video[0]
pts=sorted(p.pts for p in c.demux(vs) if p.pts is not None); idx={p:i for i,p in enumerate(pts)}
c.seek(int(max(0,t0-1)*600),stream=vs); tiles=[]; nxt=t0
for f in c.decode(vs):
    t=float(f.pts*vs.time_base)
    if t>t1: break
    if t<nxt-1e-6: continue
    nxt=max(nxt+step,t+step*0.5)
    i=idx[f.pts]; up=upright(f)
    cr=cv2.resize(up[y0:y0+h,x0:x0+w],None,fx=z,fy=z,interpolation=cv2.INTER_CUBIC)
    for gx in range((x0//50+1)*50,x0+w,50):
        X=int((gx-x0)*z); cv2.line(cr,(X,0),(X,cr.shape[0]),(255,255,255),1); cv2.putText(cr,str(gx),(X+2,cr.shape[0]-4),0,0.4,(255,255,0),1)
    for gy in range((y0//50+1)*50,y0+h,50):
        Y=int((gy-y0)*z); cv2.line(cr,(0,Y),(cr.shape[1],Y),(255,255,255),1); cv2.putText(cr,str(gy),(2,Y-2),0,0.4,(255,255,0),1)
    if i in trk:
        r=trk[i]; cv2.ellipse(cr,(int((r['ux']-x0)*z),int((r['uy']-y0)*z)),(int(r['urx']*z),int(r['ury']*z)),0,0,360,(0,0,255),1)
    lab=f'{t:.2f}'; cv2.putText(cr,lab,(4,16),0,0.55,(0,0,0),3); cv2.putText(cr,lab,(4,16),0,0.55,(0,255,255),1)
    tiles.append(cr)
rows=[]
for k in range(0,len(tiles),cols):
    r=tiles[k:k+cols]
    while len(r)<cols: r.append(np.zeros_like(tiles[0]))
    rows.append(np.hstack(r))
cv2.imwrite(out,np.vstack(rows),[cv2.IMWRITE_JPEG_QUALITY,88]); print(len(tiles))
