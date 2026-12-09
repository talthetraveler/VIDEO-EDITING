# fit-hdr-lut.py - make our iPhone HDR->SDR conversion match APPLE's own SDR rendering (2026-11-27).
# Tal: "the colors are wrong". Our conversion (zscale linear npl=100 + tonemap=hable) came out washed out and flat next
# to the SDR copy iCloud itself serves (resVidMedRes, 720p, Apple's tone-mapping). We keep both, frame-aligned, so this
# fits a smooth colour transform  ours(hable) -> apple  on thousands of pixel pairs, checks it on frames it never saw,
# and bakes it into a 33^3 .cube that ffmpeg's lut3d applies at full resolution.
#   python system/tools/fit-hdr-lut.py <out.cube> <ours1.mp4>=<apple1.mp4> ...
import subprocess, sys, json
import numpy as np

out, pairs = sys.argv[1], [a.split("=") for a in sys.argv[2:]]
W, H = 90, 160

def frames(path, ts):
    res = []
    for t in ts:
        raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.2f}", "-i", path, "-frames:v", "1", "-vf",
                              f"scale={W}:{H}:flags=area,gblur=sigma=0.8", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                             capture_output=True).stdout
        res.append(np.frombuffer(raw, np.uint8).reshape(H, W, 3).astype(np.float32) / 255 if len(raw) == W * H * 3 else None)
    return res

def dur(p):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p],
                                capture_output=True, text=True).stdout)

def feats(x):                                   # cubic polynomial in r,g,b (20 terms)
    r, g, b = x[:, 0], x[:, 1], x[:, 2]
    cols = [np.ones_like(r), r, g, b, r*r, g*g, b*b, r*g, r*b, g*b, r**3, g**3, b**3, r*r*g, r*r*b, g*g*r, g*g*b, b*b*r, b*b*g, r*g*b]
    return np.stack(cols, 1)

train_x, train_y, test_x, test_y = [], [], [], []
for ours, apple in pairs:
    d = min(dur(ours), dur(apple))
    ts = list(np.arange(1.0, d - 0.5, 2.5))
    A, B = frames(ours, ts), frames(apple, ts)
    for k, (a, b) in enumerate(zip(A, B)):
        if a is None or b is None:
            continue
        # skip frames where the two disagree in STRUCTURE (a frame offset during fast motion): compare luma gradients
        la, lb = a.mean(2), b.mean(2)
        ga, gb = np.abs(np.diff(la, axis=1)), np.abs(np.diff(lb, axis=1))
        if np.corrcoef(ga.ravel(), gb.ravel())[0, 1] < 0.8:
            continue
        (test_x if k % 5 == 4 else train_x).append(a.reshape(-1, 3))
        (test_y if k % 5 == 4 else train_y).append(b.reshape(-1, 3))
X, Y = np.concatenate(train_x), np.concatenate(train_y)
Xt, Yt = np.concatenate(test_x), np.concatenate(test_y)
coef, *_ = np.linalg.lstsq(feats(X), Y, rcond=None)
pred = np.clip(feats(Xt) @ coef, 0, 1)
err0 = np.abs(Xt - Yt).mean() * 255
err1 = np.abs(pred - Yt).mean() * 255
lum = lambda z: (z @ np.array([0.2126, 0.7152, 0.0722]))
sat = lambda z: (z.max(1) - z.min(1)).mean() * 255
print(json.dumps({"train_px": len(X), "test_px": len(Xt), "mean_abs_err_before": round(float(err0), 2),
                  "mean_abs_err_after": round(float(err1), 2),
                  "luma_mean": {"ours": round(float(lum(Xt).mean() * 255), 1), "fixed": round(float(lum(pred).mean() * 255), 1), "apple": round(float(lum(Yt).mean() * 255), 1)},
                  "luma_std": {"ours": round(float(lum(Xt).std() * 255), 1), "fixed": round(float(lum(pred).std() * 255), 1), "apple": round(float(lum(Yt).std() * 255), 1)},
                  "chroma": {"ours": round(float(sat(Xt)), 1), "fixed": round(float(sat(pred)), 1), "apple": round(float(sat(Yt)), 1)}}))
N = 33
g = np.linspace(0, 1, N)
b_, g_, r_ = np.meshgrid(g, g, g, indexing="ij")          # .cube order: r fastest, then g, then b
grid = np.stack([r_.ravel(), g_.ravel(), b_.ravel()], 1)
lut = np.clip(feats(grid) @ coef, 0, 1)
with open(out, "w") as f:
    f.write(f"TITLE \"iPhone HLG hable -> Apple SDR (fit 2026-11-27)\"\nLUT_3D_SIZE {N}\n")
    for row in lut:
        f.write(f"{row[0]:.6f} {row[1]:.6f} {row[2]:.6f}\n")
print("wrote", out)
