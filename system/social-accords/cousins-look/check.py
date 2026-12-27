"""python check.py <key> : looks at the finished video. Captions on faces, black/stuck frames, and what a transcriber hears in it compared with the lines it should have. Writes ck_<key>.jpg"""
import sys,os,re,json,subprocess,uuid,urllib.request,difflib,cv2,numpy as np; HERE=os.path.dirname(os.path.abspath(__file__)).replace("\\","/"); sys.path.insert(0,HERE); cv2.setNumThreads(2)
from plan import plan,R,wid; key=sys.argv[1]; p=plan(key); V=f"{R}{p['spec']['new']}/{p['spec']['new']}_preview.mp4"
D=cv2.FaceDetectorYN.create("A:/tools/repos/ghost-editor/library/models/face_detection_yunet_2023mar.onnx","",(360,640),.75,.3,50)
c=cv2.VideoCapture(V); n=int(c.get(7)); print(f"== {key}: {n} frames, planned {p['end']+54}"); want={}
for a,b,t,d in p["caps"]:
    for f in {a+2,(a+b)//2,b-2}: want.setdefault(f,[]).append((t,d))
mids=sorted({s["f0"]+(q[0]+q[1])//2 for s in p["shots"] for q in s["pieces"]}|{min(p["leak"],n-1)}|{b[0]+14 for b in p["big"]}|{p["end"]+30}); bad=[]; dark=[]; same=0; prev=None; run=[]; T=[]
for f in range(n):
    ok=c.grab()
    if not ok: print("ends at",f); break
    if f%3==0 or f in want or f in mids:
        _,im=c.retrieve(); g=cv2.resize(cv2.cvtColor(im,6),(90,160)); 
        if g.mean()<14 and f<p["end"]: dark.append(round(f/30,1))
        if f%3==0:
            if prev is not None and np.abs(g.astype(int)-prev).mean()<.12 and f<p["end"]: same+=1; run.append(round(f/30,1))
            prev=g.astype(int)
        if f in want:
            _,q=D.detect(cv2.resize(im,(360,640),interpolation=cv2.INTER_AREA))
            for t,d in want[f]:
                w=min(wid(t.replace("*","").replace("^H","")),970)/3; y0,y1=(1219-62+d)/3,(1219+16+d)/3
                for x in ([] if q is None else q):
                    X,Y,W,H=x[:4]
                    if H>40 and min(Y+H,y1)-max(Y,y0)>5 and min(X+W,180+w/2)-max(X,180-w/2)>8: bad.append((round(f/30,1),t[:22],int(Y+H-y0)*3))
        if f in mids: m=cv2.resize(im,(162,288),interpolation=cv2.INTER_AREA); cv2.putText(m,f"{f/30:.1f}",(3,13),0,.42,(0,255,255),1); T.append(m)
print("captions touching a face:",len(bad),bad[:14]); print("dark:",dark[:5],"stuck:",same,run[:8])
k=12; T+=[np.zeros((288,162,3),np.uint8)]*(-len(T)%k); cv2.imwrite(f"{HERE}/ck_{key}.jpg",np.vstack([np.hstack(T[i:i+k]) for i in range(0,len(T),k)]),[1,85])
if key!="none":
    tmp=os.environ["TEMP"].replace("\\","/")+f"/claude/dek/ck_{key}.mp3"; subprocess.run(["ffmpeg","-v","error","-y","-i",V,"-ac","1","-ar","16000","-b:a","48k",tmp],check=True); kk=[l.split("=",1)[1].strip().strip('"') for l in open("C:/Users/taldo/Downloads/videos to edit/system/.env",encoding="utf8") if l.startswith("GROQ_API_KEY")][0]; b=uuid.uuid4().hex
    body=b"".join([f'--{b}\r\nContent-Disposition: form-data; name="{x}"\r\n\r\n{v}\r\n'.encode() for x,v in (("model","whisper-large-v3-turbo"),("response_format","verbose_json"))+((("language","he"),) if key in("Trumpet","Hava","Holocaust") else (("language","en"),))])+f'--{b}\r\nContent-Disposition: form-data; name="file"; filename="a.mp3"\r\nContent-Type: audio/mpeg\r\n\r\n'.encode()+open(tmp,"rb").read()+f"\r\n--{b}--\r\n".encode()
    j=json.load(urllib.request.urlopen(urllib.request.Request("https://api.groq.com/openai/v1/audio/transcriptions",body,{"Authorization":"Bearer "+kk,"Content-Type":"multipart/form-data; boundary="+b,"User-Agent":"curl/8"}),timeout=90)); os.remove(tmp); N=lambda s:re.findall(r"[\w']+",s.lower())
    if key in("Trumpet","Hava","Holocaust"): print("heard (Hebrew/English),",len(N(j["text"])),"words; first:",j["text"][:160])
    else:
        A=N(" ".join(c_[0] for s in p["shots"] for g in s["sent"] for c_ in g["chunks"])); B=N(j["text"]); m=difflib.SequenceMatcher(None,A,B,autojunk=False); print(f"words planned {len(A)}, heard {len(B)}, same {m.ratio():.3f}"); print("  differences:"," | ".join(f"{' '.join(A[i:j_])} -> {' '.join(B[x:y])}" for o,i,j_,x,y in m.get_opcodes() if o!="equal")[:900])
