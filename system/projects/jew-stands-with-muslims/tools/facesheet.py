# facesheet.py <render> <plan.json> - proof that no text covers his face: for every A-roll / snap window, frames from the
# RENDER (text in place) with the CenterFace box drawn in green and the 40 px margin line under the chin in yellow.
import json, os, subprocess, sys
import numpy as np, cv2
from PIL import Image, ImageDraw
from deface.centerface import CenterFace
P = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
R, plan = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
cf = CenterFace()
ts = []
for t0, t1, _ in plan["faceWindows"]:
    ts += [t0 + 0.25 * (t1 - t0), t0 + 0.75 * (t1 - t0)]
for f in plan["fx"]:                                  # and the moment every red box / sticker / title is fully in
    if f["kind"] in ("redbox2", "sticker"):
        ts.append(min(f["t1"] - 0.1, max(l["at"] for l in f.get("lines", [{"at": f["t"]}])) + 0.3))
tiles = []
for t in sorted(set(round(x, 2) for x in ts)):
    png = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.3f}", "-i", R, "-frames:v", "1", "-f", "image2pipe", "-vcodec", "png", "-"], capture_output=True).stdout
    img = cv2.imdecode(np.frombuffer(png, np.uint8), cv2.IMREAD_COLOR)
    dets, _ = cf(img, threshold=0.4)
    im = Image.fromarray(cv2.cvtColor(img, cv2.COLOR_BGR2RGB)); d = ImageDraw.Draw(im)
    if len(dets):
        j = max(range(len(dets)), key=lambda k: (dets[k][2] - dets[k][0]) * (dets[k][3] - dets[k][1]))
        x1, y1, x2, y2 = [float(v) for v in dets[j][:4]]
        d.rectangle([x1, y1, x2, y2], outline=(0, 255, 0), width=8)
        d.line([(0, y2 + 40), (1080, y2 + 40)], fill=(255, 255, 0), width=4)
    d.text((20, 1860), f"{t:.2f}", fill=(255, 255, 0))
    tiles.append(im.resize((270, 480)))
cols = 8; rows = (len(tiles) + cols - 1) // cols
o = Image.new("RGB", (270 * cols, 480 * rows))
for i, t in enumerate(tiles):
    o.paste(t, ((i % cols) * 270, (i // cols) * 480))
out = os.path.join(P, "_review", f"JSWM_{os.path.splitext(os.path.basename(sys.argv[2]))[0].upper()}_facebox_sheet.jpg"); o.save(out, quality=88); print(len(tiles), "frames ->", out)
