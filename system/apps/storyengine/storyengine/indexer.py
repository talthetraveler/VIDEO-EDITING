"""Source footage to timestamped segments. Incremental: a file is only redone when it or the model changes."""
import time

import numpy as np

from . import clipmodel, config, media, store, vectors


def frame_file(model, aid):
    d = config.DATA / "frames" / model
    d.mkdir(parents=True, exist_ok=True)
    return d / f"{aid}.npz"


def load_frames(model, aid):
    f = frame_file(model, aid)
    if not f.exists():
        return None, None
    z = np.load(f)
    return z["t"], z["v"]


def shots(t, v):
    """Shot edges from a sharp drop between neighbouring frames. Returns [(start_idx, end_idx)]."""
    if len(t) == 0:
        return []
    sim = (v[1:] * v[:-1]).sum(1)
    cuts = [0] + [i + 1 for i, s in enumerate(sim) if s < config.SHOT_CHANGE_COS] + [len(t)]
    return [(a, b) for a, b in zip(cuts, cuts[1:]) if b > a]


def windows(start, end):
    """2-5 s windows across [start, end]. Short spans give one window, or none under a second."""
    n = end - start
    if n < 1.0:
        return []
    if n <= config.SEG_MAX:
        return [(start, end)]
    out, s = [], start
    while s + config.SEG_LEN < end:
        out.append((s, s + config.SEG_LEN))
        s += config.SEG_STRIDE
    if end - out[-1][1] > 0.5:
        out.append((end - config.SEG_LEN, end))
    return out


def segments_for(t, v, dur):
    half = 0.5 / config.FRAME_FPS
    out = []
    for n, (a, b) in enumerate(shots(t, v)):
        s = max(t[a] - half, 0.0)
        e = min(t[b - 1] + half, dur or t[b - 1] + half)
        out += [(n, float(x), float(y)) for x, y in windows(s, e)]
    return out


def _is_current(aid, model, chash):
    r = store.one("SELECT content_hash,model_version FROM indexed WHERE asset_id=? AND model=?", (aid, model))
    return bool(r) and r["content_hash"] == chash and r["model_version"] == config.MODEL_VERSION


def index_asset(aid, models=None, force=False):
    """Returns {'status', 'frames', 'seconds', 'dur'}. One decode serves every model."""
    a = store.asset(aid)
    if not a or not a["path"]:
        return {"status": "no-source"}
    if a["excluded"]:
        return {"status": "excluded"}
    models = models or [config.ACTIVE_MODEL]
    chash = media.quick_hash(a["path"])
    todo = [m for m in models if force or not _is_current(aid, m, chash)]
    if not todo:
        return {"status": "current"}
    t0 = time.time()
    p = media.probe(a["path"])
    store.run("""UPDATE assets SET dur=?,width=?,height=?,fps=?,orientation=?,has_audio=?,hdr=?,content_hash=?
                 WHERE id=?""", (p["dur"], p.get("width"), p.get("height"), p.get("fps"), p.get("orientation"),
                                 p["has_audio"], p.get("hdr"), chash, aid))
    t, fr = media.frames(a["path"], fps=config.FRAME_FPS, size=224)
    if len(t) == 0:
        return {"status": "no-frames"}
    segs = None
    for m in todo:
        mdl = clipmodel.get(m)
        v = mdl.embed_frames(fr)
        np.savez_compressed(frame_file(m, aid), t=t.astype("float32"), v=v.astype("float32"))
        if segs is None:
            have = store.q("SELECT id,shot,source_start,source_end FROM segments WHERE asset_id=? ORDER BY id", (aid,))
            if have and not force:
                segs = have
            else:
                store.run("DELETE FROM segments WHERE asset_id=?", (aid,))
                new = segments_for(t, v, p["dur"]) or [(0, 0.0, float(p["dur"]))]
                store.many("INSERT OR IGNORE INTO segments(asset_id,shot,source_start,source_end) VALUES(?,?,?,?)",
                           [(aid, n, s, e) for n, s, e in new])
                segs = store.q("SELECT id,shot,source_start,source_end FROM segments WHERE asset_id=? ORDER BY id",
                               (aid,))
        ids, vecs = [], []
        for s in segs:
            keep = (t >= s["source_start"]) & (t <= s["source_end"])
            x = v[keep] if keep.any() else v[[int(np.argmin(np.abs(t - s["source_start"])))]]
            c = x.mean(0)
            vecs.append(c / max(np.linalg.norm(c), 1e-9))
            ids.append(s["id"])
        vectors.remove(m, ids)
        vectors.add(m, ids, np.vstack(vecs))
        store.run("INSERT OR REPLACE INTO indexed VALUES(?,?,?,?,?,?,?)",
                  (aid, m, config.MODEL_VERSION, chash, len(t), p["dur"], time.time()))
    return {"status": "indexed", "frames": len(t), "seconds": time.time() - t0, "dur": p["dur"]}


def index_many(ids, models=None, progress=None, save_every=25):
    done = 0
    stats = {"indexed": 0, "current": 0, "failed": 0, "footage_s": 0.0, "wall_s": 0.0}
    t0 = time.time()
    for i, aid in enumerate(ids):
        if media.free_c_gb() < config.MIN_FREE_C_GB:
            stats["stopped"] = "C: drive under the free-space floor"
            break
        try:
            r = index_asset(aid, models)
        except Exception as e:  # one bad file must not stop a long run
            r = {"status": "failed", "error": str(e)[:200]}
        if r["status"] == "indexed":
            stats["indexed"] += 1
            stats["footage_s"] += r.get("dur") or 0
            done += 1
        elif r["status"] == "current":
            stats["current"] += 1
        else:
            stats["failed"] += 1
        if done and done % save_every == 0:
            for m in models or [config.ACTIVE_MODEL]:
                vectors.save(m)
        if progress:
            progress(i + 1, len(ids), r)
    for m in models or [config.ACTIVE_MODEL]:
        vectors.save(m)
    stats["wall_s"] = time.time() - t0
    return stats
