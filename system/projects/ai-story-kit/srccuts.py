# srccuts.py (2026-12-15, glitch-audit engine fix): what is INSIDE a source clip, measured once per file and cached.
#   - cuts:  the clip's own edits (a downloaded clip carries them). A cut is a motion-compensated jump: frame i is warped onto
#            frame i+1 with optical flow and what is left over is the "residual". Camera motion (sports, drone, handheld) warps
#            away; a new picture does not. Plain frame difference cannot tell them apart (Shared Gold h_run: d 25-33 on EVERY
#            frame of a sprint, no cut; Hayun meet.mp4: inserted frames d 25-50). Cut = residual > 12 and > 3x the local median.
#   - dark:  per frame, the share of pixels darker than luma 30 (of 255) - the near-black test (Hedy icon_alldark, Buffett black.jpg).
#   - vlen:  the VIDEO stream's real length (frames / fps), not the container's: the audio track can be longer.
# Used by engine.py. CLI:  python srccuts.py <clip> [t0 t1]   prints fps, length and the cuts (and any in t0..t1).
import os, sys, json, hashlib, subprocess
import numpy as np

VERSION = 2
W, H = 90, 160
CACHE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "_cache", "srccuts")
DARK_LUMA = 30


def _key(path):
    st = os.stat(path)
    return hashlib.sha1(f"{os.path.abspath(path).lower()}|{st.st_size}|{int(st.st_mtime)}|v{VERSION}".encode()).hexdigest()[:16]


def _fps(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=r_frame_rate", "-of", "csv=p=0", path],
                         capture_output=True, text=True).stdout.strip().split()
    try:
        a, b = out[0].strip(",").split("/")
        return float(a) / float(b) if float(b) else 30.0
    except Exception:
        return 30.0


def measure(path):
    """-> {"fps", "n", "vlen", "r": [residual per frame pair], "cuts": [time of the first frame of each new picture], "dark": [...]}"""
    os.makedirs(CACHE, exist_ok=True)
    cp = os.path.join(CACHE, _key(path) + ".json")
    if os.path.exists(cp):
        try:
            return json.load(open(cp, encoding="utf-8"))
        except Exception:
            pass
    import cv2
    fps = _fps(path)
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-vf", f"scale={W}:{H},format=gray", "-f", "rawvideo", "-"], capture_output=True).stdout
    fr = np.frombuffer(raw, np.uint8)
    n = len(fr) // (W * H)
    fr = fr[: n * W * H].reshape(n, H, W)
    gx, gy = np.meshgrid(np.arange(W, dtype=np.float32), np.arange(H, dtype=np.float32))
    r = np.zeros(max(0, n - 1), np.float32)
    m = 6
    for i in range(n - 1):
        a, b = fr[i], fr[i + 1]
        fl = cv2.calcOpticalFlowFarneback(b, a, None, 0.5, 3, 9, 3, 5, 1.1, 0)
        wa = cv2.remap(a, gx + fl[..., 0], gy + fl[..., 1], cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        r[i] = np.abs(wa[m:-m, m:-m].astype(np.float32) - b[m:-m, m:-m].astype(np.float32)).mean()
    cuts = []
    for i in range(n - 1):
        nb = np.concatenate([r[max(0, i - 5):i], r[i + 1:i + 6]])
        med = float(np.median(nb)) if len(nb) else 0.0
        if r[i] > 12 and r[i] > 3 * max(med, 2.0):
            cuts.append(round((i + 1) / fps, 4))
    dark = [round(float((f < DARK_LUMA).mean()), 3) for f in fr]
    res = {"fps": fps, "n": int(n), "vlen": round(n / fps, 4), "r": [round(float(x), 2) for x in r], "cuts": cuts, "dark": dark}
    json.dump(res, open(cp, "w", encoding="utf-8"))
    return res


def photo_dark(path):
    """share of pixels darker than luma 30 in a still (cached the same way)"""
    os.makedirs(CACHE, exist_ok=True)
    cp = os.path.join(CACHE, _key(path) + ".p.json")
    if os.path.exists(cp):
        try:
            return json.load(open(cp, encoding="utf-8"))["dark"]
        except Exception:
            pass
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-frames:v", "1", "-vf", f"scale={W}:{H},format=gray", "-f", "rawvideo", "-"], capture_output=True).stdout
    a = np.frombuffer(raw, np.uint8)
    dk = round(float((a < DARK_LUMA).mean()), 3) if len(a) else 0.0
    json.dump({"dark": dk}, open(cp, "w", encoding="utf-8"))
    return dk


def bad_cuts(info, ms, d, pre=3, post=2):
    """source cuts that would show inside a played range [ms, ms+d]: inside it, within `pre` frames before the in-point (a stale first
    frame / seek slop) or within `post` frames after the out-point (rounding at the cut)."""
    f = 1.0 / info["fps"]
    return [c for c in info["cuts"] if ms - pre * f - 1e-6 < c < ms + d + post * f + 1e-6]


def clean_span(info, ms, d, max_shift=None, pre=3, post=2, avoid=()):
    """nearest in-point m to ms such that [m, m+d] is inside the video stream, crosses no source cut (with margins) and does not
    overlap any (a, b) in `avoid`. None if there is none (within max_shift)."""
    fps, vlen = info["fps"], info["vlen"]
    f = 1.0 / fps
    hi = vlen - d - f
    if hi < 0:
        return None
    best = None
    k = 0
    while True:
        moved = False
        for m in ((ms + k * f, ms - k * f) if k else (ms,)):
            m = round(m, 3)          # test the value the engine will PRINT (0.5333 tested clean, 0.533 printed sat 3 frames after a cut)
            if m < 0 or m > hi + 1e-9:
                continue
            moved = True
            if max_shift is not None and abs(m - ms) > max_shift:
                continue
            if bad_cuts(info, m, d, pre, post):
                continue
            if any(m < b_ - 2 * f and m + d > a_ + 2 * f for a_, b_ in avoid):
                continue
            best = round(m, 3)
            break
        if best is not None:
            return best
        k += 1
        if not moved and k * f > vlen + 1:
            return None
        if max_shift is not None and k * f > max_shift + f:
            return None


if __name__ == "__main__":
    info = measure(sys.argv[1])
    print(f"{sys.argv[1]}: fps {info['fps']:.3f}, {info['n']} frames, video {info['vlen']:.3f} s, {len(info['cuts'])} cuts: {info['cuts'][:60]}")
    if len(sys.argv) > 3:
        t0, t1 = float(sys.argv[2]), float(sys.argv[3])
        print("cuts touching", t0, "-", t1, ":", bad_cuts(info, t0, t1 - t0))
