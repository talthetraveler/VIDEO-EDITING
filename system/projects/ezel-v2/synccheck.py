"""A/V sync on the RENDERED file: for a source that has hard cuts inside it, the picture cut
and the audio must both land at (source time + offset). Picture: scene-change times.
Audio: cross-correlation lag between the render and the source."""
import subprocess, sys, re, numpy as np
def cuts(path, a, b):
    r = subprocess.run(["ffmpeg","-hide_banner","-ss",str(a),"-t",str(b-a),"-i",path,"-vf","select='gt(scene,0.10)',showinfo","-an","-f","null","-"],capture_output=True,text=True,errors="replace")
    return [a+float(x) for x in re.findall(r"pts_time:([\d.]+)", r.stderr)]
def pcm(path, a, d):
    r = subprocess.run(["ffmpeg","-v","error","-ss",str(a),"-t",str(d),"-i",path,"-vn","-ac","1","-ar","8000","-f","s16le","-"],capture_output=True)
    return np.frombuffer(r.stdout, dtype=np.int16).astype(np.float32)
def lag(render, rt, src, st, d=8.0, pad=1.0):
    x = pcm(render, rt, d); y = pcm(src, st - pad, d + 2*pad)
    x -= x.mean(); y -= y.mean()
    c = np.correlate(y, x, "valid"); k = int(np.argmax(c))
    return (k/8000 - pad), float(c[k]/ (np.linalg.norm(x)*np.linalg.norm(y[k:k+len(x)])+1e-9))
render, src, off = sys.argv[1], sys.argv[2], float(sys.argv[3])
for st in [float(v) for v in sys.argv[4].split(",")]:
    l, q = lag(render, st + off, src, st)
    print(f"audio  source {st:7.2f}s -> render {st+off:7.2f}s  lag {l*1000:+7.1f} ms  (corr {q:.2f})")
sc = cuts(src, float(sys.argv[5]), float(sys.argv[6])); rc = cuts(render, float(sys.argv[5])+off-0.5, float(sys.argv[6])+off+0.5)
for c in sc:
    m = min(rc, key=lambda r: abs(r-(c+off))) if rc else None
    print(f"picture cut source {c:7.3f} -> expect {c+off:7.3f}  found {m:7.3f}  err {((m-(c+off))*1000):+6.1f} ms" if m is not None else f"cut {c} not found")
