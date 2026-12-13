# matte-v5.py <film> <t0> <t1> <outdir> - Iman cut out of his own A-roll for one short window (the world-map beat).
# The V4 matte lived on the A: drive, which is offline (2026-12-13), so the same model hyperframes' remove-background
# uses (u2net_human_seg, cached in ~/.cache/hyperframes) is run here directly with onnxruntime on CPU.
# Writes <outdir>/NNNN.png (1080x1920 RGBA), one per film frame from t0.
import os, subprocess, sys
import numpy as np
import onnxruntime as ort
from PIL import Image, ImageFilter

film, t0, t1, out = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), sys.argv[4]
os.makedirs(out, exist_ok=True)
MODEL = os.path.expanduser("~/.cache/hyperframes/background-removal/models/u2net_human_seg.onnx")
so = ort.SessionOptions(); so.intra_op_num_threads = 2
sess = ort.InferenceSession(MODEL, so, providers=["CPUExecutionProvider"])
inp = sess.get_inputs()[0].name
W, H = 1080, 1920
n = int(round((t1 - t0) * 30))
p = subprocess.Popen(["ffmpeg", "-v", "error", "-ss", f"{t0:.3f}", "-i", film, "-frames:v", str(n), "-vf", "fps=30",
                      "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
mean, std = np.array([0.485, 0.456, 0.406]), np.array([0.229, 0.224, 0.225])
for i in range(n):
    raw = p.stdout.read(W * H * 3)
    if len(raw) < W * H * 3:
        break
    im = Image.frombytes("RGB", (W, H), raw)
    x = np.asarray(im.resize((320, 320), Image.BILINEAR), dtype=np.float32) / 255.0
    x = ((x - mean) / std).transpose(2, 0, 1)[None].astype(np.float32)
    m = sess.run(None, {inp: x})[0][0, 0]
    m = (m - m.min()) / max(1e-6, m.max() - m.min())
    a = Image.fromarray((np.clip(m, 0, 1) * 255).astype(np.uint8)).resize((W, H), Image.BILINEAR)
    a = a.point(lambda v: 0 if v < 40 else (255 if v > 200 else int((v - 40) * 255 / 160))).filter(ImageFilter.GaussianBlur(1.5))
    rgba = im.convert("RGBA"); rgba.putalpha(a)
    rgba.save(os.path.join(out, f"{i:04d}.png"))
print("matte", n, "frames ->", out)
