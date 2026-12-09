# Plan-free glitch scan for any render (podcast clips, street cuts): stray 1-3 frame shots and shots under 0.6 s.
#   python strayframes.py <video>        (prints suspects; look at each one)
import sys, re, subprocess
v = sys.argv[1]
o = subprocess.run(["ffmpeg", "-hide_banner", "-i", v, "-an", "-vf", "scale=180:-2,select='gte(scene,0)',metadata=print:file=-", "-f", "null", "-"], capture_output=True, text=True).stdout
fs = [(float(t), float(s)) for t, s in re.findall(r"pts_time:([\d.]+)[\s\S]*?scene_score=([\d.]+)", o)]
cuts = [t for t, s in fs if s >= 0.25]
out = []
for i in range(5, len(fs) - 8):
    t, s = fs[i]
    if s < 0.08:
        continue
    nxt = [j for j in range(i + 1, i + 4) if fs[j][1] >= 0.08]
    calm = sorted(x for _, x in fs[i - 5:i] + fs[i + 4:i + 9])[4]
    if nxt and calm < 0.03:
        out.append(f"  STRAY {t:6.2f}s ({s:.2f} then {fs[nxt[0]][1]:.2f} at {fs[nxt[0]][0]:.2f})")
for a, b in zip(cuts, cuts[1:]):
    if 0.12 < b - a < 0.6:
        out.append(f"  SHORT {a:6.2f}-{b:.2f}s ({b - a:.2f} s shot)")
print("\n".join(sorted(set(out))) or "  clean"); print(f"strayframes: {len(cuts)} cuts")
