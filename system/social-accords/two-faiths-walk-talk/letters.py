import sys,os,json,html,subprocess,re; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from plan import *; from PIL import Image
P=os.path.dirname(os.path.abspath(__file__)).replace("\\","/"); FT="file:///C:/Users/taldo/Downloads/videos%20to%20edit/system/projects/ai-story-kit/tal/fonts/"
Y0,CH,COL=1040,400,5; cells=[]
J=[dict(en=e,ar=a) for _,e,a in CAP]+[dict(en="",ar=A1)]
G=[dict(k="exhi",t="EXCUSE ME",l=148,r=928,b=607,c=101,it=1),dict(k="exlo",t="EXCUSE ME",l=175,r=954,b=1273,c=101,it=1),dict(k="ram",t="RAMADAN",l=72,r=1015,b=645,c=134),dict(k="wedo",t="WE DO",l=82,r=452,b=456,c=68,se=1),dict(k="days",t="DAYS",l=125,r=563,b=322,c=124),dict(k="n30",t="30",l=146,r=931,b=812,c=436,g=1),dict(k="yom",t="YOM KIPPUR",l=60,r=1020,b=684,c=113),dict(k="youh",t="YOU HAVE",l=75,r=466,b=527,c=51,se=1)]
H='''<meta charset=utf8><style>@font-face{font-family:IV;src:url("%sInter.ttf");font-weight:100 900}@font-face{font-family:EG;src:url("%sEBGaramond-Italic.ttf");font-weight:400 800;font-style:italic}
html,body{margin:0;background:transparent}.c{position:absolute;overflow:hidden}.c span{position:absolute;white-space:pre;line-height:1;font-kerning:normal;font-optical-sizing:none;font-variation-settings:"opsz" 32}</style><body><script>
const J=%s,G=%s,MODE=%d,Y0=%d,CH=%d,COL=%d,SH="drop-shadow(5px 6px 7px rgba(0,0,0,.72)) drop-shadow(0 1px 3px rgba(0,0,0,.6))",K=document.createElement("canvas").getContext("2d");
function cell(i,w,h){const d=document.createElement("div");d.className="c";d.style.cssText=`left:${(i%%COL)*w}px;top:${Math.floor(i/COL)*h}px;width:${w}px;height:${h}px`;document.body.append(d);return d}
function put(d,t,o){ // o: fam wt size ls baseline(y in cell) x or center, color
 const s=document.createElement("span");s.style.cssText=`font-family:${o.f};font-weight:${o.w};font-size:${o.s}px;letter-spacing:${o.ls}px;color:${o.col};${o.it?"font-style:italic;":""}${o.rtl?"direction:rtl;-webkit-text-stroke:.35px #ffff14;":""}filter:${SH}`;
 for(const p of t.split("*").map((x,i)=>[x,i%%2])){if(!p[0])continue;const e=document.createElement("b");e.style.cssText="font-weight:inherit;"+(p[1]?"color:#ffba00":"");e.textContent=p[0];s.append(e)}
 d.append(s);const m=document.createElement("i");m.style.cssText="display:inline-block;width:0;height:0;vertical-align:baseline";s.append(m);const top=d.getBoundingClientRect().top;s.style.top="0px";const bl=m.getBoundingClientRect().bottom-top;m.remove();s.style.top=(o.b-bl)+"px";
 const w=s.getBoundingClientRect().width-(o.rtl?0:o.ls);s.style.left=(o.x!==undefined?o.x:o.cx-w/2)+"px";return s}
Promise.all([document.fonts.load("800 80px IV"),document.fonts.load("italic 800 80px IV"),document.fonts.load("italic 600 80px EG")]).then(()=>{
 if(!MODE)J.forEach((q,i)=>{const d=cell(i,1080,CH);let e=q.en,c=61,m=e.match(/^\\^(\\d+)/);if(m){c=+m[1];e=e.slice(m[0].length)}
  if(e){const s=c/.727;put(d,e,{f:"IV",w:850,s,ls:s*LSP,b:1219-Y0,cx:540,col:"#fff"})} if(q.ar)put(d,q.ar,{f:"'Segoe UI'",w:700,s:59,ls:0,b:1351-Y0,cx:540,col:"#ffff14",rtl:1})});
 else G.forEach((q,i)=>{const d=cell(i,1080,1400);const f=q.se?"EG":"IV",w=q.se?700:860,s=q.c/(q.se?.65:.727);K.font=`${q.it||q.se?"italic ":""}${w} ${s}px ${f}`;const n=K.measureText(q.t),nat=n.actualBoundingBoxRight+n.actualBoundingBoxLeft,ls=(q.r-q.l-nat)/(q.t.length-1);put(d,q.t,{f,w,s,ls,b:q.b,x:q.l+n.actualBoundingBoxLeft,col:q.se||q.g?"#ffba00":"#fff",it:q.it||q.se})})
 document.title="ok"})</script>'''
def shot(mode,n,w,h):
    r=-(-n//COL); t=(H%(FT,FT,json.dumps(J,ensure_ascii=False),json.dumps(G),mode,Y0,CH,COL)).replace("LSP",str(LS)); open(P+f"/cap/l{mode}.html","w",encoding="utf8").write(t); o=P+f"/cap/sheet{mode}.png"
    if os.path.exists(o): os.remove(o)
    subprocess.run(["C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe","--headless=new","--disable-gpu","--allow-file-access-from-files","--user-data-dir="+os.environ["TEMP"]+"/claude/dek/edge","--hide-scrollbars","--default-background-color=00000000","--force-device-scale-factor=1","--virtual-time-budget=6000",f"--window-size={COL*w},{r*h}","--screenshot="+o,"file:///"+P.replace(" ","%20")+f"/cap/l{mode}.html"],capture_output=True)
    im=Image.open(o).convert("RGBA"); print(mode,im.size); return [im.crop((i%COL*w,i//COL*h,(i%COL+1)*w,(i//COL+1)*h)) for i in range(n)]
LS=-.013
for i,c in enumerate(shot(0,len(J),1080,CH)): c.save(P+f"/cap/c{i:03d}.png")
for q,c in zip(G,shot(1,len(G),1080,1400)): c.save(P+f"/cap/{q['k']}.png")
import numpy as np
def bb(k,i=None):
    a=np.array(Image.open(P+f"/cap/{k}.png")).astype(int); m=(a[...,3]>200)&(a[...,:2].min(2)>150); y,x=np.where(m); return x.min(),y.min(),x.max(),y.max()
T={e:i for i,(f,e,a) in enumerate(CAP)}
for e,w in (("Thank you, brother.",760),("as we respect",540),("WE'RE *COUSINS*",674),("^101*TZEDAKA*",670),("^122*ZAKAH*",585),("^82HAVE?",354)):
    a=np.array(Image.open(P+f"/cap/c{T[e]:03d}.png")).astype(int)[:215]; y,x=np.where((a[...,3]>200)&(a[...,0]>150)); print(e,"width",x.max()-x.min(),"reel",w,"y",y.min()+Y0,y.max()+Y0)
a=np.array(Image.open(P+f"/cap/c{T['Thank you, brother.']:03d}.png")).astype(int)[230:]; y,x=np.where((a[...,3]>200)&(a[...,0]>150)); print("arabic x",x.min(),x.max(),"reel 348-737 y",y.min()+Y0+230,y.max()+Y0+230,"reel 1314-1363")
for q in G: print(q["k"],bb(q["k"]),(q["l"],q["r"],q["b"]))
