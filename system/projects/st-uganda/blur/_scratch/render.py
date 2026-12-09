import sys, subprocess, shutil
from common import *
from fractions import Fraction
clip=sys.argv[1]
trk={r['frame']:r for r in json.load(open(f'trk_{clip}.json'))}
src=os.path.join(SRC,clip+'.mp4'); tmp=f'tmp_{clip}.mp4'; dst=os.path.join(OUT,clip+'.mp4')
ic=av.open(src); vs=ic.streams.video[0]
oc=av.open(tmp,'w')
os_=oc.add_stream('libx264',rate=vs.base_rate or vs.average_rate)
os_.width=vs.width; os_.height=vs.height; os_.pix_fmt='yuv420p'
os_.options={'crf':'14','preset':'slow'}
cc=os_.codec_context; sc=vs.codec_context
cc.time_base=vs.time_base; os_.time_base=vs.time_base
cc.color_range=sc.color_range; cc.colorspace=sc.colorspace; cc.color_primaries=sc.color_primaries; cc.color_trc=sc.color_trc
W,H=vs.width,vs.height
def blur(f,r):
    a=f.to_ndarray(format='yuv420p')
    cx,cy,rx,ry=r['cx'],r['cy'],r['rx'],r['ry']
    pad=int(max(rx,ry)*1.6)+8
    x0=max(0,int(cx-rx-pad))&~1; x1=min(W,int(cx+rx+pad)+2)&~1; y0=max(0,int(cy-ry-pad))&~1; y1=min(H,int(cy+ry+pad)+2)&~1
    if x1-x0<4 or y1-y0<4: return f
    m=np.zeros((y1-y0,x1-x0),np.float32)
    cv2.ellipse(m,(int(round(cx-x0)),int(round(cy-y0))),(int(round(rx)),int(round(ry))),0,0,360,1.0,-1)
    fe=max(2.0,0.14*min(rx,ry)); m=cv2.GaussianBlur(m,(0,0),fe)
    s=max(9.0,0.45*max(rx,ry))
    Y=a[:H]; U=a[H:H+H//4].reshape(H//2,W//2); V=a[H+H//4:].reshape(H//2,W//2)
    def comp(P,x0,x1,y0,y1,m,s):
        roi=P[y0:y1,x0:x1].astype(np.float32)
        b=cv2.GaussianBlur(roi,(0,0),s,borderType=cv2.BORDER_REPLICATE)
        P[y0:y1,x0:x1]=np.clip(roi*(1-m)+b*m+0.5,0,255).astype(np.uint8)
    comp(Y,x0,x1,y0,y1,m,s)
    m2=cv2.resize(m,((x1-x0)//2,(y1-y0)//2),interpolation=cv2.INTER_AREA)
    comp(U,x0//2,x1//2,y0//2,y1//2,m2,s/2); comp(V,x0//2,x1//2,y0//2,y1//2,m2,s/2)
    return av.VideoFrame.from_ndarray(a,format='yuv420p')
n=0
for i,f in enumerate(ic.decode(vs)):
    pts=f.pts
    if i in trk: g=blur(f,trk[i]); n+=1
    else: g=f.reformat(format='yuv420p') if f.format.name!='yuv420p' else av.VideoFrame.from_ndarray(f.to_ndarray(format='yuv420p'),format='yuv420p')
    g.pts=pts; g.time_base=vs.time_base; g.pict_type=0
    for p in oc.mux_one if False else os_.encode(g): oc.mux(p)
for p in os_.encode(): oc.mux(p)
oc.close(); ic.close()
print('frames',i+1,'blurred',n)
r=subprocess.run(['ffmpeg','-y','-v','error','-display_rotation','-90','-i',tmp,'-i',src,'-map','1:a:0','-map','0:v:0','-c','copy','-video_track_timescale','600','-movflags','+faststart',dst])
print('mux rc',r.returncode)
