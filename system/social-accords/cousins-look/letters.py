"""python letters.py <key> : draws every caption, Arabic line and big word of one video in headless Edge -> cap/<key>/*.png"""
import sys,os,json,subprocess; HERE=os.path.dirname(os.path.abspath(__file__)).replace("\\","/"); sys.path.insert(0,HERE)
from plan import plan; from PIL import Image
key=sys.argv[1]; p=plan(key); D=f"{HERE}/cap/{key}"; os.makedirs(D,exist_ok=True); FT="file:///C:/Users/taldo/Downloads/videos%20to%20edit/system/projects/ai-story-kit/tal/fonts/"; COL=5
items=[]
for i,(a,b,t,d) in enumerate(p["caps"]): items.append(dict(k=f"e{i:03d}",t=t[2:] if t[:2]=="^H" else t,hook=t[:2]=="^H",kind="en"))
for i,(a,b,t,d) in enumerate(p["ar"]): items.append(dict(k=f"a{i:03d}",t=t,kind="ar"))
for i,(a,b,s,t,_) in enumerate(p["big"]): items+= [dict(k=f"b{i}",t=t,kind="big")]+([dict(k=f"s{i}",t=s,kind="small")] if s else [])
H='''<meta charset=utf8><style>@font-face{font-family:IV;src:url("%sInter.ttf");font-weight:100 900}@font-face{font-family:EG;src:url("%sEBGaramond-Italic.ttf");font-weight:400 800;font-style:italic}
html,body{margin:0;background:transparent}.c{position:absolute;overflow:hidden}.c span{position:absolute;white-space:pre;line-height:1;font-kerning:normal;font-optical-sizing:none;font-variation-settings:"opsz" 32}</style><body><script>
const J=%s,CH=%d,COL=5,SH="drop-shadow(5px 6px 7px rgba(0,0,0,.72)) drop-shadow(0 1px 3px rgba(0,0,0,.6))";
const mk=(d,t,o)=>{const s=document.createElement("span");s.style.cssText=`font-family:${o.f};font-weight:${o.w};font-size:${o.s}px;letter-spacing:${o.ls*o.s}px;color:${o.col};${o.it?"font-style:italic;":""}${o.rtl?"direction:rtl;-webkit-text-stroke:.35px #ffff14;":""}filter:${SH}`;
 t.split("*").forEach((x,i)=>{if(!x)return;const e=document.createElement("b");e.style.cssText="font-weight:inherit;"+(i%%2?"color:#ffba00":"");e.textContent=x;s.append(e)});d.append(s);return s};
const place=(d,s,b)=>{const m=document.createElement("i");m.style.cssText="display:inline-block;width:0;height:0;vertical-align:baseline";s.append(m);s.style.top="0px";const top=d.getBoundingClientRect().top,bl=m.getBoundingClientRect().bottom-top;m.remove();s.style.top=(b-bl)+"px";s.style.left=(540-s.getBoundingClientRect().width/2)+"px"};
const fit=(d,t,o,max,b)=>{let s=mk(d,t,o),w=s.getBoundingClientRect().width;if(w>max){s.remove();o.s*=max/w;s=mk(d,t,o)}place(d,s,b);return o.s};
Promise.all([document.fonts.load("850 80px IV"),document.fonts.load("italic 850 80px IV"),document.fonts.load("italic 700 80px EG")]).then(()=>{J.forEach((q,i)=>{const d=document.createElement("div");d.className="c";d.style.cssText=`left:${(i%%COL)*1080}px;top:${Math.floor(i/COL)*CH}px;width:1080px;height:${CH}px`;document.body.append(d);
 if(q.kind=="en")fit(d,q.t,{f:"IV",w:850,s:q.hook?139:83.9,ls:-.013,col:"#fff",it:q.hook},q.hook?900:968,120);
 if(q.kind=="ar"){const o={f:"'Segoe UI'",w:700,s:59,ls:0,col:"#ffff14",rtl:1};let s=mk(d,q.t,o),w=s.getBoundingClientRect().width;s.remove();if(w<=1160)fit(d,q.t,o,980,90);else{const a=q.t.split(" ");let k=1,bd=1e9;const c=document.createElement("canvas").getContext("2d");c.font="700 59px 'Segoe UI'";for(let j=1;j<a.length;j++){const m=Math.max(c.measureText(a.slice(0,j).join(" ")).width,c.measureText(a.slice(j).join(" ")).width);if(m<bd){bd=m;k=j}}o.s=54;fit(d,a.slice(0,k).join(" "),{...o},980,86);fit(d,a.slice(k).join(" "),{...o},980,152)}}
 if(q.kind=="big"){const o={f:"IV",w:860,s:285,ls:-.03,col:"#fff"};fit(d,q.t,o,960,360)}
 if(q.kind=="small")fit(d,q.t,{f:"EG",w:700,s:104,ls:0,col:"#ffba00",it:1},880,120)});document.title="ok"})</script>'''
def sheet(L,CH,n):
    f=f"{D}/_l{n}.html"; open(f,"w",encoding="utf8").write(H%(FT,FT,json.dumps(L,ensure_ascii=False),CH)); o=f"{D}/_sheet{n}.png"
    if os.path.exists(o): os.remove(o)
    r=-(-len(L)//COL); subprocess.run(["C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe","--headless=new","--disable-gpu","--allow-file-access-from-files","--user-data-dir="+os.environ["TEMP"]+f"/claude/dek/edge_{key}","--hide-scrollbars","--default-background-color=00000000","--force-device-scale-factor=1","--virtual-time-budget=6000",f"--window-size={COL*1080},{r*CH}","--screenshot="+o,"file:///"+f.replace(" ","%20")],capture_output=True)
    im=Image.open(o).convert("RGBA"); assert im.size==(COL*1080,r*CH),im.size
    for i,q in enumerate(L): c=im.crop((i%COL*1080,i//COL*CH,(i%COL+1)*1080,(i//COL+1)*CH)); assert c.getbbox(),("empty",q); c.save(f"{D}/{q['k']}.png",compress_level=1)
A=[q for q in items if q["kind"] in("en","ar","small")]; B=[q for q in items if q["kind"]=="big"]
for n,i in enumerate(range(0,len(A),100)): sheet(A[i:i+100],200,n)
if B: sheet(B,440,"b")
print(key,len(items),"drawn")
