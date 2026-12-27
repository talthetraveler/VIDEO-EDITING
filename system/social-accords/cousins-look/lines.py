"""Lines of one video -> caption chunks with frame times, sentences and speakers. Shared by the engine and by  python lines.py <project>  (prints the sentences to translate)."""
import sys,os,json,re,importlib.util; R="A:/CLAUDE WORK/The_Social_Accords/"
NAMES="Druze Israel Lebanon Jewish Jews Jew Muslim Muslims Christian Christians Islam God Hashem Allah Abraham Moses Muhammad Quran Bible Baruch Pakistan Pakistani Pakistanis Indian Indians Zionist Afghanistan Hezbollah Israeli Palestinian Middle East Ashraf Milwaukee Wisconsin Holocaust Shabbat Yemen Hebrew Ferrari Bukhara Uzbekistan Aharon Cohen Pope Francis Vatican Shlomo Amar Rabbi Jordan Sheikh Abdul Karim Khasawneh Jerusalem Ishmael Islamists Emily Tunisia Algeria Coke Ishmael".split(); LOW={n.lower():n for n in NAMES}; LOW.update({"i":"I","i'm":"I'm","i've":"I've","i'll":"I'll","neo-nazi":"neo-Nazi"})
KEEPLOW={"rabbi","east","middle","coke","god"}-{"god"}
def load(n):
    E=R+n+"/Edit_Project"; sp=importlib.util.spec_from_file_location("shots_"+n,E+"/shots.py"); m=importlib.util.module_from_spec(sp); sys.path.insert(0,E); sp.loader.exec_module(m); sys.path.pop(0); W=json.load(open(E+"/words.json",encoding="utf8")) if os.path.exists(E+"/words.json") else None; return E,m,W
def nice(ws,first):
    o=[]
    for k,w in enumerate(ws):
        b=re.sub(r"[^\w'’-]","",w).lower().replace("’","'"); p=w
        if b in LOW and not(b in KEEPLOW and w[0].islower()): i=w.lower().replace("’","'").find(b); p=w[:i]+LOW[b]+w[i+len(b):]
        elif re.sub(r"['’]s\W*$","",w.lower()) in LOW and b[-2:]=="'s": p=LOW[re.sub(r"['’]s\W*$","",w.lower())]+"'s"+re.sub(r".*['’]s","",w)
        if first and k==0: p=p[0].upper()+p[1:]
        o.append(p)
    return " ".join(o)
def shots(n):
    """[{id, dur, x, sent:[{chunks:[(text,start,end)], spk, last:bool}]}]  times are seconds inside the shot"""
    E,m,W=load(n); out=[]
    for q,x in enumerate(m.X):
        L=m.SAY.get(q+1,"") if hasattr(m,"SAY") else ""; ch=[]
        if W is not None and L.strip() and L!="x":
            P=L.split("|"); w=W.get(str(q+1),[]); spk=0
            for li,t in enumerate(P):
                if not t.strip(): spk+=1; continue
                ws=[a for a in w if a[3]==li]
                if ws: ch.append([[a[0] for a in ws],ws[0][1],ws[-1][2],spk,[(a[1],a[2]) for a in ws]])
        elif W is None or not hasattr(m,"SAY"):
            for a,b,c in m.CAPS.get(x[0],[]):
                off=x[5] if x[4] else x[2]; ps=[p.strip() for p in c.replace("\n"," / ").split(" / ") if p.strip()]; tot=sum(map(len,ps)) or 1; t=max(0,a-off); d=(min(b-off,x[3])-t)
                for p in ps:
                    e=t+d*len(p)/tot; ww=p.split(); cs=[0]
                    for w_ in ww: cs.append(cs[-1]+len(w_)+1)
                    ch.append([ww,t,e,0,[(t+(e-t)*cs[i_]/cs[-1],t+(e-t)*cs[i_+1]/cs[-1]) for i_ in range(len(ww))]]); t=e
        S=[]; first=True
        for k,(ws,a,b,s,tw) in enumerate(ch):
            new=not S or S[-1]["spk"]!=s or S[-1]["end"]
            if new: S.append(dict(spk=s,chunks=[],end=False)); first=True
            txt=nice(ws,first); first=False; nxt=ch[k+1] if k+1<len(ch) else None; stop=txt[-1] in ".?!…"
            if (nxt is None and not getattr(m,"RUNON",{}).get(x[0])) or (nxt and nxt[3]!=s):
                if not stop and txt[-1]!=",": txt+="."
                stop=True
            S[-1]["chunks"].append([txt,a,b,tw]); S[-1]["end"]=stop
        G=[]                      # long sentences: at most 3 chunks share one Arabic line
        for s in S:
            c=s["chunks"]; p=-(-len(c)//3); i=0
            for j in range(p): z=round(len(c)*(j+1)/p); G.append(dict(spk=s["spk"],chunks=c[i:z],q=c[-1][0].endswith("?"),sent=j==p-1)); i=z
        out.append(dict(id=x[0],dur=x[3],x=x,sent=G))
    return E,m,out
if __name__=="__main__":
    for n in sys.argv[1:]:
        print("=====",n)
        for s in shots(n)[2]:
            if s["sent"]: print(s["id"]," | ".join(f"{i+1}) "+" ".join(c[0] for c in g["chunks"]) for i,g in enumerate(s["sent"])))
