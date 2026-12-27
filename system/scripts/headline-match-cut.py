"""headline match cut (Vox style): real headlines, one word locked in one place, one marker stroke across all of them.
python headline-match-cut.py cards.json out.mp4      cards.json = {"word":"protest","cards":[["BBC News","December 27, 2026","The real headline","georgiab.ttf",[16,16,18]],...]}
Only headlines copied from the outlet's own page. The rest of each page is blurred lines, never invented text. Also writes out.events.json: one "snap" per page, for the shutter sound (two clicks 57 ms apart)."""
import sys,json,subprocess,itertools,numpy as np,cv2; from PIL import Image,ImageDraw,ImageFont
W,H=1920,1080; FN="C:/Windows/Fonts/"; X,Y,WW=930,600,640; UI=__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)),"..","projects","ai-story-kit","tal","fonts","Inter.ttf")
J=json.load(open(sys.argv[1],encoding="utf8")); OUT=sys.argv[2]; WORD=J["word"].lower(); C=[c[:4] for c in J["cards"]]; COL={c[0]:tuple(c[4]) for c in J["cards"]}
D=[6]*(len(C)-1)+[34]; r=np.random.default_rng(5)
g=sum(cv2.resize(r.normal(0,1,(H//s+2,W//s+2)).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC)*a for s,a in((1,1.2),(5,1.2),(70,2.4),(260,3))); PAPER=np.clip(np.array([238,243,246],np.float32)+g[...,None],0,255)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32); far=np.clip(np.maximum(np.abs(xx-X)/(W*.5),np.abs(yy-Y)/(H*.52))-.74,0,.3)/.3
def card(k):
    o,d,h,fn=C[k]; i=h.lower().index(WORD); f=ImageFont.truetype(FN+fn,100); f=ImageFont.truetype(FN+fn,int(round(WW/f.getlength(h[i:i+len(WORD)])*100))); w=h.split(); best=None
    for n in(2,3,4,5,6):
        for c in itertools.combinations(range(1,len(w)),n-1):
            q=[" ".join(w[a:b]) for a,b in zip((0,)+c,c+(len(w),))]; j=next(m for m,x in enumerate(q) if WORD in x.lower()); p=q[j].lower().index(WORD); x0=X-WW/2-f.getlength(q[j][:p]); z=abs(120-x0)*1.5+sum(max(0,x0+f.getlength(x)-W+120)+max(0,1050-f.getlength(x))*.6 for x in q[max(0,j-1):j+3])+90*n+(260 if j==len(q)-1 else 0)
            if best is None or z<best[0]: best=(z,q,j,x0)
    _,q,j,x0=best; A=Image.new("RGB",(W,H)); A=Image.fromarray(PAPER.astype(np.uint8)[...,::-1]); P=ImageDraw.Draw(A); lh=int(f.size*1.08); y0=Y+f.size*.34; bar=COL[o]
    up=y0-j*lh-f.size*.98                                        # where the headline starts
    by=120; P.rectangle((0,-10,W,by-26),fill=tuple(int(c*.55) for c in bar)); P.rectangle((0,by-14,W,by+84),fill=bar)
    b=ImageFont.truetype(UI,62); b.set_variation_by_axes([32,780]); c=ImageFont.truetype(UI,44); c.set_variation_by_axes([32,560]); P.text((430,by+36),o,font=b,fill=(255,255,255),anchor="lm"); P.text((W-430,by+36),d,font=c,fill=(255,255,255),anchor="rm")
    for m,x in enumerate(q):
        if y0+(m-j)*lh-f.size*.8>by+100: P.text((x0,y0+(m-j)*lh),x,font=f,fill=(16,16,18),anchor="ls")
    F=np.asarray(A)[...,::-1].astype(np.float32); L=np.zeros((H,W),np.float32); y=int(y0+(len(q)-1-j)*lh+f.size*.45)+30
    while y<H+40: L[y:y+20,max(0,int(x0)):W-int(r.integers(80,500))]=.42; y+=58
    F*=1-cv2.GaussianBlur(L,(0,0),9)[...,None]*.6; q1=cv2.GaussianBlur(F,(0,0),7); q2=cv2.GaussianBlur(F,(0,0),17); m1=np.clip(far*2,0,1)[...,None]; m2=np.clip(far*2-1,0,1)[...,None]; F=F+(q1-F)*m1; F=F+(q2-F)*m2
    print(o,"|".join(q),"font",f.size,"left",round(x0)); return F
def mark(u):
    """one marker stroke with rough ends, growing"""
    M=np.zeros((H,W),np.float32); n=90; t=np.linspace(0,1,n); q=np.random.default_rng(9); a=X-WW/2-26; x=a+(WW+52)*u*t; up=Y-104+q.normal(0,2.6,n).cumsum()*.35; dn=Y+100+q.normal(0,2.6,n).cumsum()*.35; e=np.linspace(0,1,24); rag=q.normal(0,5,24)
    if u>0: cv2.fillPoly(M,[np.concatenate([np.stack([x,up],1),np.stack([x[-1]+rag,up[-1]+(dn[-1]-up[-1])*e],1),np.stack([x,dn],1)[::-1],np.stack([x[0]+rag[::-1],dn[0]+(up[0]-dn[0])*e],1)]).astype(np.int32)],1.)
    return cv2.GaussianBlur(M,(0,0),1.5)
vg=(1-.30*np.clip(np.hypot((xx-X)/(W*.62),(yy-Y)/(H*.75))-.4,0,1))[...,None]
def main():
    p=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s","1920x1080","-r","30","-i","-","-vf","scale=out_color_matrix=bt709:out_range=tv,format=yuv420p","-c:v","libx264","-preset","medium","-crf","16","-color_range","tv","-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709",OUT],stdin=subprocess.PIPE); f=0; ev=[]; N=sum(D); sg=1
    for k,n in enumerate(D):
        B=card(k); ev.append(dict(t=round(f/30,3),kind="snap")); sg=-sg; an=np.deg2rad(sg*(1.3+.5*(k%3))); pg=sg*(6e-5+2e-5*(k%2)); ph=(3.5+(k%3))*1e-5
        for j in range(n):
            u=np.clip((f-3)/52,0,1); M=mark(u)[...,None]; F=B*(1-M*(1-np.array([39,190,252],np.float32)/255))
            if f<3: F=cv2.GaussianBlur(F,(0,0),(16,9,4)[f])
            z=1+.045*f/N+(.02 if j==0 else 0); c,s=np.cos(an)*z,np.sin(an)*z; Q=np.array([[1,0,X],[0,1,Y],[0,0,1.]])@np.array([[c,-s*1.0,0],[s,c,0],[pg,ph,1]])@np.array([[1,0,-X],[0,1,-Y],[0,0,1.]])
            F=cv2.warpPerspective(F.astype(np.float32),Q,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)*vg; p.stdin.write(np.clip(F,0,255).astype(np.uint8).tobytes()); f+=1
    p.stdin.close(); p.wait(); json.dump(ev,open(OUT.rsplit(".",1)[0]+".events.json","w")); print(f/30,"s")
main()
