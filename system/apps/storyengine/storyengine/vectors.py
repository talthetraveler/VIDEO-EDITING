"""Exact cosine search with a faiss flat index, keyed by segment id, one index per model."""
import threading

import faiss
import numpy as np

from . import config

_lock = threading.Lock()
_open = {}


def _path(model):
    d = config.FAST / "faiss"
    d.mkdir(parents=True, exist_ok=True)
    return d / f"{model}.index"


def index(model, dim=None):
    key = (str(config.FAST), model)
    with _lock:
        ix = _open.get(key)
        if ix is None:
            p = _path(model)
            if p.exists():
                ix = faiss.read_index(str(p))
            elif dim:
                ix = faiss.IndexIDMap2(faiss.IndexFlatIP(dim))
            else:
                return None
            _open[key] = ix
        return ix


def add(model, ids, vecs):
    vecs = np.asarray(vecs, dtype="float32")
    ix = index(model, vecs.shape[1])
    with _lock:
        ix.add_with_ids(vecs, np.asarray(ids, dtype="int64"))


def remove(model, ids):
    ix = index(model)
    if ix is not None and len(ids):
        with _lock:
            ix.remove_ids(np.asarray(ids, dtype="int64"))


def save(model):
    ix = index(model)
    if ix is not None:
        with _lock:
            faiss.write_index(ix, str(_path(model)))


def size(model):
    ix = index(model)
    return ix.ntotal if ix is not None else 0


def search(model, vec, k):
    """Returns [(segment_id, cosine)], best first."""
    ix = index(model)
    if ix is None or ix.ntotal == 0:
        return []
    v = np.asarray(vec, dtype="float32").reshape(1, -1)
    with _lock:
        s, i = ix.search(v, min(k, ix.ntotal))
    return [(int(a), float(b)) for a, b in zip(i[0], s[0]) if a != -1]


def reset_cache():
    _open.clear()
