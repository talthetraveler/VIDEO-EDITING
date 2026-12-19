# CAPTION vs FACE - does any caption sit on a face? (Tal 2026-12-13, "always": no caption on a face.)
#
#   python system/scripts/capface-check.py <slug>        (reads projects/<slug>/cues.json + the RAW named in edit.json)
#
# For every cue it grabs the RAW frame (no captions on it) at the cue's middle, finds the faces (Haar, vendored
# OpenCV 4.10 as face-box.py), grows each head box down to the chin (+25 % of its height), and tests it against the
# caption's own box (cues.json x-centred w, y, h in 1080x1920). Exit 1 lists every hit. A miss by the detector is
# possible (profile, motion blur), so it also writes <slug>/_review/capface.jpg: every cue frame with both boxes drawn,
# to LOOK at, not only to trust.
import sys, os, json, subprocess
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "vendor/cv410"))
import numpy as np, cv2

slug = sys.argv[1]
SYS = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(SYS, "projects", slug)
cfg = json.load(open(os.path.join(P, "edit.json"), encoding="utf-8"))
raw = os.path.join(P, cfg["out"])
cues = json.load(open(os.path.join(P, "cues.json"), encoding="utf-8"))["cues"]
H = cv2.data.haarcascades
front = cv2.CascadeClassifier(H + "haarcascade_frontalface_default.xml")
alt = cv2.CascadeClassifier(H + "haarcascade_frontalface_alt2.xml")
prof = cv2.CascadeClassifier(H + "haarcascade_profileface.xml")


def frame(t):
    r = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.3f}", "-i", raw, "-frames:v", "1", "-vf", "scale=540:960",
                        "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], capture_output=True)
    a = np.frombuffer(r.stdout, np.uint8)
    return a.reshape(960, 540, 3).copy() if a.size == 960 * 540 * 3 else None


def faces(img):
    g = cv2.equalizeHist(cv2.cvtColor(img, cv2.COLOR_BGR2GRAY))
    f1 = [tuple(int(v) for v in b) for b in front.detectMultiScale(g, 1.08, 6, minSize=(40, 40))]
    f2 = [tuple(int(v) for v in b) for b in alt.detectMultiScale(g, 1.08, 6, minSize=(40, 40))]
    near = lambda a, b: abs(a[0] - b[0]) < a[2] * 0.5 and abs(a[1] - b[1]) < a[3] * 0.5
    # Haar also "finds" faces in a printed shirt or a necklace (dose-5328: 2 false hits on the old render). The two
    # frontal cascades rarely agree on a false one, so a face both find is kept; if they agree on none, the biggest
    # box of either is kept (a real head is the biggest thing either finds).
    keep = [a for a in f1 if any(near(a, b) for b in f2)]
    if not keep and (f1 or f2):
        keep = [max(f1 + f2, key=lambda b: b[2])]
    if not keep:
        pr = [tuple(int(v) for v in b) for b in prof.detectMultiScale(g, 1.08, 6, minSize=(40, 40))]
        pr += [(540 - x - w, y, w, h) for (x, y, w, h) in prof.detectMultiScale(cv2.flip(g, 1), 1.08, 6, minSize=(40, 40))]
        keep = [max(pr, key=lambda b: b[2])] if pr else []
    return [(x * 2, y * 2, w * 2, int(h * 2 * 1.25)) for (x, y, w, h) in keep]      # 1080x1920, chin included


hits, tiles, nofaces = [], [], 0
for c in cues:
    t = (c["at"] + c["to"]) / 2
    img = frame(t)
    if img is None:
        continue
    cx0 = (1080 - c["w"]) / 2
    cap = (cx0, c["y"], cx0 + c["w"], c["y"] + c["h"])
    F = faces(img)
    nofaces += not F
    bad = [f for f in F if not (f[0] + f[2] < cap[0] or f[0] > cap[2] or f[1] + f[3] < cap[1] or f[1] > cap[3])]
    if bad:
        hits.append((round(t, 2), c["text"]))
    tile = img.copy()
    for (x, y, w, h) in F:
        cv2.rectangle(tile, (x // 2, y // 2), ((x + w) // 2, (y + h) // 2), (0, 0, 255) if bad else (0, 255, 0), 2)
    cv2.rectangle(tile, (int(cap[0] / 2), int(cap[1] / 2)), (int(cap[2] / 2), int(cap[3] / 2)), (255, 255, 0), 2)
    cv2.putText(tile, f"{t:.1f}", (8, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (255, 255, 255), 2)
    tiles.append(cv2.resize(tile, (135, 240)))

if tiles:
    cols = 12
    while len(tiles) % cols:
        tiles.append(np.zeros_like(tiles[0]))
    sheet = np.vstack([np.hstack(tiles[i:i + cols]) for i in range(0, len(tiles), cols)])
    os.makedirs(os.path.join(P, "_review"), exist_ok=True)
    cv2.imwrite(os.path.join(P, "_review", "capface.jpg"), sheet, [cv2.IMWRITE_JPEG_QUALITY, 80])
print(f"capface {slug}: {len(cues)} cues, {len(hits)} on a face, {nofaces} frames with no face found -> _review/capface.jpg")
for t, txt in hits:
    print(f"  ON A FACE at {t}s: {txt!r}")
sys.exit(1 if hits else 0)
