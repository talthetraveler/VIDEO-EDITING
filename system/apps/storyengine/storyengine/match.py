"""Footage matching. Stage A: vectors. Stage B: frames, motion, colour. Then one global assignment.

Every candidate keeps each sub-score on its own, plus the weighted final score.
A score that could not be computed is None and its weight is shared out, never guessed.
"""
import numpy as np
from scipy.optimize import linear_sum_assignment

from . import clipmodel, config, indexer, media, motion, store, vectors

# Where cosines of unrelated and of near-identical frames sit, per model. Measured on the demo corpus.
COS_RANGE = {"clip-b32": (0.45, 0.92), "siglip-b16": (0.30, 0.88)}
ROLE_TEXT = {"hook": "a striking eye catching moment with a person", "middle": "a person travelling",
             "close": "a beautiful wide final moment"}


def _rescale(c, model):
    lo, hi = COS_RANGE[model]
    return float(np.clip((c - lo) / (hi - lo), 0, 1))


def _cos(a, b):
    a, b = np.asarray(a, float), np.asarray(b, float)
    return float(a @ b / max(np.linalg.norm(a) * np.linalg.norm(b), 1e-9))


def stage_a(query_vec, model, slot_dur, k=None, exclude=()):
    """Top moments by vector. Keeps segments in usable files and those long enough for the slot."""
    k = k or config.STAGE_A_K
    hits = vectors.search(model, query_vec, k * 4)
    if not hits:
        return []
    ids = ",".join(str(h[0]) for h in hits)
    rows = {r["id"]: r for r in store.q(f"""SELECT s.*, a.dur adur, a.excluded, a.kids, a.dup_of, a.path, a.name,
        a.star, a.cinematic_ok, a.orientation, a.country, a.top FROM segments s JOIN assets a ON a.id=s.asset_id
        WHERE s.id IN ({ids})""")}
    out, seen = [], {}
    for sid, c in hits:
        r = rows.get(sid)
        if not r or r["excluded"] or not r["path"] or r["asset_id"] in exclude:
            continue
        if (r["adur"] or 0) < slot_dur:
            continue          # never stretch a short clip into a long slot
        key = (r["asset_id"], r["shot"])
        seen[key] = seen.get(key, 0) + 1
        if seen[key] > 2:
            continue
        out.append({**r, "cos": c})
        if len(out) >= k:
            break
    return out


def best_window(t, v, keyvecs, seg_start, seg_end, adur, slot):
    """Slides the slot across the moment. Returns (start, end, ordered frame score)."""
    lo = max(seg_start - slot / 2, 0)
    hi = min(max(seg_end, seg_start + slot) + slot / 2, adur)
    if hi - lo < slot:
        lo, hi = max(hi - slot, 0), hi
    best = (lo, lo + slot, -1.0)
    n = len(keyvecs)
    for s in np.arange(lo, max(hi - slot, lo) + 1e-6, 0.25):
        pts = [s + slot * (i + 0.5) / n for i in range(n)]
        idx = [int(np.argmin(np.abs(t - p))) for p in pts]
        score = float(np.mean([(v[j] * keyvecs[i]).sum() for i, j in enumerate(idx)]))
        if score > best[2]:
            best = (float(s), float(s + slot), score)
    return best


def stage_b(scene, query_mean, keyvecs, cands, model, slot, text_vec=None, flow_top=12, fixed=None):
    mdl = clipmodel.get(model)
    out = []
    for c in cands[:config.STAGE_B_K]:
        t, v = indexer.load_frames(model, c["asset_id"])
        if t is None:
            continue
        s, e, seq = best_window(t, v, keyvecs, c["source_start"], c["source_end"], c["adur"], slot)
        keep = (t >= s) & (t <= e)
        w = v[keep] if keep.any() else v[[int(np.argmin(np.abs(t - s)))]]
        m = w.mean(0)
        m /= max(np.linalg.norm(m), 1e-9)
        sub = {"semantic": _rescale(float(m @ query_mean), model)}
        seq_s = _rescale(seq, model)
        if scene.get("activity"):
            sub["action"] = 0.6 * seq_s + 0.4 * _cos(mdl.label_probs(m, "activity"), scene["activity"]["p"])
            sub["framing"] = _cos(mdl.label_probs(m, "framing"), scene["framing"]["p"])
            sub["emotion"] = _cos(mdl.label_probs(m, "emotion"), scene["emotion"]["p"])
        else:
            sub.update(action=seq_s, framing=None, emotion=None)
        sub["narrative"] = _rescale(float(m @ text_vec), model) if text_vec is not None else None
        sub["camera"] = None
        sub["color"] = None
        sub["quality"] = min((c.get("star") or 1) / 3, 1) * 0.7 + 0.3 * int(bool(c.get("cinematic_ok")))
        out.append({"reference_scene_id": scene.get("id"), "source_asset_id": c["asset_id"], "name": c["name"],
                    "path": c["path"], "country": c.get("country"), "shot": c["shot"], "source_start": round(s, 2),
                    "source_end": round(e, 2), "sub": sub})
    for o in out:
        o["similarity_score"] = _final(o["sub"])
    out.sort(key=lambda o: -o["similarity_score"])
    for o in out[:flow_top]:
        if scene.get("camera"):
            cm = motion.for_range(o["source_asset_id"], o["path"], o["source_start"], o["source_end"])
            o["sub"]["camera"] = motion.similarity(scene["camera"], cm)
            o["camera_label"] = motion.label(cm)
        if scene.get("color"):
            o["sub"]["color"] = _color(o, scene["color"])
        o["similarity_score"] = _final(o["sub"])
    out.sort(key=lambda o: -o["similarity_score"])
    for o in out:
        o["confidence"] = confidence(o["similarity_score"])
        o["reason"] = reason(o)
    return out


def _color(o, want):
    from .reference import color_stats
    f = media.frame_at(o["path"], (o["source_start"] + o["source_end"]) / 2, width=160)
    if f is None:
        return None
    c = color_stats(np.array([f]))
    d = np.sqrt(((c["L"] - want["L"]) / 100) ** 2 + ((c["a"] - want["a"]) / 40) ** 2 + ((c["b"] - want["b"]) / 40) ** 2)
    return float(np.exp(-d * 2))


def _final(sub):
    w = {k: config.WEIGHTS[k] for k, v in sub.items() if v is not None and k in config.WEIGHTS}
    return round(sum(sub[k] * x for k, x in w.items()) / max(sum(w.values()), 1e-9), 4)


def confidence(score):
    return "high" if score >= config.HIGH_CONFIDENCE else "medium" if score >= config.LOW_CONFIDENCE else "low"


def reason(o):
    s = {k: v for k, v in o["sub"].items() if v is not None}
    top = sorted(s, key=s.get, reverse=True)[:3]
    low = min(s, key=s.get)
    return "Strongest on " + ", ".join(f"{k} {s[k]:.2f}" for k in top) + f"; weakest on {low} {s[low]:.2f}"


def match_scene(rid, scene, model=None):
    from . import reference
    model = model or config.ACTIVE_MODEL
    keys, mean = reference.scene_vectors(rid, scene, model)
    return stage_b(scene, mean, keys, stage_a(mean, model, scene["dur"]), model, scene["dur"])


def assign(per_slot):
    """Global assignment: one shot of one file per slot. per_slot: list of candidate lists.

    Returns the chosen candidate or None per slot. Slots under the confidence floor stay empty.
    """
    cols = {}
    for cands in per_slot:
        for c in cands:
            cols.setdefault((c["source_asset_id"], c.get("shot")), len(cols))
    if not cols:
        return [None] * len(per_slot)
    score = np.full((len(per_slot), len(cols)), -1.0)
    pick = {}
    for i, cands in enumerate(per_slot):
        for c in cands:
            j = cols[(c["source_asset_id"], c.get("shot"))]
            if c["similarity_score"] > score[i, j]:
                score[i, j] = c["similarity_score"]
                pick[(i, j)] = c
    rows, columns = linear_sum_assignment(-score)
    out = [None] * len(per_slot)
    for i, j in zip(rows, columns):
        if score[i, j] >= config.LOW_CONFIDENCE:
            out[i] = pick[(i, j)]
    return out


def match_template(tmpl, model=None, progress=None):
    per = []
    for i, sc in enumerate(tmpl["scenes"]):
        per.append(match_scene(tmpl["ref_id"], sc, model))
        if progress:
            progress(i + 1, len(tmpl["scenes"]))
    chosen = assign(per)
    return [{"scene": s, "candidates": c[:config.TOP_N], "chosen": x,
             "status": "matched" if x else "gap"} for s, c, x in zip(tmpl["scenes"], per, chosen)]
