"""python pre.py <short>: same listening check as check.py but before rendering: joins the chosen spans from the small copies"""
import sys,subprocess,re,difflib,importlib.util,numpy as np,requests,io,wave
key=sys.argv[1]; from shorts import SH
import glob
SR=16000; X=[]
for sh in SH[key]["shots"]:
    f=glob.glob(f"prox/*_{sh['c']}.mp4")[0]
    X.append(np.frombuffer(subprocess.run(["ffmpeg","-v","error","-ss",str(sh["a"]),"-t","%.3f"%(sh["b"]-sh["a"]),"-i",f,"-vn","-ac","1","-ar",str(SR),"-f","s16le","-"],capture_output=True,check=True).stdout,np.int16))
b=io.BytesIO(); w=wave.open(b,"wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(np.concatenate(X).tobytes()); w.close()
env=dict(l.split("=",1) for l in open("C:/Users/taldo/Downloads/videos to edit/system/.env",encoding="utf8").read().splitlines() if "=" in l and not l.startswith("#"))
o=subprocess.run([sys.executable,"vlog.py","look",key],capture_output=True,text=True,encoding="utf8").stdout
N=lambda t:re.sub(r"[^a-z0-9']","",t.lower()); C=[(float(m[1]),N(w)) for m in re.finditer(r"^\s*([\d.]+)-\s*([\d.]+) (\w) (.+)$",o,re.M) for w in m[4].split()]; C=[c for c in C if c[1]]
print("==",key)
for mdl in ("whisper-large-v3","whisper-large-v3-turbo"):
    r=requests.post("https://api.groq.com/openai/v1/audio/transcriptions",headers={"Authorization":"Bearer "+env["GROQ_API_KEY"].strip().strip('"')},files={"file":("a.wav",b.getvalue())},data={"model":mdl,"language":"en","response_format":"verbose_json","timestamp_granularities[]":"word"}).json()
    if "words" not in r: print(str(r)[:150]); continue
    W=[(x["start"],N(x["word"])) for x in r["words"]]; s=difflib.SequenceMatcher(None,[c[1] for c in C],[x[1] for x in W],autojunk=False); print(mdl,"%.3f"%s.ratio())
    for t,i1,i2,j1,j2 in s.get_opcodes():
        if t!="equal": print("  %5.1f"%C[min(i1,len(C)-1)][0]," ".join(c[1] for c in C[i1:i2]),"| heard:"," ".join(x[1] for x in W[j1:j2]))
