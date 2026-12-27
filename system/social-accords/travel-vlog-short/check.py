"""python check.py <short>: listens to the finished file again and compares it with the captions; loudness, holes, cut list"""
import sys,json,subprocess,re,glob,os,difflib
sys.argv=[sys.argv[0]]+sys.argv[1:]; key=sys.argv[1]
f=glob.glob(f"out/{key}/*_REVIEW.mp4")[0]; a=f"out/{key}/chk.mp3"
subprocess.run(["ffmpeg","-v","error","-y","-i",f,"-vn","-ac","1","-ar","16000","-b:a","64k",a],check=True)
env=dict(l.split("=",1) for l in open("C:/Users/taldo/Downloads/videos to edit/system/.env",encoding="utf8").read().splitlines() if "=" in l and not l.startswith("#"))
import requests
r=requests.post("https://api.groq.com/openai/v1/audio/transcriptions",headers={"Authorization":"Bearer "+env["GROQ_API_KEY"].strip().strip('"')},files={"file":open(a,"rb")},data={"model":"whisper-large-v3","language":"en","response_format":"verbose_json","timestamp_granularities[]":"word"}).json()
W=[(w["start"],re.sub(r"[^a-z0-9']","",w["word"].lower())) for w in r["words"]]
o=subprocess.run([sys.executable,"vlog.py","look",key],capture_output=True,text=True,encoding="utf8").stdout
C=[]
for m in re.finditer(r"^\s*([\d.]+)-\s*([\d.]+) (\w) (.+)$",o,re.M):
    for w in m[4].split(): C.append((float(m[1]),re.sub(r"[^a-z0-9']","",w.lower())))
C=[c for c in C if c[1]]; s=difflib.SequenceMatcher(None,[c[1] for c in C],[w[1] for w in W],autojunk=False)
print(o.splitlines()[0],"| match %.3f"%s.ratio()); D=[]
for t,i1,i2,j1,j2 in s.get_opcodes():
    if t=="equal": D+= [W[j][0]-C[i][0] for i,j in zip(range(i1,i2),range(j1,j2))]
    else: print("  %6.2f caption:"%(C[min(i1,len(C)-1)][0])," ".join(c[1] for c in C[i1:i2]),"| heard:"," ".join(w[1] for w in W[j1:j2]))
D.sort(); print("caption lag median %.2f s"%D[len(D)//2] if D else "")
e=subprocess.run(["ffmpeg","-hide_banner","-i",f,"-af","ebur128=peak=true,silencedetect=noise=-45dB:d=0.25","-vn","-f","null","-"],capture_output=True,text=True).stderr
print(re.findall(r"I:\s+(-?[\d.]+) LUFS",e)[-1],"LUFS peak",re.findall(r"Peak:\s+(-?[\d.]+)",e)[-1],"holes",re.findall(r"silence_start: ([\d.]+)",e))
