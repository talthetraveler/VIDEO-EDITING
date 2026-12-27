"""Flags for the Lebanese video: a waving flag behind the head, and two small flags with an arrow under the captions."""
import os,sys,cv2,numpy as np; H=os.path.dirname(os.path.abspath(__file__)).replace("\\","/")
from PIL import Image,ImageDraw,ImageFont,ImageFilter
_f={}
def wave(t,name="lb",w=1000):
    """RGBA picture of the flag moving in the wind at second t"""
    if name not in _f: _f[name]=cv2.resize(cv2.imread(f"{H}/flags/{name}.png"),(w,int(w*2/3)),interpolation=cv2.INTER_AREA)
    s=_f[name]; h,W=s.shape[:2]; P=70; Y,X=np.mgrid[0:h+2*P,0:W+2*P].astype(np.float32); u=X-P; v=Y-P; k=np.clip(u/W,0,1)*.75+.25; ph=u*.0125-t*5.2+v*.0022; ph2=u*.027-t*7.4-v*.004
    dy=k*(21*np.sin(ph)+6*np.sin(ph2)); dx=k*7*np.sin(ph+1.1); mx,my=u+dx,v+dy; I=cv2.remap(s,mx,my,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
    a=np.clip(np.minimum(np.minimum(mx+1,W-mx),np.minimum(my+1,h-my)),0,1); sh=1+k*(.17*np.cos(ph)+.07*np.cos(ph2))-.05; I=I*sh[...,None]; return np.clip(I,0,250),a
def behind(F,t,T,keep,cy=560,slant=-4):
    """flag up for T seconds: swings in, waves, leaves. keep = 1 where nobody stands"""
    I,a=wave(t); q=min(1,t/.30); q=1-(1-q)**3; o=min(1,t/.12)*min(1,max(0,(T-t)/.16)); s=.80+.20*q+.02*t; h,w=a.shape; M=cv2.getRotationMatrix2D((w/2,h/2),slant*(1.6-.6*q),s); M[0,2]+=540-w/2; M[1,2]+=cy-h/2+(1-q)*90
    I=cv2.warpAffine(I,M,(1080,1920),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); a=cv2.warpAffine(a,M,(1080,1920)); S=cv2.GaussianBlur(cv2.warpAffine(a,np.float32([[1,0,10],[0,1,20]]),(1080,1920)),(0,0),18)*.45
    al=(a*o*keep)[...,None]; s=(S*o*keep)[...,None]; X=F*(1-s); return (X*(1-al)+I*al+.5).astype(np.uint8)
CW,CH,XL,XR=300,200,235,845; FONT=H+"/../fonts/CapInter.ttf"; _c={}
def card(f,label):
    im=Image.new("RGBA",(CW+100,CH+170),(0,0,0,0)); sh=Image.new("RGBA",im.size,(0,0,0,0)); ImageDraw.Draw(sh).rounded_rectangle([44,54,56+CW,66+CH],26,fill=(0,0,0,150)); im=Image.alpha_composite(im,sh.filter(ImageFilter.GaussianBlur(14)))
    d=ImageDraw.Draw(im); d.rounded_rectangle([42,42,58+CW,58+CH],26,fill=(255,255,255,255)); fl=Image.open(f"{H}/flags/{f}.png").convert("RGBA"); fl=fl.resize((CW,CH),Image.LANCZOS) if abs(fl.width/fl.height-1.5)<.02 else fl.resize((CW,round(fl.height*CW/fl.width)),Image.LANCZOS).crop((0,(round(fl.height*CW/fl.width)-CH)//2,CW,(round(fl.height*CW/fl.width)-CH)//2+CH))
    m=Image.new("L",(CW,CH),0); ImageDraw.Draw(m).rounded_rectangle([0,0,CW,CH],19,fill=255); im.paste(fl,(50,50),m); ft=ImageFont.truetype(FONT,50); x=(CW+100)/2; t=Image.new("RGBA",im.size,(0,0,0,0)); ImageDraw.Draw(t).text((x,CH+98),label,font=ft,anchor="mm",fill=(0,0,0,230))
    for r in(7,3): im=Image.alpha_composite(im,t.filter(ImageFilter.GaussianBlur(r)))
    ImageDraw.Draw(im).text((x,CH+96),label,font=ft,anchor="mm",fill=(255,255,255,255)); return im
pop=lambda t:0 if t<=0 else 1.10*t/.13 if t<.13 else 1.10-.10*min(1,(t-.13)/.1)
def picture(F,t,T,f="lb",yc=252,k=1.25):
    """a plain still picture of the flag in the free space above the head: pops in, stands still, goes. never behind or on a person"""
    if "pic" not in _c: _c["pic"]=card(f,"")
    s=pop(t)*k*min(1,max(0,(T-t)/.12))
    if s<.02: return F
    c=_c["pic"]; i=c.resize((max(2,round(c.width*s)),max(2,round(c.height*s))),Image.LANCZOS); L=Image.new("RGBA",(1080,1920),(0,0,0,0)); L.paste(i,(round(540-i.width/2),round(yc-i.height*(50+CH/2)/c.height)))
    o=np.asarray(L).astype(np.float32); al=o[...,3:]/255; return np.clip(F*(1-al)+o[...,2::-1]*al,0,255).astype(np.uint8)
def pair(F,t,A=("lb","Lebanon"),B=("il","Israel"),T1=.62,TA=.84,TB=1.24,T2=1.26,YC=1450):
    if "a" not in _c: _c["a"],_c["b"]=card(*A),card(*B)
    L=Image.new("RGBA",(1080,1920),(0,0,0,0))
    if t>TA:
        k=min(1,(t-TA)/(TB-TA)); k=1-(1-k)**2; a,z=XL+CW/2+30,XR-CW/2-52; q=np.linspace(0,k,60); x=a+(z-a)*q; y=YC+10-95*np.sin(np.pi*q); g=(250,204,39,255); R=Image.new("RGBA",(2160,3840),(0,0,0,0)); d=ImageDraw.Draw(R); pts=[(p*2,r*2) for p,r in zip(x,y)]; d.line(pts,fill=g,width=34,joint="curve"); [d.ellipse([p-17,r-17,p+17,r+17],fill=g) for p,r in(pts[0],pts[-1])]
        if k>.12: u=np.array(pts[-1])-np.array(pts[-6]); u=u/(np.linalg.norm(u)+1e-6); n=np.array([-u[1],u[0]]); c=np.array(pts[-1]); d.polygon([tuple(c+u*80),tuple(c-u*16+n*62),tuple(c-u*16-n*62)],fill=g)
        R=R.resize((1080,1920),Image.LANCZOS); s=Image.new("RGBA",R.size,(0,0,0,0)); s.putalpha(R.getchannel("A").filter(ImageFilter.GaussianBlur(9)).point(lambda v:int(v*.6))); L=Image.alpha_composite(Image.alpha_composite(L,s),R)
    for c,xc,t0 in((_c["a"],XL,T1),(_c["b"],XR,T2)):
        s=pop(t-t0)
        if s>.02: i=c.resize((max(2,round(c.width*s)),max(2,round(c.height*s))),Image.LANCZOS); L.alpha_composite(i,(round(xc-i.width/2),round(YC-i.height*(50+CH/2)/c.height)))
    o=np.asarray(L).astype(np.float32); al=o[...,3:]/255; return np.clip(F*(1-al)+o[...,2::-1]*al,0,255).astype(np.uint8)
def title(F,f,end,rows=(("POV: MEETING A LEBANESE CHRISTIAN","lb","\u271d\ufe0f"),("IN ISRAEL","il")),y0=318,px=40):
    """the white title card of his own reel DhV54H_hisX: black bold caps, small flags and symbols in the line. there from the first frame, gone before `end`"""
    if "title" not in _c:
        Z=2; ft=ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf",px*Z); em=ImageFont.truetype("C:/Windows/Fonts/seguiemj.ttf",round(px*.92*Z)); gap=round(px*.24*Z); lh=round(px*1.22*Z); d0=ImageDraw.Draw(Image.new("L",(9,9))); fw=round(px*1.12*Z); fh=round(px*.76*Z)
        ic=lambda q:fw if len(q)==2 and q.isalpha() else round(d0.textlength(q[0],font=em)); wd=[d0.textlength(r[0],font=ft)+sum(gap+ic(q) for q in r[1:]) for r in rows]; w=round(max(wd))+52*Z; h=lh*len(rows)+34*Z; assert w<=1000*Z,("title too wide",w/Z)
        S=Image.new("RGBA",(1080*Z,h+80*Z),(0,0,0,0)); x0=(1080*Z-w)//2; sh=Image.new("RGBA",S.size,(0,0,0,0)); ImageDraw.Draw(sh).rounded_rectangle([x0,44*Z,x0+w,46*Z+h],22*Z,fill=(0,0,0,70)); S=Image.alpha_composite(S,sh.filter(ImageFilter.GaussianBlur(9*Z))); d=ImageDraw.Draw(S); d.rounded_rectangle([x0,40*Z,x0+w,40*Z+h],22*Z,fill=(255,255,255,255))
        for i,r in enumerate(rows):
            x=540*Z-wd[i]/2; yc=40*Z+17*Z+lh*(i+.5); base=yc+px*.36*Z; d.text((x,base),r[0],font=ft,anchor="ls",fill=(0,0,0,255)); x+=d.textlength(r[0],font=ft)
            for q in r[1:]:
                x+=gap
                if len(q)==2 and q.isalpha():
                    g=Image.open(f"{H}/flags/{q}.png").convert("RGBA").resize((fw,fh),Image.LANCZOS); m=Image.new("L",(fw,fh),0); ImageDraw.Draw(m).rounded_rectangle([0,0,fw-1,fh-1],5*Z,fill=255); y=round(yc-fh/2); S.paste(g,(round(x),y),m); d.rounded_rectangle([round(x),y,round(x)+fw-1,y+fh-1],5*Z,outline=(0,0,0,60),width=Z)
                else: d.text((x,yc+px*.10*Z),q[0],font=em,anchor="lm",embedded_color=True)
                x+=ic(q)
        S=S.resize((1080,S.height//Z),Image.LANCZOS); _c["title"]=np.asarray(S).astype(np.float32); print("title card",w/Z,"x",h/Z,"y",y0,"to",y0+h/Z)
    c=_c["title"]; al=c[...,3:]/255*min(1,max(0,(end-f)/6)); G=F.copy(); T=G[y0-40:y0-40+len(c)]; T[:]=np.clip(T*(1-al)+c[...,2::-1]*al+.5,0,255).astype(np.uint8); return G
