# cutstrips.py <render> - 15 fps strips (t-0.27 .. t+0.27, 9 frames) across every cut: beat joins + every segment edge
import json, os, subprocess, io, sys
from PIL import Image, ImageDraw
P = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
v = json.load(open(os.path.join(P, "v1.json"), encoding="utf-8"))
cuts = {6.967, 16.9, 23.067, 37.233, 44.633, 48.633, 55.533, 63.733, 69.5, 71.2}
for s in v["segs"]:
    cuts.add(round(s["t"], 3)); cuts.add(round(s["t1"], 3))
cuts = sorted(c for c in cuts if 0.2 < c < 71.9)
out = os.path.join(P, "_review"); rows = []
for c in cuts:
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{c - 0.27:.3f}", "-i", sys.argv[1], "-frames:v", "9", "-vf", "fps=15,scale=108:192,tile=9x1",
                          "-f", "image2pipe", "-vcodec", "png", "-"], capture_output=True).stdout
    im = Image.open(io.BytesIO(raw)).convert("RGB"); r = Image.new("RGB", (im.width + 70, 192), (0, 0, 0)); r.paste(im, (70, 0))
    ImageDraw.Draw(r).text((4, 90), f"{c:.2f}", fill="yellow"); rows.append(r)
k = 0
for i in range(0, len(rows), 12):
    part = rows[i:i + 12]; sheet = Image.new("RGB", (part[0].width, 192 * len(part)))
    for j, r in enumerate(part): sheet.paste(r, (0, 192 * j))
    sheet.save(os.path.join(out, f"JSWM_V1_cuts_{k}.jpg"), quality=85); k += 1
print(len(cuts), "cuts ->", k, "sheets")
