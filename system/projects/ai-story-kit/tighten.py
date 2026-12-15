# tighten.py <vo/*.wav>: shortens pauses >0.3 s inside narration lines to 0.22 s (cuts only inside silence < -35 dB). Tal 2026-12-15: his voice "way too slow ... sounds like a robot".
import sys,subprocess,re,numpy as np,wave
for f in sys.argv[1:]:
    e=subprocess.run(["ffmpeg","-hide_banner","-i",f,"-af","silencedetect=n=-35dB:d=0.3","-f","null","-"],capture_output=True,text=True).stderr
    ss=[float(x) for x in re.findall(r"silence_start: ([\d.]+)",e)]; se=[float(x) for x in re.findall(r"silence_end: ([\d.]+)",e)]
    w=wave.open(f); sr=w.getframerate(); ch=w.getnchannels(); sw=w.getsampwidth(); a=np.frombuffer(w.readframes(w.getnframes()),dtype=np.int16); w.close()
    keep=[]; pos=0; cut=0
    for s,t in zip(ss,se):
        if s<0.05 or t>len(a)/sr-0.05: continue
        a0=int((s+0.11)*sr); a1=int((t-0.11)*sr)
        if a1-a0<sr*0.05: continue
        keep.append(a[pos:a0]); pos=a1; cut+=(a1-a0)/sr
    keep.append(a[pos:]); b=np.concatenate(keep)
    # 3 ms crossfade-free joins are inside silence, so no click
    o=wave.open(f,"wb"); o.setnchannels(ch); o.setsampwidth(sw); o.setframerate(sr); o.writeframes(b.tobytes()); o.close()
    print(f, "cut %.2fs"%cut)
