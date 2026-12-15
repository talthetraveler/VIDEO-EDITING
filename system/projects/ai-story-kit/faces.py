# faces.py (2026-12-15, glitch-audit engine fix): face boxes in a source picture, for keeping captions off faces
# (Tal 2026-12-13: "make sure the captions are not covering me" ... "always"). CenterFace (deface), the same neural detector as
# system/scripts/face-eyes.py - Haar locked onto a hand there. Results cached per (file, time).
#   faces(path, t=None) -> [(x1, y1, x2, y2, score, mouth_y)] in 0-1 of the upright source frame (t=None: a still)
#   python faces.py <file> [t]
import os, sys, json, hashlib, subprocess
import numpy as np

CACHE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "_cache", "faces")
_CF = [None]


def _key(path, t):
    st = os.stat(path)
    return hashlib.sha1(f"{os.path.abspath(path).lower()}|{st.st_size}|{int(st.st_mtime)}|{t}|v4".encode()).hexdigest()[:16]


def faces(path, t=None, thr=0.5):
    tk = None if t is None else round(float(t), 2)
    os.makedirs(CACHE, exist_ok=True)
    cp = os.path.join(CACHE, _key(path, tk) + ".json")
    if os.path.exists(cp):
        try:
            return [tuple(x) for x in json.load(open(cp, encoding="utf-8"))]
        except Exception:
            pass
    import cv2
    if _CF[0] is None:
        from deface.centerface import CenterFace
        _CF[0] = CenterFace()
    args = ["ffmpeg", "-v", "error"] + ([] if tk is None else ["-ss", f"{max(0.0, tk):.3f}"]) + ["-i", path, "-frames:v", "1",
            "-vf", "scale='min(960,iw)':-2", "-f", "image2pipe", "-vcodec", "png", "-"]
    png = subprocess.run(args, capture_output=True).stdout
    out = []
    if png:
        img = cv2.imdecode(np.frombuffer(png, np.uint8), cv2.IMREAD_COLOR)
        if img is not None:
            h, w = img.shape[:2]
            cand = []
            # two passes: the picture as is, and shrunk to ~400 px inside a black border. CenterFace MISSES a face that fills the
            # frame (Mashaly's extreme close-up: nothing at full size, found at 0.33x padded) - the border makes it a normal face.
            for sc_, pad_ in ((1.0, 0.0), (min(1.0, 400 / max(w, h)), 0.5)):
                im_ = cv2.resize(img, (max(2, int(w * sc_) // 2 * 2), max(2, int(h * sc_) // 2 * 2))) if sc_ < 1 else img
                ph_, pw_ = int(im_.shape[0] * pad_), int(im_.shape[1] * pad_)
                if pad_:
                    im_ = cv2.copyMakeBorder(im_, ph_, ph_, pw_, pw_, cv2.BORDER_CONSTANT, value=(0, 0, 0))
                dets, lms = _CF[0](im_, threshold=thr)
                k_ = (im_.shape[1] - 2 * pw_) / w
                for j in range(len(dets)):
                    x1, y1, x2, y2, sc = [float(v) for v in dets[j][:5]]
                    lm = lms[j]
                    my = ((float(lm[7]) + float(lm[9])) / 2 - ph_) / k_ / h          # mouth corners (landmarks 3 and 4)
                    ey = ((float(lm[1]) + float(lm[3])) / 2 - ph_) / k_ / h          # eyes (landmarks 0 and 1)
                    yb = (y2 - ph_) / k_ / h
                    if my > ey:          # 2026-12-15c: the SAFE chin - the detector's box bottom or mouth + 1.0 x eye-to-mouth, whichever is LOWER on screen
                        yb = max(yb, my + 1.0 * (my - ey))          # (coordinator, Sugihara Rick / Winton close-ups: the 0.65 estimate of 12-15b sat above real chins)
                    cand.append(((x1 - pw_) / k_ / w, (y1 - ph_) / k_ / h, (x2 - pw_) / k_ / w, yb, sc, my))
            def iou(a, b):
                ix = max(0, min(a[2], b[2]) - max(a[0], b[0])); iy = max(0, min(a[3], b[3]) - max(a[1], b[1]))
                u = (a[2] - a[0]) * (a[3] - a[1]) + (b[2] - b[0]) * (b[3] - b[1]) - ix * iy
                return ix * iy / u if u > 0 else 0
            for c in sorted(cand, key=lambda c: -c[4]):
                if all(iou(c, o) < 0.4 for o in out):
                    out.append(c)
            out = [tuple(round(v, 4) for v in c) for c in out]
    json.dump(out, open(cp, "w", encoding="utf-8"))
    return out


def size(path):
    o = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height:stream_side_data=rotation",
                        "-of", "json", path], capture_output=True, text=True).stdout
    try:
        s = json.loads(o)["streams"][0]
        w, h = int(s["width"]), int(s["height"])
        rot = next((abs(int(x.get("rotation", 0))) for x in s.get("side_data_list", []) if "rotation" in x), 0)
        return (h, w) if rot in (90, 270) else (w, h)
    except Exception:
        return (1080, 1920)


if __name__ == "__main__":
    print(size(sys.argv[1]), faces(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else None))
