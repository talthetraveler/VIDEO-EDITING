# Double jump within ~5 frames of a planned cut = a stale/wrong first frame (2026-12-06).  python cutscan.py <video> <timeline.json>
import sys, subprocess, numpy as np, json
f, tl = sys.argv[1], sys.argv[2]
raw = subprocess.run(["ffmpeg","-v","error","-i",f,"-vf","scale=72:128,format=gray","-f","rawvideo","-"],capture_output=True).stdout
fr = np.frombuffer(raw, np.uint8).reshape(-1,128,72).astype(np.float32)
d = np.abs(np.diff(fr, axis=0)).mean(axis=(1,2)); n=len(fr)
shots = json.load(open(tl, encoding="utf-8"))["shots"]
out=[]
for s in shots:
    c = int(round(s[0]*30))
    w = list(range(max(0,c-2), min(n-1,c+4)))
    big = [i for i in w if d[i] > 12]
    if len(big) >= 2:          # two big changes within ~5 frames of one planned cut = a flash/stale frame
        out.append((round(s[0],2), s[3], [(round((i+1)/30,3), round(float(d[i]),1)) for i in big]))
for o in out: print(o)
print("suspect", len(out), "of", len(shots))
# 2026-12-09 (qa gate): exit 1 when any planned cut is suspect. Output above is unchanged.
sys.exit(1 if out else 0)
