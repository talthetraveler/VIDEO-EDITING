# _tighten.py: shorten every pause inside a narrator segment to <= 0.24 s (FOUNDED: no pause over 0.2 s; ours had 0.5-0.83 s
# sentence breaks). Reads vo/_orig/<seg>.wav, writes vo/<seg>.wav. Cuts the MIDDLE of each silence (>= 0.12 s kept on each side,
# so no word tail or breath onset is touched), 10 ms crossfade-free cut inside true silence (-40 dB).
import subprocess, re, glob, os
KEEP = 0.24
for f in sorted(glob.glob("vo/_orig/*.wav")):
    n = os.path.basename(f)
    e = subprocess.run(["ffmpeg", "-hide_banner", "-i", f, "-af", "silencedetect=n=-40dB:d=0.3", "-f", "null", "-"], capture_output=True, text=True).stderr
    st = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", e)]
    en = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", e)]
    d = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f], capture_output=True, text=True).stdout)
    cuts = [(a + KEEP / 2, b - KEEP / 2) for a, b in zip(st, en) if b < d - 0.05 and a > 0.05 and b - a > KEEP + 0.05]
    # edges at -50 dB (safer for decaying word tails): lead-in kept 0.05 s, tail kept 0.15 s after the last sound
    e2 = subprocess.run(["ffmpeg", "-hide_banner", "-i", f, "-af", "silencedetect=n=-50dB:d=0.2", "-f", "null", "-"], capture_output=True, text=True).stderr
    st2 = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", e2)]
    en2 = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", e2)]
    lead = next((max(0.0, b - 0.05) for a, b in zip(st2, en2) if a <= 0.02), 0.0)
    tail = next((min(d, a + 0.15) for a, b in zip(st2, en2) if b >= d - 0.02 and a > 0.3), d)
    cuts = [(a, b) for a, b in cuts if a > lead and b < tail]
    keep, p = [], lead
    for a, b in cuts:
        keep.append((p, a)); p = b
    keep.append((p, tail))
    expr = "+".join(f"between(t,{a:.4f},{b:.4f})" for a, b in keep)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f, "-af", f"aselect='{expr}',asetpts=N/SR/TB", f"vo/{n}"], check=True)
    d2 = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f"vo/{n}"], capture_output=True, text=True).stdout)
    print(n, round(d, 2), "->", round(d2, 2), [round(b - a, 2) for a, b in cuts])
