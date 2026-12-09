# TIDY THE IN AND OUT POINT OF EVERY SPEECH BEAT - so no word is clipped and no line snaps shut.
#
#   import sys; sys.path.insert(0, "../../scripts"); from tidy_beats import tidy
#   beats = tidy(beats)                      # in a project's make-edit.py, before edit.json is written
#
# Tal, 2026-11-14: "review all videos make sure they're all perfect, in every way". Measured on the six
# drafts that day: 61 of 130 hand-typed out-points sat under 0.2 s after the last word, three clipped a
# word outright, and one pair of two-camera beats overlapped by 0.16 s (the same "Oh" twice). Hand-typed
# times are where that comes from, so the rule is applied by measurement instead (LESSONS 222):
#
#   in  = first word - 0.12 s        out = last word + 0.42 s
#   ...and when another word sits inside that margin, the cut goes to the QUIETEST 20 ms between the
#   two words in the source audio, never to a transcript time (aligned word ends run 30-100 ms early).
#
# A lead longer than 0.30 s or a tail longer than 0.50 s is left alone: that is a deliberate hold
# (a walk-in, a reaction). Beats with nocue / mute / "keep": true are not touched. Two consecutive beats
# that continue the same sound (a camera switch) are joined at one shared cut, so nothing repeats or drops.
import glob, json, subprocess
import numpy as np

ROOT = "C:/Users/taldo/Downloads/videos to edit/system/projects/_frameio/cache/"
LEAD, TAIL, HOLD_IN, HOLD_OUT = 0.12, 0.42, 0.30, 0.50
_w, _d = {}, {}


def words(cid):
    if cid not in _w:
        # exact id first: an 8-char prefix is unique for Frame.io uuids but every local id starts "local-..."
        f = glob.glob(ROOT + "transcripts/" + cid + ".json") or glob.glob(ROOT + "transcripts/" + cid[:8] + "*.json")
        _w[cid] = (json.load(open(f[0], encoding="utf-8")).get("words") or []) if f else []
    return _w[cid]


def src(cid):
    hit = glob.glob(ROOT + "proxies/" + cid[:8] + "*.mp4")
    if hit:
        return hit[0]
    # local footage (transcribe-local.mjs) has no proxy: read the original where it is
    return json.load(open(ROOT + "local-sources.json", encoding="utf-8"))[cid]["path"]


def clip_len(cid):
    if cid not in _d:
        _d[cid] = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", src(cid)],
                                       capture_output=True, text=True).stdout)
    return _d[cid]


def quiet_point(cid, lo, hi, target=None):
    """A quiet 20 ms between lo and hi in the clip's own audio. Of every point within 3 dB of the quietest,
    the one nearest `target` wins - so a uniformly quiet gap still gives the full lead or tail, and a gap
    with a breath in it lands in the dip. Stays 30 ms clear of both words when the gap allows."""
    if hi - lo < 0.03:
        return round((lo + hi) / 2, 3)
    if hi - lo > 0.14:
        lo, hi = lo + 0.03, hi - 0.03
    if target is None:
        target = (lo + hi) / 2
    a = max(0, lo - 0.02)
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{a:.3f}", "-t", f"{hi - a + 0.04:.3f}", "-i", src(cid), "-vn", "-ac", "1",
                          "-ar", "16000", "-f", "s16le", "-"], capture_output=True).stdout
    x = np.frombuffer(raw, dtype=np.int16).astype(np.float32)
    pts = []
    t = lo
    while t <= hi - 0.02 + 1e-6:
        seg = x[int((t - a) * 16000):int((t - a + 0.02) * 16000)]
        if len(seg):
            pts.append((float(np.mean(seg ** 2)) + 1.0, t + 0.01))
        t += 0.005
    if not pts:
        return round((lo + hi) / 2, 3)
    emin = min(e for e, _ in pts)
    ok = [t for e, t in pts if e <= emin * 2.0]
    return round(min(ok, key=lambda t: abs(t - target)), 3)


def _aud(b):
    p = b[6] or {}
    if p.get("audio"):
        return p["audio"]["id"], p["audio"]["at"], p["audio"]["at"] + (b[2] - b[1])
    return b[0], b[1], b[2]


def _free(b):
    p = b[6] or {}
    return not (p.get("nocue") or p.get("mute") or p.get("keep") or b[0] == "CARD")


def _move_in(b, d):
    b[1] = round(b[1] + d, 3)
    if (b[6] or {}).get("audio"):
        b[6]["audio"]["at"] = round(b[6]["audio"]["at"] + d, 3)


def _move_out(b, d):
    b[2] = round(b[2] + d, 3)


def _first(W, a0, a1):
    c = [i for i, w in enumerate(W) if w["end"] > a0 + 0.02 and w["start"] < a1 - 0.02]
    if not c:
        return None
    i = c[0]
    w = W[i]
    if w["start"] < a0 - 0.03 and (w["end"] - a0) / max(0.01, w["end"] - w["start"]) < 0.5 and len(c) > 1:
        i = c[1]                                    # mostly before the in-point: trimmed on purpose
    return i


def _last(W, a0, a1):
    c = [i for i, w in enumerate(W) if w["end"] > a0 + 0.02 and w["start"] < a1 - 0.02]
    if not c:
        return None
    i = c[-1]
    w = W[i]
    if w["end"] > a1 + 0.03 and (a1 - w["start"]) / max(0.01, w["end"] - w["start"]) < 0.5 and len(c) > 1:
        i = c[-2]
    return i


def tidy(beats, log=True):
    notes, joined_in, joined_out = [], set(), set()
    # 1. joins: the next beat carries on the same sound
    for k in range(len(beats) - 1):
        a, b = beats[k], beats[k + 1]
        if not (_free(a) and _free(b)) or (a[6] or {}).get("keepOut") or (b[6] or {}).get("keepIn"):
            continue
        ia, a0, a1 = _aud(a)
        ib, b0, b1 = _aud(b)
        if ia != ib or abs(b0 - a1) > 0.25:
            continue
        W = words(ia)
        mid = (a1 + b0) / 2
        before = [w for w in W if (w["start"] + w["end"]) / 2 <= mid]
        after = [w for w in W if (w["start"] + w["end"]) / 2 > mid]
        lo = before[-1]["end"] if before else mid - 0.05
        hi = after[0]["start"] if after else mid + 0.05
        lo, hi = max(lo, mid - 0.4), min(hi, mid + 0.4)
        cut = quiet_point(ia, lo, hi) if hi > lo else round(mid, 3)
        if abs(cut - a1) > 0.004 or abs(cut - b0) > 0.004:
            notes.append(f"  b{k+1:02d}>b{k+2:02d} join {a1:.2f}|{b0:.2f} -> {cut:.2f}")
        _move_out(a, cut - a1)
        _move_in(b, cut - b0)
        joined_out.add(k)
        joined_in.add(k + 1)
    # 2. free in and out points
    for k, b in enumerate(beats):
        if not _free(b):
            continue
        cid, a0, a1 = _aud(b)
        W = words(cid)
        fi, li = _first(W, a0, a1), _last(W, a0, a1)
        if fi is None:
            continue
        if k not in joined_in and not (b[6] or {}).get("keepIn"):
            f = W[fi]
            prev = W[fi - 1] if fi > 0 else None
            if f["start"] - a0 <= HOLD_IN:
                new = f["start"] - LEAD
                if prev is not None and new < prev["end"] + 0.04:
                    new = quiet_point(cid, prev["end"], f["start"], f["start"] - LEAD)
                new = max(0.0, round(new, 3))
                if abs(new - a0) > 0.015:
                    notes.append(f"  b{k+1:02d} in  {a0:.2f} -> {new:.2f}  ('{f['word'].strip()}' at {f['start']:.2f})")
                    _move_in(b, new - a0)
        if k not in joined_out and not (b[6] or {}).get("keepOut"):
            cid, a0, a1 = _aud(b)
            l = W[li]
            nxt = W[li + 1] if li + 1 < len(W) else None
            if a1 - l["end"] <= HOLD_OUT:
                new = l["end"] + TAIL
                if nxt is not None and new > nxt["start"] - 0.06:
                    new = quiet_point(cid, l["end"], nxt["start"], l["end"] + TAIL)
                new = round(min(new, clip_len(cid) - 0.05), 3)
                if abs(new - a1) > 0.015:
                    notes.append(f"  b{k+1:02d} out {a1:.2f} -> {new:.2f}  ('{l['word'].strip()}' ends {l['end']:.2f}"
                                 + (f", next '{nxt['word'].strip()}' {nxt['start']:.2f})" if nxt else ")"))
                    _move_out(b, new - a1)
    if log:
        print(f"tidy: {len(notes)} boundary change(s)")
        for n in notes:
            print(n)
    return beats
