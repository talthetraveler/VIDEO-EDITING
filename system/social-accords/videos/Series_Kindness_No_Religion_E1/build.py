# map explainer: the map film, then the logo and the 1 s ending
import subprocess,sys,os
B="A:/CLAUDE WORK/The_Social_Accords/Series_Kindness_No_Religion_E1"; S="C:/Users/taldo/Downloads/videos to edit/system"; N="Series_Kindness_No_Religion_E1"; env={**os.environ,"PYTHONUTF8":"1"}
def run(a,**k):
    r=subprocess.run(a,env=env,**k)
    if r.returncode: raise SystemExit("FAILED "+" ".join(a)[:300])
run([sys.executable,"fx/mapexplain.py",B+"/src/spec.json",f"{B}/{N}.mp4"],cwd=S+"/projects/ai-story-kit")
run([sys.executable,S+"/scripts/stamp-logo.py",f"{B}/{N}.mp4",f"{B}/{N}_LOGO.mp4","--width","170","--y","190","--shadow"])
D=float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f"{B}/{N}_LOGO.mp4"],capture_output=True,text=True).stdout)
run(["ffmpeg","-v","error","-y","-i",f"{B}/{N}_LOGO.mp4","-c:v","copy","-af",f"loudnorm=I=-14:TP=-1.8:LRA=11,afade=t=out:st={D-.6:.2f}:d=0.6","-ar","48000","-c:a","aac","-b:a","256k","-movflags","+faststart",f"{B}/{N}_FINAL.mp4"])
print(f"DONE {D:.2f}s")
