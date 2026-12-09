"""Proves search inside a long video.

Part 1, known answer: take a real moment at a known time, re-decode it with a tighter crop and a
colour shift so it is not the same pixels, search with it, and measure how far the returned in point is.
Part 2, by eye: a text search limited to the file, with a sheet of the frames at the returned in and out.
"""
import json
import sys
from pathlib import Path

import numpy as np

from storyengine import clipmodel, config, indexer, match, media, store, strips

OUT = Path(__file__).parent / "results"


def known_answer(aid, model, probes=20, seed=7):
    a = store.asset(aid)
    rng = np.random.default_rng(seed)
    errs, ok = [], 0
    mdl = clipmodel.get(model)
    t, v = indexer.load_frames(model, aid)
    for _ in range(probes):
        at = float(rng.uniform(5, a["dur"] - 8))
        _, fr = media.frames(a["path"], fps=1.5, size=280, start=at, dur=2.0)
        if len(fr) < 2:
            continue
        crop = (fr[:, 28:252, 28:252].astype(float) * rng.uniform(0.85, 1.1)).clip(0, 255).astype("uint8")
        q = mdl.embed_frames(crop)
        keys = q[np.linspace(0, len(q) - 1, 3).astype(int)]
        s, e, _ = match.best_window(t, v, keys, 0, a["dur"], a["dur"], 2.0)
        errs.append(abs(s - at))
        ok += abs(s - at) <= 1.0
    return {"probes": len(errs), "within_1s": ok, "median_error_s": round(float(np.median(errs)), 2),
            "max_error_s": round(float(np.max(errs)), 2)}


def by_eye(aid, model, text):
    a = store.asset(aid)
    q = clipmodel.get(model).embed_text([text])[0]
    t, v = indexer.load_frames(model, aid)
    s, e, score = match.best_window(t, v, np.vstack([q] * 3), 0, a["dur"], a["dur"], 4.0)
    p = strips.sheet([{"path": a["path"], "source_start": s, "source_end": e, "label": f"{s:.1f}-{e:.1f}"}],
                     OUT / f"long_{aid[:8]}_{text[:12].replace(' ', '_')}.jpg", n=4, width=240, title=text)
    return {"text": text, "source_start": round(s, 2), "source_end": round(e, 2), "score": round(score, 3), "sheet": p}


if __name__ == "__main__":
    aid = sys.argv[1]
    m = sys.argv[2] if len(sys.argv) > 2 else config.ACTIVE_MODEL
    print(json.dumps(known_answer(aid, m)))
    for text in sys.argv[3:]:
        print(json.dumps(by_eye(aid, m, text)))
