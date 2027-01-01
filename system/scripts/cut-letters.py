#!/usr/bin/env python
"""Is a word cut in half at a picture cut? Reads the sound across every cut as LETTERS (wav2vec2, no language model, so it cannot
"repair" a clipped word the way Whisper does) and marks the cut with " / ".   Tal 2027-01-01, lesson 381.

  python system/scripts/cut-letters.py <video or wav> --cuts 4.03,5.57,8.43        # cut times in seconds
  python system/scripts/cut-letters.py <video or wav>                              # finds the picture cuts itself (video only)

Best on the voice track alone; music adds noise. It prints, it does not judge: look for half a word before " / " or a stray piece after it,
and for a level that is still high at the cut (dB before | after; speech that stops clean is under about -45 before the cut)."""
import sys,subprocess,re,numpy as np
f=sys.argv[1]; SR=16000
x=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f,"-vn","-ac","1","-ar",str(SR),"-f","f32le","-"],capture_output=True,check=True).stdout,np.float32)
if "--cuts" in sys.argv: C=[float(t) for t in sys.argv[sys.argv.index("--cuts")+1].split(",")]
else:
    r=subprocess.run(["ffmpeg","-hide_banner","-nostats","-i",f,"-an","-vf","scale=320:-1,select='gt(scene,0.25)',showinfo","-f","null","-"],capture_output=True,text=True).stderr; C=[float(t) for t in re.findall(r"pts_time:([\d.]+)",r)]
import torch,torchaudio; bd=torchaudio.pipelines.WAV2VEC2_ASR_BASE_960H; M=bd.get_model().eval(); L=bd.get_labels(); db=lambda a,b:20*np.log10(np.sqrt((x[max(0,int(a*SR)):int(b*SR)]**2).mean())+1e-6)
for c in C:
    a=max(0,c-1.9); b=min(len(x)/SR,c+1.7)
    if b-a<.3: continue
    y=torch.tensor(x[int(a*SR):int(b*SR)].copy())[None]
    with torch.no_grad(): p=M(y/(y.abs().max()+1e-6))[0][0].argmax(-1).tolist()
    r=(b-a)/len(p); o="";q=-1;done=False
    for i,k in enumerate(p):
        if not done and a+i*r>=c: o+=" / "; done=True
        if k and k!=q: o+=L[k].replace("|"," ")
        q=k
    print(f"{c:7.2f}  {db(c-.04,c):4.0f} | {db(c,c+.04):4.0f} dB   {re.sub(' +',' ',o)}")
