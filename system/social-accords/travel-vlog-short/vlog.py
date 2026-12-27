"""python vlog.py <plan|sound|film|all> <key> : one travel-vlog short from shorts.py.
A shot: dict(c="0628", a=0.0, b=5.3, f=.5, z=1, say=[("T","What Tal says"),("X","what the other one says")])
 f = where the face sits across the picture (0..1): the frame then follows that face. hold=True keeps the frame still. z = closer. tr=[(t0,t1,"X","English words")] for other languages."""
import sys,os,json,glob,re,subprocess,difflib,cv2,numpy as np; from functools import lru_cache
P="A:/CLAUDE WORK/Protest_Israel/"; S="A:/NEW CAMERA FOOTAGE/PROTEST ISRAEL/"; SYS="C:/Users/taldo/Downloads/videos to edit/"; W,H=1080,1920; BAND=0; PH=H; cv2.setNumThreads(3); sys.stdout.reconfigure(encoding="utf8"); sys.path.insert(0,P)
src=lambda c: (glob.glob(P+f"turned/*_{c}_D.MP4")+glob.glob(S+f"*_{c}_D.MP4"))[0]; prox=lambda c: glob.glob(P+f"prox/*_{c}.mp4")[0]
@lru_cache(None)
def T(c):
    j=json.load(open(glob.glob(P+f"txt/*_{c}.json")[0],encoding="utf8")); e=P+f"en/{c}.json"
    if os.path.exists(e): j["words"]=json.load(open(e,encoding="utf8"))["words"]
    return j
nz=lambda w: re.sub(r"[^\w]","",w.lower())
def say(sh):
    """caption pieces with times: my wording, laid on the heard word times"""
    if "tr" in sh:
        R=[]
        for a,b,w,t in sh["tr"]:   # a long line becomes two or three, it never shrinks
            n=max(1,-(-len(t)//24)); W_=t.split(); q=[[]]
            for x in W_:
                if q[-1] and len(q)<n and len(" ".join(q[-1]+[x]))>len(t)/n+3: q.append([])
                q[-1].append(x)
            c=[" ".join(x) for x in q]; tot=sum(map(len,c)); u=a
            for x in c: v=u+(b-a)*len(x)/tot; R.append((u,v,w,x)); u=v
        return R
    G=[w for w in T(sh["c"])["words"] if sh["a"]-.25<(w[1]+w[2])/2<sh["b"]+.25]; L=[(q,w) for q,t in sh.get("say",[]) for w in t.split()]
    if not L: return []
    ts=[None]*len(L); m=difflib.SequenceMatcher(None,[nz(w) for _,w in L],[nz(g[0]) for g in G],autojunk=False)
    for i,j,n in m.get_matching_blocks():
        for k in range(n): ts[i+k]=[G[j+k][1],min(G[j+k][2],G[j+k][1]+.9)]
    known=[i for i,t in enumerate(ts) if t]
    if len(known)<.6*len(L): print("   !! only",len(known),"of",len(L),"words found in",sh["c"],sh["a"],[w for _,w in L][:8])
    for i,t in enumerate(ts):
        if t: continue
        a=max([k for k in known if k<i],default=None); b=min([k for k in known if k>i],default=None); t0=ts[a][1] if a is not None else sh["a"]+.05; t1=ts[b][0] if b is not None else min(sh["b"],t0+.3*(len(L)-(a if a is not None else -1)-1)); lo=a if a is not None else -1; hi=b if b is not None else len(L); u=(t1-t0)/max(1,hi-lo-1); ts[i]=[t0+u*(i-lo-1),t0+u*(i-lo)]
    for i in range(len(ts)): ts[i]=[max(ts[i][0],ts[i-1][0]+.04 if i else 0),ts[i][1]]
    for i in range(len(ts)): ts[i][1]=max(ts[i][0]+.08,min(ts[i][1],ts[i+1][0] if i+1<len(ts) else 1e9))
    C=[]; cur=[]
    def flush():
        if cur: C.append((ts[cur[0]][0],ts[cur[-1]][1],L[cur[0]][0]," ".join(L[k][1] for k in cur))); cur.clear()
    for i,(q,w) in enumerate(L):
        if cur and (L[cur[-1]][0]!=q or re.search(r"[.?!,]$",L[cur[-1]][1]) or len(cur)>=4 or sum(len(L[k][1])+1 for k in cur)+len(w)>22 or ts[i][0]-ts[cur[-1]][1]>.45): flush()
        cur.append(i)
    flush(); return C
def plan(key):   # band=420: a strip above the picture that belongs to the title
    global BAND,PH; from shorts import SH; s=SH[key]; BAND=s.get("band",0); PH=s.get("ph",H-BAND); f=0; shots=[]; caps=[]
    for sh in s["shots"]:
        n=int(round((sh["b"]-sh["a"])*30)); c=[(int(round((a-sh["a"])*30)),int(round((b-sh["a"])*30)),q,t) for a,b,q,t in say(sh)]; c=[(max(0,a),min(n,max(b,a+6)),q,t) for a,b,q,t in c if a<n]
        for i,(a,b,q,t) in enumerate(c):
            nx=c[i+1][0] if i+1<len(c) else n; b=nx if nx-b<14 else min(n,b+8); caps.append(dict(s=f+a,e=f+b,q=q,t=t,i=len(shots)))
        shots.append(dict(sh,f0=f,n=n)); f+=n
    # a word flash under .3 s joins its neighbour when both are from the same person
    out=[]
    for c in caps:
        if out and out[-1]["q"]==c["q"] and out[-1]["i"]==c["i"] and out[-1]["e"]>=c["s"]-2 and (c["e"]-c["s"]<10 or out[-1]["e"]-out[-1]["s"]<10) and len(out[-1]["t"])+len(c["t"])<27: out[-1]["t"]+=" "+c["t"]; out[-1]["e"]=c["e"]
        else: out.append(c)
    return dict(s,shots=shots,caps=out,end=f)
FD=lambda w,h: cv2.FaceDetectorYN.create("A:/tools/repos/ghost-editor/library/models/face_detection_yunet_2023mar.onnx","",(w,h),.6,.3,50)
def faces(c,a,b):
    """faces of a stretch, 6 looks a second: [(t,[(cx,cy,w,h)])] in fractions; kept on disk"""
    fn=P+f"faces/{c}.json"; os.makedirs(P+"faces",exist_ok=True); J=json.load(open(fn)) if os.path.exists(fn) else {}; v=cv2.VideoCapture(prox(c)); w,h=int(v.get(3)),int(v.get(4)); d=None; ks=[k for k in range(int(a*30)//5*5,int(b*30)+5,5)]; new=False; pos=-1
    for k in ks:
        if str(k) in J: continue
        if d is None: d=FD(w,h)
        if pos<0 or k-pos>40 or k<pos: v.set(1,k); pos=k
        while pos<k: v.grab(); pos+=1
        ok,im=v.read(); pos+=1; q=d.detect(im)[1] if ok else None; J[str(k)]=[] if q is None else [[round(float(x),4) for x in ((g[0]+g[2]/2)/w,(g[1]+g[3]/2)/h,g[2]/w,g[3]/h)] for g in q if g[3]>.06*h]; new=True
    if new: json.dump(J,open(fn,"w"))
    return [(k/30,J[str(k)]) for k in ks]
def path(sh):
    """(cx,cy) of the frame for every frame of the shot + lowest chin on screen"""
    i=T(sh["c"])["info"]; asp=i["w"]/i["h"]; z=sh.get("z",1); A=W/PH; cw=A/asp/z if asp>A else 1/z; ch=1/z if asp>A else asp/A/z; F=faces(sh["c"],sh["a"],sh["b"]); n=sh["n"]; f=sh.get("f"); cy0=sh.get("y")
    keys=f if isinstance(f,list) else None
    if keys: x=np.interp(np.arange(n)/30+sh["a"],[k[0] for k in keys],[k[1] for k in keys]); y=np.full(n,cy0 or .5)
    elif f is None and not sh.get("hold"): f=.5
    if not keys:
        last=f; X=[]; Y=[]; t=[]
        for tt,q in F:
            q=[g for g in q if abs(g[0]-last)<sh.get("reach",.16)]
            if q and not sh.get("hold"): g=min(q,key=lambda g:abs(g[0]-last)-.4*g[3]); last=.35*last+.65*g[0]; X.append(g[0]); Y.append(g[1]+.12*0+g[3]*.4); t.append(tt)
        fr=np.arange(n)/30+sh["a"]
        if len(X)<2: x=np.full(n,f); y=np.full(n,cy0 or .5)
        else:
            x=np.interp(fr,t,X); y=np.interp(fr,t,Y); k=int(sh.get("sm",24)); g=np.exp(-.5*(np.arange(-3*k,3*k+1)/k)**2); g/=g.sum(); x=np.convolve(np.pad(x,3*k,"edge"),g,"valid"); y=np.convolve(np.pad(y,3*k,"edge"),g,"valid")
            if x.max()-x.min()<.035: x[:]=np.median(x)
            x=x+sh.get("dx",0)
            if y.max()-y.min()<.06: y[:]=np.median(y)
            y=np.full(n,cy0) if cy0 else y+.05
    x=np.clip(x,cw/2,1-cw/2); y=np.clip(y,ch/2,1-ch/2); vis=[]
    for tt,q in F:
        k=min(max(int((tt-sh["a"])*30),0),n-1)
        for g in q:
            a=(g[0]-g[2]/2-(x[k]-cw/2))/cw*W; b=(g[0]+g[2]/2-(x[k]-cw/2))/cw*W; u=BAND+(g[1]-g[3]/2-(y[k]-ch/2))/ch*PH; d=BAND+(g[1]+g[3]/2-(y[k]-ch/2))/ch*PH
            if b>60 and a<W-60 and d-u>110: vis.append((k,a,u,b,d))
    return x,y,cw,ch,vis
def capy(p):
    """one caption height per shot: below every face that is on screen there, same height as the shot before when it fits"""
    last=BAND+int(PH*.84) if "ph" in p else 1330
    for i,sh in enumerate(p["shots"]):
        x,y,cw,ch,vis=path(sh); sh["path"]=(x,y,cw,ch); sh["vis"]=vis; C=[c for c in p["caps"] if c["i"]==i]
        if "cap_y" in p: Y=p["cap_y"]   # captions have their own place under a square picture
        elif "cap" in sh: Y=sh["cap"]
        else:
            def hit(Y): return sum(1 for k,a,u,b,d in vis if b>150 and a<930 and u<Y+25 and d>Y-85 and any(c["s"]-sh["f0"]-3<=k<=c["e"]-sh["f0"]+3 for c in C))
            top=p.get("title_y",250)-115 if p.get("title_y",250)>900 and sh["f0"]<int(p.get("title_s",6)*30) else (1700 if p.get("box") else 1600)   # never on the title
            if "ph" in p: lo,hi,best=BAND+int(PH*.62),BAND+PH-55,BAND+int(PH*.84)      # square: low on the picture, above its edge
            elif p.get("box"): lo,hi,best=1180,1690,1420      # tall picture under a title strip: everything sits lower
            else: lo,hi,best=1180,1600,1330
            Y=min([Q for Q in [last]+list(range(lo,hi,20)) if lo<=Q<=min(hi,top)],key=lambda Y:(hit(Y),abs(Y-best)*.2+abs(Y-last))) if C else last
            sh["hit"]=hit(Y)
        for c in C: c["y"]=Y
        last=Y
    return p
FT="file:///C:/Users/taldo/Downloads/videos%20to%20edit/system/projects/ai-story-kit/tal/fonts/"
def letters(p,key):
    from PIL import Image; D=P+f"cap/{key}"; os.makedirs(D,exist_ok=True); J=[dict(k=f"c{i}",t=c["t"],col="#ffba00" if c["q"]=="T" else "#fff",s=86) for i,c in enumerate(p["caps"])]+[dict(k=f"t{i}",t=t,col=p.get("title_col",["#fff"]*9)[i],s=p.get("title_px",74)) for i,t in enumerate(p["title"])]+[dict(k=f"e{i}",t=q[0],col=q[1],s=q[2]) for i,q in enumerate(p.get("cta",[]))]
    h='''<meta charset=utf8><style>@font-face{font-family:IV;src:url("%sInter.ttf");font-weight:100 900}html,body{margin:0;background:transparent}.c{position:absolute;overflow:hidden}.c span{position:absolute;white-space:pre;line-height:1;font-family:IV,"Segoe UI Emoji";font-weight:850;letter-spacing:-.013em;filter:drop-shadow(0 0 3px rgba(0,0,0,.85)) drop-shadow(4px 5px 7px rgba(0,0,0,.75))}</style><body><script>
const J=%s;document.fonts.load("850 80px IV").then(()=>{J.forEach((q,i)=>{const d=document.createElement("div");d.className="c";d.style.cssText=`left:${(i%%5)*1080}px;top:${Math.floor(i/5)*200}px;width:1080px;height:200px`;document.body.append(d);const s=document.createElement("span");s.textContent=q.t;s.style.color=q.col;s.style.fontSize=q.s+"px";d.append(s);let w=s.getBoundingClientRect().width;if(w>940){s.style.fontSize=q.s*940/w+"px"}
const m=document.createElement("i");m.style.cssText="display:inline-block;width:0;height:0;vertical-align:baseline";s.append(m);s.style.top="0px";const b=m.getBoundingClientRect().bottom-d.getBoundingClientRect().top;m.remove();s.style.top=(120-b)+"px";s.style.left=(540-s.getBoundingClientRect().width/2)+"px"})})</script>'''%(FT,json.dumps(J,ensure_ascii=False))
    f=D+"/_l.html"; open(f,"w",encoding="utf8").write(h); o=D+"/_s.png"; r=-(-len(J)//5)
    if os.path.exists(o): os.remove(o)
    subprocess.run(["C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe","--headless=new","--disable-gpu","--allow-file-access-from-files","--user-data-dir="+os.environ["TEMP"]+f"/claude/dek/edge_v{key}","--hide-scrollbars","--default-background-color=00000000","--force-device-scale-factor=1","--virtual-time-budget=6000",f"--window-size=5400,{r*200}","--screenshot="+o,"file:///"+f.replace(" ","%20")],capture_output=True); im=Image.open(o).convert("RGBA"); L={}
    for i,q in enumerate(J):
        x=np.array(im.crop((i%5*1080,i//5*200,i%5*1080+1080,i//5*200+200))); assert x[...,3].any(),q; yy=np.where(x[...,3].max(1)>0)[0]; x=x[yy[0]:yy[-1]+1].astype(np.float32); L[q["k"]]=(x[...,2::-1],x[...,3:]/255,int(yy[0])-120)
    return L
def box(p):
    """white title box with black text, a small flag INSIDE it ({il} in a title line); measured off Tal's screenshot, sits on the top edge of the square picture"""
    from PIL import Image,ImageDraw,ImageFont; Z=2; M=Image.new("RGBA",(W*Z,460*Z),(0,0,0,0)); d=ImageDraw.Draw(M); px=p.get("title_px",64)*Z; f=ImageFont.truetype(SYS+"system/projects/ai-story-kit/tal/fonts/Inter.ttf",px); f.set_variation_by_axes([32,720] if len(f.get_variation_axes())==2 else [720]); ls=p["title"]; fw,fh=px*.98,px*.70
    wd=[d.textlength(x.replace("{il}","").rstrip(),font=f)+((fw+px*.24) if "{il}" in x else 0) for x in ls]; ph=int(px*1.17); bw=max(wd)+44*Z; bh=ph*len(ls)+24*Z; b1=(BAND+22)*Z; b0=b1-bh; cx=W*Z/2; assert bw<(W-60)*Z,("title too wide",bw/Z)
    d.rounded_rectangle((cx-bw/2,b0,cx+bw/2,b1),radius=16*Z,fill=(255,255,255,255)); bl=(0,56,184,255)
    for i,x in enumerate(ls):
        y=b0+12*Z+ph*(i+.5); x0=cx-wd[i]/2; d.text((x0,y),x.replace("{il}","").rstrip(),font=f,fill=(8,8,8,255),anchor="lm")
        if "{il}" in x:
            x0=x0+wd[i]-fw; y0=y-fh*.5; d.rounded_rectangle((x0,y0,x0+fw,y0+fh),radius=4*Z,fill=(255,255,255,255),outline=(190,196,206,255),width=Z)
            for q in(.12,.73): d.rectangle((x0,y0+fh*q,x0+fw,y0+fh*(q+.15)),fill=bl)
            R_=fh*.19; c=(x0+fw/2,y0+fh/2)
            for s in(1,-1): v=[(c[0]+R_*np.sin(a)*s,c[1]-R_*np.cos(a)*s) for a in(0,2*np.pi/3,4*np.pi/3)]; d.line(v+[v[0],v[1]],fill=bl,width=3*Z//2)
    M=np.array(M.resize((W,460),Image.LANCZOS)).astype(np.float32); yy=np.where(M[...,3].max(1)>0)[0]; M=M[yy[0]:yy[-1]+1]; return M[...,2::-1],M[...,3:]/255,int(yy[0])
def back(F):
    """the same picture, big and blurred, behind the square"""
    c=(W-W*W//H)//2; B=cv2.resize(F[:,c:W-c],(54,96),interpolation=cv2.INTER_AREA); B=cv2.GaussianBlur(B,(0,0),3.2); return cv2.convertScaleAbs(cv2.resize(B,(W,H),interpolation=cv2.INTER_CUBIC),alpha=.8,beta=6)
def lay(F,L,base,al=1.):
    c,a,dy=L; y=base+dy; T_=F[y:y+len(c)]; q=a*al; T_[:]=(T_*(1-q)+c*q+.5).astype(np.uint8)
class Rd:
    def __init__(s,sh):
        i=T(sh["c"])["info"]; z=sh.get("z",1); w,h=i["w"],i["h"]; hh=min(h,int(np.ceil(PH*z/2)*2)) if w>h else min(h,int(np.ceil(W*z*h/w/2)*2)); ww=int(round(w*hh/h/2)*2); rw,rh=(hh,ww) if i["rot"]%180 else (ww,hh); s.w,s.h=ww,hh; tp={0:"",90:",transpose=2",-90:",transpose=1",180:",hflip,vflip",-180:",hflip,vflip",270:",transpose=1",-270:",transpose=2"}[i["rot"]]
        s.p=subprocess.Popen(["ffmpeg","-v","error","-hwaccel","cuda","-hwaccel_output_format","cuda","-noautorotate","-ss",f"{sh['a']:.3f}","-i",src(sh["c"]),"-map","0:v:0","-vf",f"scale_cuda={rw}:{rh}:format=yuv420p,hwdownload,format=yuv420p,fps=30{tp},scale=in_color_matrix=bt709:out_color_matrix=bt709,format=bgr24","-f","rawvideo","-"],stdout=subprocess.PIPE); s.l=None
    def rd(s):
        b=s.p.stdout.read(s.w*s.h*3)
        if len(b)==s.w*s.h*3: s.l=np.frombuffer(b,np.uint8).reshape(s.h,s.w,3)
        return s.l
    def end(s): s.p.stdout.close(); s.p.kill()
def film(key,only=None):
    p=capy(plan(key)); L=letters(p,key); TB=box(p) if p.get("box") else None; os.makedirs(P+f"out/{key}",exist_ok=True); o=P+f"out/{key}/pic.mp4"; te=int(p.get("title_s",6)*30); ty=p.get("title_y",250)
    out=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s","1080x1920","-r","30","-i","-","-vf","scale=out_color_matrix=bt709:out_range=tv,format=yuv420p","-c:v","libx264","-preset","fast","-crf","16","-maxrate","30M","-bufsize","60M","-g","60","-threads","4","-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709","-color_range","tv",o],stdin=subprocess.PIPE)
    for i,sh in enumerate(p["shots"]):
        R=Rd(sh); x,y,cw,ch=sh["path"]; cs=[(j,c) for j,c in enumerate(p["caps"]) if c["i"]==i]
        for k in range(sh["n"]):
            I=R.rd(); assert I is not None,("no picture",sh["c"]); f=sh["f0"]+k; q=cw*R.w/W; l=(x[k]-cw/2)*R.w; u=(y[k]-ch/2)*R.h
            F=cv2.warpAffine(I,np.array([[q,0,l+(q-1)/2],[0,q,u+(q-1)/2]]),(W,PH),flags=(cv2.INTER_CUBIC if q<1 else cv2.INTER_LINEAR)|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE)
            if p.get("blur"): G=back(F); G[BAND:BAND+PH]=F; F=G
            elif BAND: F=np.vstack([np.full((BAND,W,3),12,np.uint8),F]+([np.full((H-BAND-PH,W,3),12,np.uint8)] if H>BAND+PH else []))
            for j,c in cs:
                if c["s"]<=f<c["e"]: lay(F,L[f"c{j}"],c["y"])
            if p.get("box"): lay(F,TB,0)
            elif f<te:
                for j in range(len(p["title"])): lay(F,L[f"t{j}"],ty+j*p.get("title_px",74)*84//74,min(1,(te-f)/8))
            if sh.get("cta"):          # the ask at the end, over a shot without words
                for j,q in enumerate(p["cta"]): lay(F,L[f"e{j}"],q[3],min(1,(k+1)/5))
            out.stdin.write(F.tobytes())
        R.end()
    out.stdin.close(); out.wait(); print(key,"picture done",p["end"]/30)
def sound(key):
    import soundfile as sf; p=plan(key); SR=48000; N=int(p["end"]/30*SR); V=np.zeros(N); D=P+f"snd/{key}"; os.makedirs(D,exist_ok=True); os.makedirs(P+f"out/{key}",exist_ok=True); PAD=1.0; J=[]; rms=lambda x:float(np.sqrt((x**2).mean())+1e-9)
    for sh in p["shots"]:
        t=f"{D}/{sh['c']}_{sh['a']:.2f}_{sh['b']:.2f}"; sh["w"]=t
        if not os.path.exists(t+".dn.wav"):
            y=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-ss",f"{max(0,sh['a']-PAD):.3f}","-t",f"{sh['b']-sh['a']+2*PAD+.2:.3f}","-i",src(sh["c"]),"-map","0:a:0","-ac","1","-ar","48000","-f","f32le","-"],capture_output=True).stdout,np.float32); lead=int((PAD-min(PAD,sh["a"]))*SR); y=np.r_[np.zeros(lead,np.float32),y]; n=int((sh["b"]-sh["a"]+2*PAD)*SR); y=np.r_[y,np.zeros(max(0,n-len(y)),np.float32)][:n]; sf.write(t+".wav",y,SR,subtype="PCM_16"); J+=[t+".wav",t+".dn.wav",str(p.get("clean",12))]
    if J: subprocess.run([SYS+"system/tools/venv-dpdfnet/Scripts/python.exe",SYS+"system/scripts/dpdfnet-clean.py"]+J,check=True,capture_output=True)
    fd=int(.015*SR); LOUD=10**(-17/20); mixr=p.get("raw",.35)
    for i,sh in enumerate(p["shots"]):
        r,c=sf.read(sh["w"]+".wav")[0],sf.read(sh["w"]+".dn.wav")[0]; n=min(len(r),len(c)); C=[q for q in p["caps"] if q["i"]==i]; m=sh.get("raw",mixr if C else 1.); y=m*r[:n]+(1-m)*c[:n]; u=int(PAD*SR)-fd; n=int(sh["n"]/30*SR)+2*fd; z=y[u:u+n].copy(); z=np.r_[z,np.zeros(max(0,n-len(z)))]
        def loud(a,b):
            x=z[int(a*SR)+fd:int(b*SR)+fd]; k=int(.05*SR); x=x[:len(x)//k*k]
            if len(x)<k: return LOUD
            q=np.sqrt((x.reshape(-1,k)**2).mean(1))+1e-9; return float(np.sqrt((q[q>q.max()*.3]**2).mean()))
        if not C: g=np.full(n,min(4,10**(p.get("crowd",-24)/20)/rms(z)))
        else:
            B=[]                       # runs of one speaker get one level each
            for q in C:
                a,b=(q["s"]-sh["f0"])/30,(q["e"]-sh["f0"])/30
                if B and B[-1][2]==q["q"] and a-B[-1][1]<.6: B[-1][1]=b
                else: B.append([a,b,q["q"]])
            xs,ys=[],[]
            for h,(a,b,_) in enumerate(B): v=float(np.clip(LOUD/loud(a,b),.25,6)); xs+=[a-.02 if h else -1,b]; ys+=[v,v]
            g=np.interp(np.arange(n)/SR,xs,ys)
        w=np.ones(n); w[:2*fd]=np.linspace(0,1,2*fd); w[-2*fd:]=np.linspace(1,0,2*fd); z=z*g*w*10**(sh.get("db",0)/20); o=int(sh["f0"]/30*SR)-fd; z=z[-o:] if o<0 else z; o=max(o,0); z=z[:N-o]; V[o:o+len(z)]+=z
    f=P+f"out/{key}/"; q=int(.25*SR); V[-q:]*=np.linspace(1,0,q); sf.write(f+"raw.wav",V.astype(np.float32),SR,subtype="FLOAT"); lufs=lambda x:float(re.findall(r"I:\s+(-?[\d.]+) LUFS",subprocess.run(["ffmpeg","-hide_banner","-nostats","-i",x,"-af","ebur128","-f","null","-"],capture_output=True,text=True).stderr)[-1]); g=-14-lufs(f+"raw.wav")
    for _ in range(5):
        subprocess.run(["ffmpeg","-v","error","-y","-i",f+"raw.wav","-af",f"highpass=f=80,volume={g:.2f}dB,alimiter=limit=0.82:attack=3:release=60:level=false","-ac","2","-ar","48000",f+"mix.wav"],check=True); l=lufs(f+"mix.wav")
        if abs(-14-l)<.3: break
        g+=-14-l
    print(key,"sound done, loudness",l)
def join(key):
    f=P+f"out/{key}/"; n=plan(key)["file"]; import pops; q=pops.fixwav(f+"mix.wav"); print(key,"pops repaired",q); subprocess.run(["ffmpeg","-v","error","-y","-i",f+"pic.mp4","-i",f+"mix.wav","-map","0:v","-map","1:a","-c:v","copy","-c:a","aac","-b:a","256k","-movflags","+faststart",f+n+"_REVIEW.mp4"],check=True); d=plan(key)["end"]/30; r=int(min(3000,26*8192/d-150)); subprocess.run(["ffmpeg","-v","error","-y","-i",f+n+"_REVIEW.mp4","-vf","scale=720:1280:flags=lanczos","-c:v","libx264","-preset","medium","-crf","23","-maxrate",f"{r}k","-bufsize",f"{2*r}k","-threads","4","-pix_fmt","yuv420p","-c:a","aac","-b:a","128k","-movflags","+faststart",f+n+"_preview.mp4"],check=True); print(key,"READY",round(d,1),"s",round(os.path.getsize(f+n+"_preview.mp4")/1e6,1),"MB")
def look(key):
    """a quick sheet from the small previews: start, middle and end of every shot in its frame, with the caption line drawn"""
    p=capy(plan(key)); R=[]
    for i,sh in enumerate(p["shots"]):
        x,y,cw,ch=sh["path"]; v=cv2.VideoCapture(prox(sh["c"])); pw,ph=v.get(3),v.get(4); r=[]
        for k in (1,sh["n"]//2,sh["n"]-2):
            v.set(1,int(sh["a"]*30)+k); ok,I=v.read(); 
            if not ok: I=np.zeros((int(ph),int(pw),3),np.uint8)
            q=cw*pw/200; bh=round(BAND/H*356); ih=round(PH/H*356); F=cv2.warpAffine(I,np.array([[q,0,(x[k]-cw/2)*pw],[0,q,(y[k]-ch/2)*ph]]),(200,ih),flags=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP); F=np.vstack([np.zeros((bh,200,3),np.uint8),F,np.zeros((356-bh-ih,200,3),np.uint8)]); c=[c for c in p["caps"] if c["s"]<=sh["f0"]+k<c["e"]]
            if sh["f0"]+k<int(p.get("title_s",6)*30):
                u=(p.get("title_y",250)-60)/H*356; cv2.rectangle(F,(15,int(u)),(185,int(u+148/H*356)),(255,255,255),1)
            if c: cv2.putText(F,re.sub(r"[^\x20-\x7e]","?",c[0]["t"]),(8,int(c[0]["y"]/H*356)),0,.42,(0,186,255) if c[0]["q"]=="T" else (255,255,255),1,cv2.LINE_AA)
            r.append(F)
        r=np.hstack(r); cv2.putText(r,f"{i} {sh['c']} {sh['f0']/30:.1f}s"+(f" HIT{sh['hit']}" if sh.get("hit") else ""),(4,14),0,.45,(0,255,255),1,cv2.LINE_AA); R.append(np.hstack([r,np.zeros((356,6,3),np.uint8)]))
    while len(R)%3: R.append(np.zeros_like(R[0]))
    cv2.imwrite(P+f"look_{key}.jpg",np.vstack([np.hstack(R[i:i+3]) for i in range(0,len(R),3)]),[1,82]); print(key,p["end"]/30,"s",len(p["shots"]),"shots")
    for c in p["caps"]: print(f"{c['s']/30:6.2f}-{c['e']/30:6.2f} {c['q']} {c['t']}")
if __name__=="__main__":
    m,k=sys.argv[1:3]
    if m=="look": look(k)
    if m in("sound","all"): sound(k)
    if m in("film","all"): film(k)
    if m in("join","all"): join(k)
