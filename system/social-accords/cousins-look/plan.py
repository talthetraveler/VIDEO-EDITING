"""plan(key) -> everything the picture, lettering and sound need: punch-in pieces, caption chunks, Arabic lines, big words, flashes. All times in frames of the finished film."""
import sys,os,json,re,numpy as np; HERE=os.path.dirname(os.path.abspath(__file__)).replace("\\","/"); sys.path.insert(0,HERE)
from specs import S; from lines import shots,R; from PIL import ImageFont
FT="C:/Users/taldo/Downloads/videos to edit/system/projects/ai-story-kit/tal/fonts/Inter.ttf"; _f=ImageFont.truetype(FT,84); _f.set_variation_by_axes([32,850] if len(_f.get_variation_axes())==2 else [850])
wid=lambda t:_f.getlength(t)*.985
LOOSE=set("a an the and or but to of in on at for from with is are was were be my your his her our their that this so if as by not i we you it don't can i'm it's".split()); FPS=30; CAPT=.600; ARABIC=False          # Tal, 27 Dec 2026: no Arabic captions
GOLD={}
for w in "peace love lebanon israel pakistan jihadist neo-nazi druze muslim muslims jewish jew jews god brother brothers cousins family kindness hate shabbat charity goodness islam humanity happy safe lebanese christian mission blessing abraham poor hungry angel trumpet broom profession yemen hope respect dream 78 40 26 100% home grateful swastika holocaust religion".split(): GOLD[w]=1
def split(ch):
    """phrases of one sentence -> captions of 1-5 words, one row, on screen long enough to read"""
    W=[]; B=set()
    for c in ch:
        for t,(a,b) in zip(c[0].split(),c[3]): W.append((t,a,b))
        B.add(len(W))
    n=len(W); c_=lambda i:W.__setitem__(i,(W[i][0]+",",)+W[i][1:]) if W[i][0][-1].isalpha() else None; lo=[re.sub(r"\W+$","",w[0]).lower() for w in W]
    if n>1:                       # the commas a person would write
        if lo[0] in "yes yeah wait hi hey well listen look oh man yo sorry hello".split() and not(lo[0]=="look" and lo[1] in("at","like")) and not(lo[0]=="oh" and lo[1]=="my"): c_(0)
        if lo[0]=="no" and lo[1] not in("money","one"): c_(0)
        for i in range(n-1):
            if lo[i]=="no" and lo[i+1]=="no": c_(i)
            if i and lo[i]=="me" and lo[i-1]=="excuse": c_(i)
            if lo[i]=="sorry" and i: c_(i)
        if lo[-1] in("man","bro","brother") and lo[-2] not in "that a the jewish this same good my your is are be".split(): c_(n-2)
        if lo[-1]=="brother" and n>2 and lo[-2]=="my" and lo[-3] in("here",): c_(n-3)
    best=[(0,None)]+[(1e9,None)]*n
    for j in range(1,n+1):
        for i in range(max(0,j-6),j):
            t=" ".join(w[0] for w in W[i:j]); w=wid(t)
            if w>1000 and j-i>1: continue
            end=W[j][1] if j<n else W[j-1][2]+.35; d=end-W[i][1]; last=re.sub(r"\W+$","",W[j-1][0]).lower()
            c=best[i][0]+1.1+max(0,.62-d)*14+(1.2 if j-i>5 else 0)+(0 if j in B else 1.3)+(1.6 if j<n and last in LOOSE else 0)+(2.6 if j-i==1 and n>1 and not(W[i][0][-1] in '.?!') else 1.8 if j-i==1 and n>1 and i else 0)+(0 if w<950 else 1)+(2 if j<n and any(W[k][0][-1] in ".?!," for k in range(i,j-1)) else 0)
            if c<best[j][0]: best[j]=(c,i)
    o=[]; j=n
    while j: i=best[j][1]; o.append((" ".join(w[0] for w in W[i:j]),W[i][1],W[j-1][2])); j=i
    return o[::-1]
def plan(key):
    sp=S[key]; E,m,SH=shots(sp["base"]); FC=json.load(open(HERE+"/faces/"+sp["base"]+".json")); AR={l.split(" ",1)[0]:l.split(" ",1)[1].split("|") for l in sp["ar"].strip().split("\n")}
    hdr=key in("Hava","Holocaust"); srcw={"Rabbi":360}.get(key,2160 if hdr else 720); f0=0; out=dict(E=E,m=m,spec=sp,shots=[],caps=[],ar=[],big=[],quiet=[],hdr=hdr,at={}); lastg=-99; lev="t"; bigs={(b[0],b[1]):b for b in sp["big"]}
    for s in SH:
        i,x=s["id"],s["x"]; N=int(round(s["dur"]*FPS)); out["at"][i]=f0; G=s["sent"]; keep=sp.get("keep") or i in sp.get("intact",()) or not G or i in("S10","S11") and key in("Druze","Hava")
        bz=max(p[1] for p in x[6]) if x[6] else 1; zcap=max(1,min(sp.get("zmax",1.75)/(bz if not hdr else 1),2.2)); F=FC[i]
        # ---- cut points: a new framing on a new sentence
        P=[[0,N,G[0] if G else None,[0]]]
        if not keep:
            for k in range(1,len(G)):
                c=int(round((max(G[k-1]["chunks"][-1][2],G[k]["chunks"][0][1]-.10))*FPS)); p=P[-1]; need=36 if G[k-1]["sent"] else 96
                if (i,k+1) in bigs or (i,k) in bigs: need=min(need,30)
                if c-p[0]>=need and N-c>=36: p[1]=c; P.append([c,N,G[k],[k]])
                else: p[3].append(k)
        Q=[]
        for a,b,g,ks in P:
            fr=[(f,sorted([q for q in v if q[4]>.72 and .62<q[2]*1080/(q[3]*1920)<1.05],key=lambda q:-q[3])) for f,v in F if a-5<=f<=b+5]; big=[k for k in ks if (i,k+1) in bigs]; al=[v[0] for f,v in fr if v]; z,cx,cy=1.,.5,.5
            two=np.mean([len(v)>1 and v[1][3]>.62*v[0][3] and v[1][3]>.07 for f,v in fr])>.4 if fr else False
            if two and not keep:
                un=[(min(p[0] for p in v[:2]),min(p[1] for p in v[:2]),max(p[0]+p[2] for p in v[:2]),max(p[1]+p[3] for p in v[:2])) for f,v in fr if len(v)>1]; mx=float(np.median([(q[0]+q[2])/2 for q in un])); my=float(np.median([(q[1]+q[3])/2 for q in un])); pz=Q[-1][2] if Q else 9
                if pz<1.12:
                    for q in np.arange(min(1.5,zcap),1.13,-.04):
                        w=1/q; l=min(max(mx-w/2,0),1-w); u=min(max(my-.4*w,0),1-w)
                        if np.mean([(p[0]-l)/w>.02 and (p[2]-l)/w<.98 and (p[1]-u)/w>.05 and (p[3]-u)/w<CAPT-.012 for p in un])>=.93: z,cx,cy=float(q),l+w/2,u+w/2; break
            elif not keep and al and len(al)>=.6*len(fr):
                h=float(np.median([q[3] for q in al])); mx=float(np.median([q[0]+q[2]/2 for q in al])); my=float(np.median([q[1]+q[3]/2 for q in al])); ask=G[ks[0]]["q"]
                order=["w"] if big else (["w","m"] if ask else (["t","m"] if lev!="t" else ["m","w"])); tg=dict(w=.135,m=.19,t=.255); pz=Q[-1][2] if Q else 0
                def fit(z0):
                    q=max(1.,min(z0,zcap))
                    while q>1.01:
                        w=1/q; ey=.47 if big else .40; l=min(max(mx-w/2,0),1-w); u=min(max(my-ey*w,0),1-w); ok=np.mean([(p[0]-l)/w>.03 and (p[0]+p[2]-l)/w<.97 and (p[1]-u)/w>.05 and (p[1]+p[3]-u)/w<CAPT-.012 for p in al])
                        if ok>=.93: return q,l+w/2,u+w/2
                        q-=.04
                    return 1.,.5,.5
                for lv in order+[l for l in "tmw" if l not in order]:
                    z,cx,cy=fit(tg[lv]/h)
                    if not pz or max(z/pz,pz/z)>=1.14: break
                else: z,cx,cy=(Q[-1][2:5] if Q else (1.,.5,.5))
                lev=lv
            w=1/z; ch=[(p[1]+p[3]-(cy-w/2))/w for f,v in fr for p in v[:2] if p[3]>.05 and p[3]*z>.09 and 0<(p[0]+p[2]/2-(cx-w/2))/w<1]; low=float(np.percentile(ch,85)) if ch else 0; dy=int(np.clip((low+.018-CAPT)*1920,0,300))
            if Q and abs(z-Q[-1][2])<.02 and abs(cx-Q[-1][3])<.02 and abs(cy-Q[-1][4])<.02: Q[-1][1]=b; Q[-1][5]=max(Q[-1][5],dy)
            else: Q.append([a,b,z,cx,cy,dy])
        if keep and Q: d=max(q[5] for q in Q); [q.__setitem__(5,d) for q in Q]
        if key=="Holocaust": [q.__setitem__(5,0 if q[5]<60 else q[5]) for q in Q]
        out["shots"].append(dict(id=i,x=x,n=N,f0=f0,pieces=Q,intact=i in sp.get("intact",()),sent=G))
        DY=lambda f:next((q[5] for q in Q if q[0]<=f<q[1]),Q[-1][5])
        # ---- captions
        for k,g in enumerate(G):
            C=split(g["chunks"]); st=int(round(C[0][1]*FPS)); nx=G[k+1]["chunks"][0][1] if k+1<len(G) else 99; en=int(min(N,round(min(C[-1][2]+.45,nx-.02)*FPS))); b=bigs.get((i,k+1)); T=[int(round(c[1]*FPS)) for c in C]+[en]
            d=max(DY(st),DY(max(st,en-1))); cover=set(re.findall(r"[\w'%]+",((b[2]+" "+b[3]) if b else "").lower()))
            for j,c in enumerate(C):
                t=c[0]; a,z=max(0,T[j]-1),T[j+1]-(1 if j+1<len(C) else 0)
                if j+1==len(C): z=en
                if z-a<4: continue
                if b and not (set(re.findall(r"[\w'%]+",t.lower()))-cover-{"26","years","we","believe","in","yeah"}): continue
                hook=sp.get("hook") and f0+a<90 and t.lower().startswith("excuse me") and not out.get("hooked")
                if hook: out["hooked"]=1; out["caps"].append((f0+a,f0+z,"^H"+sp["hook"],d)); continue
                for w in t.split():
                    q=re.sub(r"^\W+|[^\w%]+$","",w).lower()
                    if q in GOLD and f0+a-lastg>75 and key!="Holocaust": t=t.replace(w,"*"+w.rstrip(".,?!")+"*"+w[len(w.rstrip(".,?!")):],1); lastg=f0+a; break
                out["caps"].append((f0+a,f0+z,t,d))
            out["ar"].append((f0+max(0,st-1),f0+en,AR[i][k],d))
            if b:                 # the big words land when they are said
                ws=[(re.sub(r"[^\w%']","",t).lower(),a) for c in g["chunks"] for t,(a,_) in zip(c[0].split(),c[3])]; sm,bg=b[2].lower().split(),b[3].lower().split(); full=sm+bg; lst=[w for w,_ in ws]
                h=next((q for q in range(len(ws)) if lst[q:q+len(full)]==full),None); h=h if h is not None else next((q for q in range(len(ws)) if lst[q]==bg[0]),0); t0=max(0,int(ws[h][1]*FPS)-2); t0=max(st,min(t0,min(N,en+8)-42)); out["big"].append((f0+t0,f0+min(N,max(en+8,t0+40),t0+84),b[2],b[3],i))
            if (i,k+1) in sp["quiet"]: out["quiet"].append(((f0+st)/FPS-.15,(f0+en)/FPS+.1))
        f0+=N
    if not ARABIC: out["ar"]=[]
    for L in ("caps","ar"):          # never two lines on top of each other
        q=out[L]; out[L]=[(a,min(b,q[n+1][0]) if n+1<len(q) else b,*r) for n,(a,b,*r) in enumerate(q)]
    out["end"]=f0; out["leak"]=out["at"][sp["leak"]]; return out
if __name__=="__main__":
    for k in sys.argv[1:] or S:
        p=plan(k); L=[q[1]-q[0] for s in p["shots"] for q in s["pieces"]]; print(f"== {k}: {p['end']/30:.1f}s, {len(L)} shots, middle {np.median(L)/30:.1f}s longest {max(L)/30:.1f}s, captions {len(p['caps'])}, short<.4s {sum(b-a<12 for a,b,_,_ in p['caps'])}, moved down {sum(d>0 for *_,d in p['caps'])}, widest {max(wid(t.replace('*','')) for _,_,t,_ in p['caps']):.0f}")
        if len(sys.argv)==2:
            for s in p["shots"]: print(s["id"]," ".join(f"[{a/30:.1f}-{b/30:.1f} x{z:.2f} {cx:.2f},{cy:.2f} dy{d}]" for a,b,z,cx,cy,d in s["pieces"]))
            print(" / ".join(c[2] for c in p["caps"]))
