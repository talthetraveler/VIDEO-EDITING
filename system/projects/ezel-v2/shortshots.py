"""Flag any shot shorter than 0.8 s in a rendered file (flash frames, stray tails)."""
import subprocess, re, sys
for f in sys.argv[1:]:
    r = subprocess.run(["ffmpeg","-hide_banner","-i",f,"-vf","select='gt(scene,0.045)',showinfo","-an","-f","null","-"],capture_output=True,text=True,errors="replace")
    t = [0.0]+[float(x) for x in re.findall(r"pts_time:([\d.]+)", r.stderr)]
    # merge multi-frame transitions (cuts < 0.12 s apart are one cut)
    m = [t[0]]
    for x in t[1:]:
        if x - m[-1] < 0.12: m[-1] = x
        else: m.append(x)
    bad = [(a, b) for a, b in zip(m, m[1:]) if b - a < 0.8]
    print(f, "cuts", len(m)-1, "SHORT:", [(round(a,2), round(b-a,2)) for a, b in bad] or "none")
