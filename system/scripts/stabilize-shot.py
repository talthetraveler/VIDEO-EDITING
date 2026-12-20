# STABILIZE-SHOT - steadies ONE shot (no cuts inside) of handheld footage (Tal 2026-12-20: "try to stabilize the footage").
#   python system/scripts/stabilize-shot.py <in> <out> [max zoom, default 1.22]
# Camera path = frame-to-frame similarity (RANSAC on background features), smoothed as strongly as the crop allows; no black
# edge can appear (the zoom is computed from the corrections). A hard cut inside the clip is found and each side is steadied
# on its own (one frame of the next shot used to ruin the whole path: marriage-advice 2026-12-20, 65 -> 42 px). Prints the tremble (rms px at 1080 wide) before and after, the second one RE-MEASURED on the output.
import subprocess, sys
import cv2, numpy as np
from scipy.ndimage import gaussian_filter1d as G
def info(p):
    w, h, r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries", "stream=width,height,avg_frame_rate", "-of", "csv=p=0", p], capture_output=True, text=True).stdout.strip().split(",")[:3]
    return int(w), int(h), r
def frames(p, w, h, vf, fmt, ch):
    q = subprocess.Popen(["ffmpeg", "-v", "error", "-i", p, "-vf", vf, "-f", "rawvideo", "-pix_fmt", fmt, "-"], stdout=subprocess.PIPE); n = w * h * ch
    while True:
        b = q.stdout.read(n)
        if len(b) < n: break
        yield np.frombuffer(b, np.uint8).reshape((h, w, ch) if ch > 1 else (h, w))
def path(p):                                          # cumulative x, y (px at full size), angle, log scale
    W, H, _ = info(p); w, h = 540, round(540 * H / W / 2) * 2; k = W / w; prev = None; out = [np.zeros(4)]
    for g in frames(p, w, h, f"scale={w}:{h}", "gray", 1):
        if prev is not None:
            a = cv2.goodFeaturesToTrack(prev, 500, .01, 12); d = np.zeros(4)
            if a is not None and len(a) > 12:
                b, s1, _ = cv2.calcOpticalFlowPyrLK(prev, g, a, None, winSize=(25, 25), maxLevel=4); c, s2, _ = cv2.calcOpticalFlowPyrLK(g, prev, b, None, winSize=(25, 25), maxLevel=4)
                ok = (s1[:, 0] == 1) & (s2[:, 0] == 1) & (np.abs(a - c).max((1, 2)) < 1)
                if ok.sum() > 10:
                    ctr = np.float32([w / 2, h / 2]); M, _ = cv2.estimateAffinePartial2D(a[ok] - ctr, b[ok] - ctr, method=cv2.RANSAC, ransacReprojThreshold=1.5)
                    if M is not None: d = np.array([M[0, 2] * k, M[1, 2] * k, np.arctan2(M[1, 0], M[0, 0]), np.log(np.hypot(M[0, 0], M[1, 0]))])
            out.append(out[-1] + d)
        prev = g
    return np.array(out)
def cuts(p):                                          # frames where a new picture starts: one lone jump, unlike a fast pan
    g = [f.astype(int) for f in frames(p, 72, 128, "scale=72:128", "gray", 1)]; d = [0] + [np.abs(a - b).mean() for a, b in zip(g, g[1:])] + [0]
    return [0] + [k for k in range(1, len(g)) if d[k] > 25 and d[k] > 2 * max(d[k - 1], d[k + 1])] + [len(g)]
def tremble(P): return float(np.sqrt(((P[:, :2] - G(P[:, :2], 8, axis=0, mode="nearest")) ** 2).sum(1).mean()))
def need(C, W, H):                                    # zoom needed so that the corrected frame has no empty edge
    c, s = np.cos(C[:, 2]), np.abs(np.sin(C[:, 2])); e = np.exp(C[:, 3])
    return np.maximum((c + s * H / W) / e + 2 * np.abs(C[:, 0]) / W, (c + s * W / H) / e + 2 * np.abs(C[:, 1]) / H) + .004
def main(src, dst, Z=1.22):
    W, H, rate = info(src); P = path(src); n = len(P); K = cuts(src)
    if n < 8: subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-c", "copy", dst], check=True); print("too short, copied"); return
    # strongest path inside the crop: smooth, clip to the allowed box, repeat. A shot that fits the box ends up locked like a
    # tripod; a real turn is followed, but as one even glide. Angle up to 1.5 deg and scale up to 1 % are corrected too.
    am, sm = np.deg2rad(1.5), .01; rot = np.sin(am)
    box = np.maximum(np.array([W / 2 * (Z - 1 - rot * H / W - sm - .006), H / 2 * (Z - 1 - rot * W / H - sm - .006), am, sm]), [4, 4, 0, 0]) * .9
    C = []; ZZ = []
    for i, j in zip(K, K[1:]):
        R = P[i:j]; Q = R.copy()
        for r in range(1500): Q = np.clip(G(Q, 5 if r % 3 else 15, axis=0, mode="nearest"), R - box, R + box)
        q = np.clip(G(Q, 4, axis=0, mode="nearest") - R, -box / .9, box / .9); C.append(q); ZZ += [max(1.0, float(need(q, W, H).max()))] * (j - i)
    c = np.concatenate(C)
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", rate, "-i", "-", "-vf", "unsharp=5:5:0.35,scale=out_color_matrix=bt709:out_range=tv,setsar=1",
        "-c:v", "libx264", "-preset", "fast", "-crf", "13", "-pix_fmt", "yuv420p", "-color_range", "tv", dst], stdin=subprocess.PIPE)
    for t, f in enumerate(frames(src, W, H, "scale=in_color_matrix=bt709:in_range=tv", "bgr24", 3)):
        x, y, a, s = c[t]; z = ZZ[t]; k = z * np.exp(s); co, si = k * np.cos(a), k * np.sin(a)
        enc.stdin.write(cv2.warpAffine(f, np.array([[co, -si, W / 2 + z * x - co * W / 2 + si * H / 2], [si, co, H / 2 + z * y - si * W / 2 - co * H / 2]]), (W, H), flags=cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REPLICATE).tobytes())
    enc.stdin.close(); assert enc.wait() == 0 and t + 1 == n, (t + 1, n)
    O = path(dst); L = [(i, j) for i, j in zip(K, K[1:]) if j - i > 7]
    print(f"{n} frames  zoom {max(ZZ):.3f}  tremble " + ", ".join(f"{tremble(P[i:j]):5.1f} -> {tremble(O[i:j]):5.1f}" for i, j in L) + " px")
if __name__ == "__main__": main(sys.argv[1], sys.argv[2], float(sys.argv[3]) if len(sys.argv) > 3 else 1.22)
