# For every V shot in index.html (data-media-start + data-duration as rendered): source cuts inside the used span, and overruns.
# python shotcheck.py <v1 folder>
import sys, re, subprocess, numpy as np, os
os.chdir(sys.argv[1])
html = open("index.html", encoding="utf-8").read()
vids = re.findall(r'<video id="(v\d+)"[^>]*?src="([^"]+)"[^>]*?data-start="([\d.]+)" data-duration="([\d.]+)" data-media-start="([\d.]+)"', html)
cache = {}
def load(f):
    if f not in cache:
        fps = float(eval(subprocess.run(["ffprobe","-v","error","-select_streams","v:0","-show_entries","stream=r_frame_rate","-of","csv=p=0",f],capture_output=True,text=True).stdout.split()[0].strip(",")))
        dur = float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f],capture_output=True,text=True).stdout.strip())
        raw = subprocess.run(["ffmpeg","-v","error","-i",f,"-vf","scale=72:128,format=gray","-f","rawvideo","-"],capture_output=True).stdout
        fr = np.frombuffer(raw, np.uint8).reshape(-1,128,72).astype(np.float32)
        d = np.abs(np.diff(fr, axis=0)).mean(axis=(1,2))
        cache[f] = (fps, dur, d, len(fr))
    return cache[f]
for vid, src, st, du, ms in vids:
    st, du, ms = float(st), float(du), float(ms)
    fps, dur, d, n = load(src)
    msg = []
    if ms + du > dur - 0.03:
        msg.append(f"OVERRUN media {ms:.2f}+{du:.2f}={ms+du:.2f} > file {dur:.2f} (frames {n})")
    i0, i1 = int(ms*fps) - 3, int((ms+du)*fps) + 1
    for i in range(max(0,i0), min(len(d), i1)):
        nb = np.concatenate([d[max(0,i-4):i], d[i+1:i+5]])
        med = float(np.median(nb)) if len(nb) else 0
        if d[i] > 22 and d[i] > 2.2*max(med, 3):
            t = (i+1)/fps
            where = "IN SPAN" if ms - 0.001 < t < ms + du else "edge"
            msg.append(f"cut@{t:.3f} d={d[i]:.0f} med={med:.0f} {where} (out t={st + t - ms:.2f})")
    if msg: print(vid, src, f"out {st:.2f}-{st+du:.2f} media@{ms}", "|", "; ".join(msg))
print("checked", len(vids), "videos")
