"""Reference video to a template: every shot, its look and movement, and the audio."""
import hashlib
import json
import subprocess
import time

import numpy as np

from . import clipmodel, config, media, motion, store


def ref_dir(rid):
    d = config.DATA / "refs" / rid
    d.mkdir(parents=True, exist_ok=True)
    return d


def import_file(path, url=None):
    rid = hashlib.sha1(media.quick_hash(path).encode()).hexdigest()[:12]
    store.run("INSERT OR REPLACE INTO refs(id,url,path,at) VALUES(?,?,?,?)", (rid, url, str(path), time.time()))
    return rid


def import_url(url):
    tmp = ref_dir("incoming")
    out = tmp / f"{hashlib.sha1(url.encode()).hexdigest()[:12]}.mp4"
    if not out.exists():
        r = subprocess.run([str(config.YTDLP), "-q", "-f", "bv*[height<=1280]+ba/b[height<=1280]/b",
                            "--merge-output-format", "mp4", "-o", str(out), url],
                           capture_output=True, text=True, stdin=subprocess.DEVNULL)
        if r.returncode or not out.exists():
            raise RuntimeError(f"could not fetch that link: {r.stderr[-200:]}")
    return import_file(out, url)


def detect_shots(path):
    """Hard cuts from PySceneDetect, plus gradual transitions from a slow histogram drift."""
    from scenedetect import AdaptiveDetector, ThresholdDetector, detect
    hard = detect(str(path), AdaptiveDetector(), show_progress=False)
    cuts = sorted(s[0].get_seconds() for s in hard[1:])
    fades = detect(str(path), ThresholdDetector(), show_progress=False)
    soft = [s[0].get_seconds() for s in fades[1:]]
    fps = 6.0
    t, fr = media.frames(path, fps=fps, size=64, hw=False)
    grads = []
    if len(t) > 12:
        h = np.array([np.histogram(f[..., :], bins=32, range=(0, 255))[0] for f in fr], float)
        h /= h.sum(1, keepdims=True)
        step = np.abs(h[1:] - h[:-1]).sum(1)
        lag = np.abs(h[6:] - h[:-6]).sum(1)
        for i in range(len(lag)):
            near_hard = any(abs(t[i + 3] - c) < 0.6 for c in cuts)
            if lag[i] > 0.7 and step[i:i + 6].max() < 0.45 and not near_hard:
                if not grads or t[i + 3] - grads[-1] > 1.0:
                    grads.append(float(t[i + 3]))
    edges = [(c, "cut") for c in cuts]
    for s in soft:
        if not any(abs(s - c) < 0.3 for c, _ in edges):
            edges.append((s, "fade"))
    for g in grads:
        if not any(abs(g - c) < 0.6 for c, _ in edges):
            edges.append((g, "dissolve"))
    return sorted(edges)


def color_stats(frames):
    import cv2
    if len(frames) == 0:
        return {"L": 0, "a": 0, "b": 0, "sat": 0}
    lab = np.vstack([cv2.cvtColor(f, cv2.COLOR_RGB2LAB).reshape(-1, 3)[::37] for f in frames]).astype(float)
    hsv = np.vstack([cv2.cvtColor(f, cv2.COLOR_RGB2HSV).reshape(-1, 3)[::37] for f in frames]).astype(float)
    return {"L": lab[:, 0].mean(), "a": lab[:, 1].mean() - 128, "b": lab[:, 2].mean() - 128,
            "sat": hsv[:, 1].mean() / 255}


def picture_rect(frames):
    """Where the picture sits inside the frame, to spot letterboxing. Fractions of the frame."""
    g = frames.mean(axis=(0, 3))
    rows = np.where(g.mean(1) > 14)[0]
    cols = np.where(g.mean(0) > 14)[0]
    n, m = g.shape
    if not len(rows) or not len(cols):
        return [0, 0, 1, 1]
    return [cols[0] / m, rows[0] / n, (cols[-1] + 1) / m, (rows[-1] + 1) / n]


def analyze_audio(path, rid):
    import librosa
    wav = ref_dir(rid) / "a.wav"
    if not media.audio16k(path, wav):
        return {"has_audio": False}
    y, sr = librosa.load(str(wav), sr=16000, mono=True)
    if len(y) == 0:
        return {"has_audio": False}
    tempo, beats = librosa.beat.beat_track(y=y, sr=sr, units="time")
    on = librosa.onset.onset_detect(y=y, sr=sr, units="time", backtrack=False)
    rms = librosa.feature.rms(y=y, frame_length=2048, hop_length=512)[0]
    silence = (rms < 0.05 * (rms.max() or 1)).mean()
    return {"has_audio": True, "tempo": float(np.atleast_1d(tempo)[0]), "beats": [round(float(b), 3) for b in beats],
            "onsets": [round(float(o), 3) for o in on], "lufs": media.loudness(path),
            "quiet_fraction": float(silence)}


def transcribe(path, rid):
    """Groq whisper with word timings, cached with the reference."""
    from . import speech
    return speech.transcribe_file(path, ref_dir(rid) / "transcript.json")


def speech_stats(tr, duration):
    words = tr.get("words") or []
    if not words:
        return {"words": 0, "wpm": 0, "speech_ratio": 0, "avg_sentence_words": 0, "pauses": []}
    spoken = sum(w["end"] - w["start"] for w in words)
    pauses = [{"at": round(a["end"], 2), "len": round(b["start"] - a["end"], 2)}
              for a, b in zip(words, words[1:]) if b["start"] - a["end"] > 0.5]
    span = words[-1]["end"] - words[0]["start"]
    sents = [s for s in tr.get("segments", []) if s.get("text", "").strip()]
    return {"words": len(words), "wpm": round(60 * len(words) / max(span, 1e-3), 1),
            "speech_ratio": round(spoken / max(duration, 1e-3), 3),
            "avg_sentence_words": round(len(words) / max(len(sents), 1), 1), "pauses": pauses}


def analyze(rid, model=None, with_transcript=True):
    r = store.one("SELECT * FROM refs WHERE id=?", (rid,))
    path = r["path"]
    p = media.probe(path)
    edges = detect_shots(path)
    bounds = [0.0] + [e[0] for e in edges] + [p["dur"]]
    trans = ["start"] + [e[1] for e in edges]
    fps = 6.0
    t, fr = media.frames(path, fps=fps, size=224, hw=False)
    models = [model] if model else list(config.MODELS)
    vec_all = {}
    for m in models:
        vec_all[m] = clipmodel.get(m).embed_frames(fr)
    scenes = []
    mdl = clipmodel.get(models[0])
    for i, (a, b) in enumerate(zip(bounds, bounds[1:])):
        if b - a < 0.05:
            continue
        keep = np.where((t >= a) & (t < b))[0]
        if len(keep) == 0:
            keep = np.array([int(np.argmin(np.abs(t - (a + b) / 2)))])
        pick = keep[np.linspace(0, len(keep) - 1, 3).astype(int)]
        mid = vec_all[models[0]][keep].mean(0)
        mid /= max(np.linalg.norm(mid), 1e-9)
        fm = mdl.label_probs(mid, "framing")
        em = mdl.label_probs(mid, "emotion")
        ac = mdl.label_probs(mid, "activity")
        cam = motion.flow_features(fr[keep], fps)
        top_ac = [clipmodel.ACTIVITY[j] for j in np.argsort(ac)[::-1][:2]]
        scenes.append({
            "id": f"scene_{len(scenes) + 1:02d}", "start": round(a, 3), "end": round(b, 3),
            "dur": round(b - a, 3), "transition_in": trans[i],
            "keyframes": [round(float(t[j]), 2) for j in pick],
            "framing": {"label": clipmodel.FRAMING[int(np.argmax(fm))], "p": fm.round(3).tolist()},
            "emotion": {"label": clipmodel.EMOTION[int(np.argmax(em))], "p": em.round(3).tolist()},
            "activity": {"labels": top_ac, "p": ac.round(3).tolist()},
            "camera": {"label": motion.label(cam), **{k: round(v, 4) for k, v in cam.items()}},
            "color": {k: round(float(v), 3) for k, v in color_stats(fr[keep[:: max(len(keep) // 3, 1)]]).items()},
            "requirements": {"essential": top_ac[:1], "optional": [clipmodel.FRAMING[int(np.argmax(fm))], motion.label(cam)]},
        })
    for m in models:
        np.savez_compressed(ref_dir(rid) / f"vecs_{m}.npz", t=t, v=vec_all[m])
    shots = [s["dur"] for s in scenes]
    tmpl = {
        "ref_id": rid, "source": r["url"] or str(path), "duration": p["dur"], "fps": p.get("fps"),
        "size": [p.get("width"), p.get("height")], "picture": picture_rect(fr),
        "editing": {"shots": len(scenes), "median_shot": round(float(np.median(shots)), 2) if shots else 0,
                    "cuts_per_10s": round(10 * (len(scenes) - 1) / max(p["dur"], 1e-3), 2),
                    "transitions": sorted({s["transition_in"] for s in scenes})},
        "audio": analyze_audio(path, rid), "scenes": scenes,
        "not_detected": ["speed ramps", "sound effects"],
    }
    if with_transcript and tmpl["audio"].get("has_audio"):
        try:
            tr = transcribe(path, rid)
            tmpl["transcript"] = tr
            tmpl["speech"] = speech_stats(tr, p["dur"])
        except Exception as e:
            tmpl["speech"] = {"error": str(e)[:200]}
    store.run("UPDATE refs SET template=? WHERE id=?", (json.dumps(tmpl), rid))
    return tmpl


def template(rid):
    r = store.one("SELECT template FROM refs WHERE id=?", (rid,))
    return json.loads(r["template"]) if r and r["template"] else None


def scene_vectors(rid, scene, model):
    """Three ordered frame vectors and the mean, from the stored reference frames."""
    z = np.load(ref_dir(rid) / f"vecs_{model}.npz")
    t, v = z["t"], z["v"]
    idx = [int(np.argmin(np.abs(t - k))) for k in scene["keyframes"]]
    keep = np.where((t >= scene["start"]) & (t < scene["end"]))[0]
    if len(keep) == 0:
        keep = np.array(idx)
    m = v[keep].mean(0)
    return v[idx], m / max(np.linalg.norm(m), 1e-9)
