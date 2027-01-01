#!/usr/bin/env python
"""Would Tal say this? Checks a script against how he really talks (his own finished travel videos, private index).
  python voice-check.py <storyboard.json | script.txt>      exit 1 = lines to rewrite
Measured 2027-01-02 on 224 narrated videos: median sentence 9 words, 3 in 4 under 17; opens with "So I", "I decided to".
It only catches what can be counted. Still say every line out loud in his rhythm before sending."""
import json,re,sys,collections
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]; KIT=ROOT/"assets/references/sidequester-kit/index/tal_footage_index.json"; CACHE=ROOT/"system/projects/_index/tal-vocab.json"
AI=["shared humanity","humanity","extremism","resilien","testament","little did i know","changed everything","the truth is","here's the thing","what happened next","in a world","it's not just","more than just","reminds us","a reminder","hope for","the human spirit","beacon","tapestry","unforgettable","profound","navigate","journey of","stand together","fight for it","complete strangers","share everything","and somehow","until today","for some reason","nothing prepared me","left me speechless","behind every","this is what"]
def vocab():
    if CACHE.exists(): return json.loads(CACHE.read_text("utf8"))
    if not KIT.exists(): return None
    R=[r for r in json.loads(KIT.read_text("utf8"))["records"] if r.get("tx")]
    c=collections.Counter(w for r in R for w in re.findall(r"[a-z']+",r["tx"].lower())); v={w:n for w,n in c.items() if n>=3}
    CACHE.write_text(json.dumps(v),"utf8"); return v
def check(lines,his=""):
    """his = text Tal wrote himself for this video: his own words are never "not his"."""
    V=vocab(); out=[]; own=set(re.findall(r"[a-z']+",his.lower()))
    for n,t in lines:
        low=t.lower().replace("’","'"); why=[f'AI phrase "{p}"' for p in AI if p in low]
        for s in re.split(r"(?<=[.!?])\s+",t):
            k=len(s.split())
            if k>20: why.append(f"{k} words in one breath (his normal is 9)")
        if V:
            odd=[w for w in re.findall(r"(?<![A-Za-z'])[a-z][a-z']{3,}",t.replace("’","'")) if w not in V and w not in own]
            if odd: why.append("words he never uses: "+", ".join(sorted(set(odd))))
        if re.search(r"[;—]",t): why.append("written punctuation, not speech")
        if why: out.append((n,t,why))
    starts=collections.Counter(t.split()[0].lower() for _,t in lines if t); 
    for w,c in starts.items():
        if c>max(4,len(lines)*.45): out.append(("all",w,[f'{c} lines start with "{w}"']))
    return out
if __name__=="__main__":
    p=Path(sys.argv[1]); raw=p.read_text("utf8")
    L=[(i+1,s["say"]) for i,s in enumerate(json.loads(raw)["shots"]) if s.get("say") and s.get("who")!="REAL"] if p.suffix==".json" else [(i+1,l.strip()) for i,l in enumerate(raw.splitlines()) if l.strip()]
    bad=check(L,json.loads(raw).get("his_words","") if p.suffix==".json" else "")
    for n,t,w in bad: print(f"{n}: {t}\n    -> {'; '.join(w)}")
    print(f"{len(L)} lines, {len(bad)} to rewrite"); sys.exit(bool(bad))
