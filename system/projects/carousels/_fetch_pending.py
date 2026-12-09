# For each pending carousel: every spec photo that is not a valid image -> find its Commons file
# in SOURCES.md (same line as the local filename) -> fetch a STANDARD thumbnail size (1920/1280/960),
# the only sizes Wikimedia serves without 429/400. Honest UA, slow pacing.
import json,os,re,sys,time,hashlib,subprocess,urllib.parse
SL=sys.argv[1:]
def isimg(p):
    try: b=open(p,'rb').read(8); return b[:3]==b'\xff\xd8\xff' or b[:8]==b'\x89PNG\r\n\x1a\n'
    except: return False
UA="SocialAccordsCarousel/1.0 (research)"
for slug in SL:
    spec=json.load(open(f"{slug}/spec.json",encoding='utf8'))
    src=open(f"{slug}/SOURCES.md",encoding='utf8').read() if os.path.exists(f"{slug}/SOURCES.md") else ""
    for ph in [s['photo'] for s in spec['slides'] if 'photo' in s]:
        p=f"{slug}/{ph}"
        if isimg(p): continue
        base=os.path.basename(ph)
        name=None
        for line in src.splitlines():
            if base in line:
                m=re.search(r'commons\.wikimedia\.org/wiki/(?:File:|Special:FilePath/)(\S+?\.(?:jpe?g|png|tiff?))(?=\s|$|\)|,)',line,re.I) or re.search(r'File:\s*(.+?\.(?:jpe?g|png|tiff?))(?=[,;\s]|$)',line,re.I) or re.search(r'Commons "([^"]+?\.(?:jpe?g|png))"',line,re.I)
                if m: name=urllib.parse.unquote(m.group(1)).replace(' ','_'); break
        if not name: print("NOSRC",slug,base,flush=True); continue
        os.makedirs(os.path.dirname(p),exist_ok=True)
        h=hashlib.md5(name.encode()).hexdigest(); q=urllib.parse.quote(name,safe="()_-.,")
        ok=False
        for a in range(6):
            for w in (1920,1280,960):
                url=f"https://thumb.wikimedia.org/wikipedia/commons/thumb/{h[0]}/{h[:2]}/{q}/{w}px-{q}"
                if name.lower().endswith(('.tif','.tiff')): url+='.jpg'
                subprocess.run(["curl","-s","-A",UA,"-o",p,url])
                if isimg(p): ok=True; break
                time.sleep(2)
            if ok: break
            time.sleep(30)
        if not ok:
            # small originals have no thumb at those widths: try the original once
            subprocess.run(["curl","-s","-A",UA,"-o",p,f"https://upload.wikimedia.org/wikipedia/commons/{h[0]}/{h[:2]}/{q}"]); ok=isimg(p)
        print(("OK " if ok else "FAIL ")+slug+" "+base+" <- "+name,flush=True)
        if not ok and os.path.exists(p): os.remove(p)
        time.sleep(3)
print("DONE",flush=True)
