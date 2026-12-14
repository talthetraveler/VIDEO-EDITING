# faces.py - where is HIS face, frame by frame? CenterFace (deface) on the A-roll film and on every punch/snap segment.
#   python tools/faces.py <plan.json> -> _review/faces_<plan>.json : per window [t0,t1] the face box (px, 1080x1920) at
#   every 0.2 s, and its union (top = hairline, bot = chin). Text below the face must start at chin + 40 px; text above
#   must end over the crown (~0.35 face-box above the top).
import json, os, subprocess, sys
import numpy as np, cv2
from deface.centerface import CenterFace
P = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
cf = CenterFace()


def frame(src, t):
    png = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{max(0, t):.3f}", "-i", src, "-frames:v", "1", "-f", "image2pipe", "-vcodec", "png", "-"],
                         capture_output=True).stdout
    return cv2.imdecode(np.frombuffer(png, np.uint8), cv2.IMREAD_COLOR) if png else None


def face(img):
    dets, _ = cf(img, threshold=0.4)
    if len(dets) == 0:
        return None
    j = max(range(len(dets)), key=lambda k: (dets[k][2] - dets[k][0]) * (dets[k][3] - dets[k][1]))
    x1, y1, x2, y2 = [float(v) for v in dets[j][:4]]
    return [round(x1), round(y1), round(x2), round(y2)]


if __name__ == "__main__":
    plan = json.load(open(sys.argv[1], encoding="utf-8"))
    film = os.path.join(P, plan["film"]); SEG = plan["segDir"]
    wins = plan["faceWindows"]                     # [[t0, t1, src_kind ("film" | seg id)], ...]
    out = []
    def stream(src, ss, dur):
        """decode once at 5 fps, half size (seeking a long-GOP file per sample took ~8 s a frame)"""
        raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{ss:.3f}", "-t", f"{dur:.3f}", "-i", src, "-vf", "fps=5,scale=540:960",
                              "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], capture_output=True).stdout
        fs = len(raw) // (540 * 960 * 3)
        return [np.frombuffer(raw[i * 540 * 960 * 3:(i + 1) * 540 * 960 * 3], np.uint8).reshape(960, 540, 3) for i in range(fs)]
    for t0, t1, kind in wins:
        frames = stream(film, t0, t1 - t0) if kind == "film" else stream(os.path.join(SEG, kind + ".mp4"), 0, t1 - t0)
        boxes = []
        n = len(frames)
        for i, img in enumerate(frames):
            b = face(img)
            boxes.append([round(t0 + i / 5, 2), [v * 2 for v in b] if b else None])
        got = [b for _, b in boxes if b]
        u = [min(b[0] for b in got), min(b[1] for b in got), max(b[2] for b in got), max(b[3] for b in got)] if got else None
        out.append({"t0": t0, "t1": t1, "src": kind, "union": u, "found": len(got), "of": n, "boxes": boxes})
        print(f"{t0:6.2f}-{t1:6.2f} {kind:12s} face {u}  ({len(got)}/{n})")
    name = os.path.splitext(os.path.basename(sys.argv[1]))[0]
    json.dump(out, open(os.path.join(P, "_review", f"faces_{name}.json"), "w"), indent=1)
