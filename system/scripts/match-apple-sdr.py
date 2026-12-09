# MATCH APPLE'S SDR - repair an HDR->SDR conversion that came out bright and grey.
#   python system/scripts/match-apple-sdr.py <ours.mp4> <apple_lowres.mp4> <out.mp4> [--frames 10] [--lut-only]
#
# 2026-11-26, Tal on the iCloud POV previews: "Are the lights wrong?" They were. icloud-pov2/sdr.py tone-mapped HLG
# with Hable (npl=100, desat=0): measured against Apple's own SDR copy of the same clip (med/, BT.709, 1280x720)
# the faces were ~22 luma levels brighter and had HALF the saturation (0.18 vs 0.34). The HDR originals had been
# deleted after converting, so this fits the difference instead: frames are taken at the same instants from both
# files, downscaled and blurred (so a few pixels of misalignment do not matter), and a 17^3 3D LUT is fitted from
# our RGB to Apple's RGB (cell means, empty cells filled from a 3x3+offset least-squares fit). The full-resolution
# file is re-encoded once through that LUT (crf 16). Apple's copy is only the colour reference - its pixels are not used.
import sys, os, subprocess, json, numpy as np, cv2
ours, apple, out = sys.argv[1], sys.argv[2], sys.argv[3]
NF = int(sys.argv[sys.argv.index("--frames") + 1]) if "--frames" in sys.argv else 10
N = 17

def grab(path, t, size=(90, 160)):
    r = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.3f}", "-i", path, "-frames:v", "1", "-vf",
                        f"scale={size[0]}:{size[1]}:flags=area", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                       capture_output=True)
    a = np.frombuffer(r.stdout, np.uint8)
    return a.reshape(size[1], size[0], 3) if a.size == size[0] * size[1] * 3 else None

dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", ours],
                           capture_output=True, text=True).stdout.strip())
X, Y = [], []
for k in range(NF):
    t = dur * (k + 0.5) / NF
    a, b = grab(ours, t), grab(apple, t)
    if a is None or b is None:
        continue
    a = cv2.GaussianBlur(a, (3, 3), 0).reshape(-1, 3); b = cv2.GaussianBlur(b, (3, 3), 0).reshape(-1, 3)
    X.append(a); Y.append(b)
X = np.concatenate(X).astype(np.float64) / 255; Y = np.concatenate(Y).astype(np.float64) / 255
A = np.hstack([X, np.ones((len(X), 1))]); M, *_ = np.linalg.lstsq(A, Y, rcond=None)      # fallback model
idx = np.clip(np.round(X * (N - 1)).astype(int), 0, N - 1)
flat = idx[:, 0] * N * N + idx[:, 1] * N + idx[:, 2]
sums = np.zeros((N ** 3, 3)); cnt = np.zeros(N ** 3)
np.add.at(sums, flat, Y); np.add.at(cnt, flat, 1)
g = np.stack(np.meshgrid(*[np.linspace(0, 1, N)] * 3, indexing="ij"), -1).reshape(-1, 3)      # r-major
lin = np.clip(np.hstack([g, np.ones((len(g), 1))]) @ M, 0, 1)
w = (cnt / (cnt + 5.0))[:, None]                     # trust a cell's own mean once it has data, blend toward the fit
lut = np.where(cnt[:, None] > 0, w * (sums / np.maximum(cnt, 1)[:, None]) + (1 - w) * lin, lin)
lut = lut.reshape(N, N, N, 3)
for _ in range(1):                                    # light smoothing so no step shows in a gradient
    lut = (lut + np.roll(lut, 1, 0) + np.roll(lut, -1, 0) + np.roll(lut, 1, 1) + np.roll(lut, -1, 1)
           + np.roll(lut, 1, 2) + np.roll(lut, -1, 2)) / 7 * 0.5 + lut * 0.5
lut = np.clip(lut, 0, 1)
cube = os.path.splitext(out)[0] + ".cube"
with open(cube, "w") as f:
    f.write(f"TITLE \"match-apple-sdr\"\nLUT_3D_SIZE {N}\n")
    for b in range(N):                                # .cube order: r fastest, then g, then b
        for gg in range(N):
            for r in range(N):
                f.write("%.6f %.6f %.6f\n" % tuple(lut[r, gg, b]))
pred = lut[idx[:, 0], idx[:, 1], idx[:, 2]]
err0 = np.abs(X - Y).mean() * 255; err1 = np.abs(pred - Y).mean() * 255
print(json.dumps({"pixels": len(X), "mean_abs_err_before": round(err0, 1), "after": round(err1, 1), "cube": cube}))
if "--lut-only" in sys.argv:
    sys.exit(0)
cubef = cube.replace("\\", "/").replace(":", "\\:")
r = subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", ours, "-vf", f"lut3d=file='{cubef}':interp=tetrahedral,format=yuv420p",
                    "-c:v", "libx264", "-crf", "16", "-preset", "medium", "-color_range", "tv", "-colorspace", "bt709",
                    "-color_primaries", "bt709", "-color_trc", "bt709", "-c:a", "copy", "-movflags", "+faststart", out],
                   capture_output=True, text=True)
if r.returncode:
    sys.exit(r.stderr[-800:])
print("wrote", out)
