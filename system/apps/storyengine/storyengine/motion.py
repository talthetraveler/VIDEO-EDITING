"""Camera movement from dense optical flow, cached per source range."""
import json

import cv2
import numpy as np

from . import media, store

FEATURES = ("pan", "tilt", "zoom", "shake", "energy")


def flow_features(frames, fps):
    """frames: uint8 NHWC. Returns the five features in fractions of frame width per second."""
    gray = [cv2.cvtColor(f, cv2.COLOR_RGB2GRAY) for f in frames]
    if len(gray) < 2:
        return dict.fromkeys(FEATURES, 0.0)
    h, w = gray[0].shape
    ys, xs = np.mgrid[0:h, 0:w].astype("float32")
    xs, ys = (xs - w / 2) / w, (ys - h / 2) / h
    r2 = (xs ** 2 + ys ** 2).sum()
    pans, tilts, zooms, resid, mags = [], [], [], [], []
    for a, b in zip(gray, gray[1:]):
        f = cv2.calcOpticalFlowFarneback(a, b, None, 0.5, 2, 15, 2, 5, 1.1, 0)
        dx, dy = f[..., 0] / w, f[..., 1] / h
        mx, my = float(dx.mean()), float(dy.mean())
        z = float((((dx - mx) * xs + (dy - my) * ys).sum()) / r2)
        ex = dx - mx - z * xs
        ey = dy - my - z * ys
        pans.append(mx); tilts.append(my); zooms.append(z)
        resid.append(float(np.sqrt((ex ** 2 + ey ** 2).mean())))
        mags.append(float(np.sqrt((dx ** 2 + dy ** 2).mean())))
    p = np.array(pans) * fps
    t = np.array(tilts) * fps
    return {"pan": float(p.mean()), "tilt": float(t.mean()), "zoom": float(np.mean(zooms) * fps),
            "shake": float(np.hypot(p.std(), t.std())), "energy": float(np.mean(mags) * fps)}


def label(m):
    if m["energy"] < 0.015:
        return "static"
    if m["shake"] > 2.0 * max(abs(m["pan"]), abs(m["tilt"]), abs(m["zoom"]), 1e-4):
        return "handheld"
    a = {"pan": abs(m["pan"]), "tilt": abs(m["tilt"]), "zoom": abs(m["zoom"])}
    return max(a, key=a.get)


def similarity(a, b):
    """1 for the same camera move, towards 0 as direction and speed part ways."""
    va = np.array([a[k] for k in ("pan", "tilt", "zoom")])
    vb = np.array([b[k] for k in ("pan", "tilt", "zoom")])
    d = np.linalg.norm(va - vb) + abs(a["shake"] - b["shake"]) + abs(a["energy"] - b["energy"])
    return float(np.exp(-d / 0.25))


def for_range(aid, path, start, end):
    s, e = round(start, 2), round(end, 2)
    row = store.one("SELECT vec FROM motion WHERE asset_id=? AND source_start=? AND source_end=?", (aid, s, e))
    if row:
        return json.loads(row["vec"])
    fps = 6.0
    _, fr = media.frames(path, fps=fps, size=224, start=s, dur=min(e - s, 3.0))
    m = flow_features(fr, fps)
    store.run("INSERT OR REPLACE INTO motion VALUES(?,?,?,?)", (aid, s, e, json.dumps(m)))
    return m
