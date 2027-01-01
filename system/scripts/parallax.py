#!/usr/bin/env python
"""A still picture becomes a moving shot (depth, camera, dust). For AI pictures from ai-image.py or Tal's own photos.

  python parallax.py --back sky.png [--front cart.png --depth 2.2 --x .5 --y .92 --w .8] --out shot.mp4 [--seconds 4]
     [--move push|pull|left|right|up] [--amount .14] [--no-dust] [--label Illustration | --label ""] [--wide]
The label stays on for an AI picture in a documentary; --label "" only for a real photo or a clearly drawn picture. Never overwrites."""
import argparse, json, shutil, subprocess, sys, tempfile
from pathlib import Path
SYS = Path(__file__).resolve().parents[1]
a = argparse.ArgumentParser(); a.add_argument("--back", required=True); a.add_argument("--front"); a.add_argument("--out", required=True); a.add_argument("--seconds", type=float, default=4); a.add_argument("--move", default="push", choices=["push", "pull", "left", "right", "up"])
for k, v in (("amount", .14), ("depth", 2.2), ("x", .5), ("y", .92), ("w", .8)): a.add_argument("--" + k, type=float, default=v)
a.add_argument("--no-dust", action="store_true"); a.add_argument("--label", default="Illustration"); a.add_argument("--wide", action="store_true"); a.add_argument("--stills", action="store_true"); a = a.parse_args()
out = Path(a.out).resolve()
if out.exists(): sys.exit(f"{out} exists, pick a new name")
with tempfile.TemporaryDirectory() as t:
    t = Path(t); pub = t / "pub"; pub.mkdir(); L = [{"src": "0" + Path(a.back).suffix, "depth": 1}]; shutil.copy(a.back, pub / L[0]["src"])
    if a.front: L.append({"src": "1" + Path(a.front).suffix, "depth": a.depth, "x": a.x, "y": a.y, "w": a.w, "shadow": True}); shutil.copy(a.front, pub / L[1]["src"])
    props = {"layers": L, "seconds": a.seconds, "move": a.move, "amount": a.amount, "dust": not a.no_dust, "label": a.label, **({"width": 1920, "height": 1080} if a.wide else {})}; (t / "p.json").write_text(json.dumps(props))
    c = [shutil.which("npx"), "remotion", "render", "tools/parallax/index.tsx", "Parallax", str(out), f"--props={t / 'p.json'}", f"--public-dir={pub}", "--concurrency=4", "--log=error"]
    c += ["--sequence", "--image-format=jpeg", "--every-nth-frame=40", "--scale=0.35"] if a.stills else ["--codec=h264", "--crf=17", "--pixel-format=yuv420p", "--muted"]
    if a.stills: sys.exit(subprocess.run(c, cwd=SYS).returncode or print("SAVED", out))
    raw = t / "raw.mp4"; c[c.index(str(out))] = str(raw)
    if subprocess.run(c, cwd=SYS).returncode: sys.exit("render failed")
    # Remotion writes full range, which looks washed out or crushed on phones: make it normal video range
    r = subprocess.run(["ffmpeg", "-v", "error", "-n", "-i", str(raw), "-vf", "scale=in_range=full:out_range=tv,format=yuv420p", "-color_range", "tv", "-c:v", "libx264", "-crf", "17", "-movflags", "+faststart", str(out)])
    sys.exit(r.returncode or print("SAVED", out))
