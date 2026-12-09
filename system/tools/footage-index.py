"""FOOTAGE-INDEX - understand every clip ONCE, locally, and cache it.

  python tools/footage-index.py <folder> --slug <slug> [--lang auto] [--diarize] [--gemini off|on]
        [--quality fast|best] [--list <frameio-discover.json | ids.txt>] [--capture-lookup <dir>]
        [--workers N] [--device auto|cpu|cuda] [--allow-download] [--force]

Writes, per clip, cached by content (size + mtime + first/last MB) under
system/projects/_index/<hash>/:
  probe.json            duration, fps, rotation, resolution, creation_time, HDR transfer
  audio.flac            16 kHz mono, decoded once
  speech.<model>.json   faster-whisper: segments + words + language (raw, annotations kept)
  align.<model>.json    WhisperX forced alignment (the timing authority, CLAUDE.md)
  diarize.<model>.json  pyannote speakers (only with --diarize)
  scenes.json           ffmpeg scene score > 0.20 (what the routing tables were measured with)
                        + PySceneDetect ContentDetector cuts as a cross-check
  frames/*.jpg          384 px: one per scene + every 2 s inside long scenes; contact.jpg
  audio.json            loudness, speech/silence regions, loud non-speech bursts
And per project, system/projects/<slug>/index/: index.json, INDEX.md, progress.log.

Nothing remote: Whisper/WhisperX/pyannote models load from the local cache
(HF_HUB_OFFLINE=1 unless --allow-download). --gemini on only runs the gates of
the stub in tools/providers/gemini_video.py; it never sends anything.
Source files are opened read-only.
"""
import argparse
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import time
import traceback
import warnings
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gpu_paths  # noqa: F401  (NVIDIA DLLs on PATH so CUDA transcription works)

warnings.filterwarnings("ignore")
SYSTEM = Path(__file__).resolve().parents[1]
IDX = SYSTEM / "projects" / "_index"
TOOL_VERSION = "footage-index 1 (2026-12-09)"
VIDEO_EXT = {".mp4", ".mov", ".m4v", ".mkv", ".avi", ".mts", ".jpg", ".jpeg", ".png", ".heic"}
SR = 16000
MODELS = {"fast": "small", "best": "medium"}
SCENE_T = 0.20
MIN_FREE_GB = 12.0
EXPECTED_LANGS = {"en", "he", "ar"}

# ---------------------------------------------------------------- helpers

def load_env():
    p = SYSTEM / ".env"
    if not p.exists():
        return
    for line in p.read_text(encoding="utf8", errors="ignore").splitlines():
        line = line.strip()
        if "=" in line and not line.startswith("#"):
            k, v = line.split("=", 1)
            k = k.strip()
            if k and k not in os.environ:
                os.environ[k] = v.strip().strip('"').strip("'")


def free_gb(path=SYSTEM):
    return shutil.disk_usage(str(path)).free / 1e9


def commit_headroom_gb():
    """Windows: commit charge still available before the pagefile has to grow (None elsewhere)."""
    if os.name != "nt":
        return None
    import ctypes

    class MS(ctypes.Structure):
        _fields_ = [("dwLength", ctypes.c_ulong), ("dwMemoryLoad", ctypes.c_ulong),
                    ("ullTotalPhys", ctypes.c_ulonglong), ("ullAvailPhys", ctypes.c_ulonglong),
                    ("ullTotalPageFile", ctypes.c_ulonglong), ("ullAvailPageFile", ctypes.c_ulonglong),
                    ("ullTotalVirtual", ctypes.c_ulonglong), ("ullAvailVirtual", ctypes.c_ulonglong),
                    ("ullAvailExtendedVirtual", ctypes.c_ulonglong)]
    m = MS()
    m.dwLength = ctypes.sizeof(MS)
    ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(m))
    return m.ullAvailPageFile / 1e9


def clip_hash(p):
    st = os.stat(p)
    h = hashlib.sha1(f"{st.st_size}:{int(st.st_mtime)}".encode())
    with open(p, "rb") as f:  # read-only
        h.update(f.read(1 << 20))
        if st.st_size > 2 << 20:
            f.seek(-(1 << 20), 2)
            h.update(f.read(1 << 20))
    return h.hexdigest()[:20]


def jload(p):
    try:
        return json.loads(Path(p).read_text(encoding="utf8"))
    except Exception:
        return None


def jsave(p, obj):
    p = Path(p)
    tmp = p.with_suffix(p.suffix + ".tmp")
    tmp.write_text(json.dumps(obj, ensure_ascii=False, indent=1), encoding="utf8")
    os.replace(tmp, p)


def run(cmd, **kw):
    return subprocess.run(cmd, capture_output=True, text=True, encoding="utf8", errors="ignore", **kw)


def mmss(t):
    t = max(0.0, float(t or 0))
    return f"{int(t // 60)}:{t % 60:04.1f}"


# ---------------------------------------------------------------- probe

def probe(src, capture_lookup=None):
    r = run(["ffprobe", "-v", "error", "-print_format", "json", "-show_format", "-show_streams", str(src)])
    j = json.loads(r.stdout or "{}")
    fmt = j.get("format", {})
    vs = next((s for s in j.get("streams", []) if s.get("codec_type") == "video"), {})
    aus = next((s for s in j.get("streams", []) if s.get("codec_type") == "audio"), None)
    tags = {**{k.lower(): v for k, v in (fmt.get("tags") or {}).items()},
            **{k.lower(): v for k, v in (vs.get("tags") or {}).items()}}
    rot = 0
    for sd in vs.get("side_data_list") or []:
        if "rotation" in sd:
            rot = int(float(sd["rotation"]))
    if "rotate" in tags:
        rot = int(float(tags["rotate"]))

    def fr(x):
        try:
            a, b = str(x).split("/")
            return round(float(a) / float(b), 3) if float(b) else None
        except Exception:
            return None
    still = vs.get("codec_name") in ("mjpeg", "png", "heic", "hevc") and (fmt.get("format_name") or "").startswith(("image2", "png_pipe", "jpeg_pipe")) \
        or Path(src).suffix.lower() in (".jpg", ".jpeg", ".png", ".heic")
    w, h = vs.get("width"), vs.get("height")
    if rot in (90, -90, 270, -270) and w and h:
        w, h = h, w
    ct = tags.get("com.apple.quicktime.creationdate") or tags.get("creation_time")
    out = {
        "duration": 0.0 if still else float(fmt.get("duration") or vs.get("duration") or 0),
        "fps": fr(vs.get("avg_frame_rate")) or fr(vs.get("r_frame_rate")),
        "width": w, "height": h, "rotation": rot,
        "orientation": None if not (w and h) else ("portrait" if h > w else "landscape" if w > h else "square"),
        "vcodec": vs.get("codec_name"), "has_audio": aus is not None, "still": bool(still),
        "color_transfer": vs.get("color_transfer"),
        "hdr": vs.get("color_transfer") in ("arib-std-b67", "smpte2084"),
        "hdr_kind": {"arib-std-b67": "HLG", "smpte2084": "PQ"}.get(vs.get("color_transfer")),
        "creation_time": ct, "capture_source": "container" if ct else None,
        "size_bytes": os.path.getsize(src),
    }
    if not ct and capture_lookup:
        stem = Path(src).stem.upper()
        for cand in Path(capture_lookup).glob("*"):
            if cand.stem.upper() == stem and cand.is_file():
                r2 = run(["ffprobe", "-v", "error", "-print_format", "json", "-show_format", str(cand)])
                f2 = json.loads(r2.stdout or "{}").get("format", {})
                t2 = {k.lower(): v for k, v in (f2.get("tags") or {}).items()}
                d2 = float(f2.get("duration") or 0)
                c2 = t2.get("com.apple.quicktime.creationdate") or t2.get("creation_time")
                if c2 and abs(d2 - out["duration"]) < 0.5:
                    out["creation_time"], out["capture_source"] = c2, f"original {cand.name} (duration matched)"
                    break
    return out


# ---------------------------------------------------------------- worker state

_W = {}


def init_worker(opts):
    os.environ.setdefault("OMP_NUM_THREADS", str(opts["threads"]))
    if not opts.get("allow_download"):
        os.environ["HF_HUB_OFFLINE"] = "1"
        os.environ["TRANSFORMERS_OFFLINE"] = "1"
    load_env()
    _W["opts"] = opts
    _W["device"] = opts["device"]
    try:
        import torch
        torch.set_num_threads(opts["threads"])
    except Exception:
        pass


def asr_model(name):
    from faster_whisper import WhisperModel
    key = ("asr", name, _W["device"])
    if key not in _W:
        _W[key] = WhisperModel(name, device=_W["device"], compute_type="int8", cpu_threads=_W["opts"]["threads"],
                               local_files_only=not _W["opts"].get("allow_download"))
    return _W[key]


def load_audio(src, cdir):
    import soundfile as sf
    fl = cdir / "audio.flac"
    if not fl.exists():
        tmp = cdir / "audio.tmp.flac"
        r = run(["ffmpeg", "-v", "error", "-y", "-i", str(src), "-vn", "-ac", "1", "-ar", str(SR), "-c:a", "flac", str(tmp)])
        if r.returncode != 0 or not tmp.exists():
            return None
        os.replace(tmp, fl)
    a, sr = sf.read(str(fl), dtype="float32")
    if a.ndim > 1:
        a = a.mean(axis=1)
    return a


# ---------------------------------------------------------------- speech

ANNOT_RX = re.compile(r"\[[^\]]*\]|\([^)]*\)|\*[^*]*\*|♪+[^♪]*♪*|speaking in foreign language|blank_audio", re.I)
ANNOT_KIND = [("laugh", r"laugh|chuckl|giggl"), ("applause", r"applau|clap|cheer"), ("music", r"music|♪|sing"),
              ("foreign", r"foreign")]


def strip_annotations(text):
    anns = [m.group(0) for m in ANNOT_RX.finditer(text)]
    clean = re.sub(r"\s+", " ", ANNOT_RX.sub(" ", text)).strip()
    return clean, anns


def transcribe(audio, model_name, lang):
    kw = dict(language=None if lang == "auto" else lang, word_timestamps=True, vad_filter=True, beam_size=5,
              condition_on_previous_text=False)
    t0 = time.time()
    try:
        segs, info = asr_model(model_name).transcribe(audio, **kw)
        segs = list(segs)
    except Exception as e:
        if _W["device"] != "cuda":
            raise
        _W["cuda_error"] = f"{type(e).__name__}: {str(e)[:160]}"
        _W["device"] = "cpu"  # e.g. cublas64_12.dll missing: loads fine, dies at transcribe
        segs, info = asr_model(model_name).transcribe(audio, **kw)
        segs = list(segs)
    el = time.time() - t0
    out_segs, words = [], []
    for s in segs:
        txt = s.text.strip()
        clean, anns = strip_annotations(txt)
        suspect = (s.no_speech_prob > 0.6 and s.avg_logprob < -1.0) or s.compression_ratio > 2.4
        seg = {"start": round(s.start, 3), "end": round(s.end, 3), "text": txt, "display": clean,
               "annotations": anns, "avg_logprob": round(s.avg_logprob, 3), "no_speech_prob": round(s.no_speech_prob, 3),
               "compression_ratio": round(s.compression_ratio, 2), "suspect": bool(suspect)}
        out_segs.append(seg)
        for w in s.words or []:
            words.append({"word": w.word.strip(), "start": round(w.start, 3), "end": round(w.end, 3),
                          "p": round(w.probability, 3), "seg": len(out_segs) - 1})
    top = sorted((info.all_language_probs or []), key=lambda x: -x[1])[:3]
    return {"model": model_name, "device": _W["device"], "compute_type": "int8", "threads": _W["opts"]["threads"],
            "cuda_error": _W.get("cuda_error"),
            "language": info.language, "language_probability": round(info.language_probability, 3),
            "language_top3": [[l, round(p, 3)] for l, p in top], "duration": round(info.duration, 3),
            "duration_after_vad": round(info.duration_after_vad or 0, 3), "elapsed_s": round(el, 2),
            "segments": out_segs, "words": words}


def display_words(sp):
    """Words of non-suspect segments, minus annotation tokens ([Music], (laughs) spanning tokens)."""
    out, depth = [], 0
    for w in sp["words"]:
        if sp["segments"][w["seg"]]["suspect"]:
            continue
        tok = w["word"]
        opens = tok.count("[") + tok.count("(")
        closes = tok.count("]") + tok.count(")")
        inside = depth > 0 or opens > 0
        depth = max(0, depth + opens - closes)
        if inside or "♪" in tok:
            continue
        out.append(w)
    return out


def align(audio, sp):
    import whisperx
    lang = sp["language"]
    segs = [{"start": s["start"], "end": s["end"], "text": s["display"]} for s in sp["segments"]
            if not s["suspect"] and s["display"]]
    if not segs:
        return {"ok": False, "reason": "no speech to align"}
    key = ("align", lang)
    if key not in _W:
        try:
            _W[key] = whisperx.load_align_model(language_code=lang, device="cpu",
                                                model_cache_only=not _W["opts"].get("allow_download"))
        except Exception as e:
            _W[key] = None
            _W[("align_err", lang)] = f"{type(e).__name__}: {str(e)[:140]}"
    if _W[key] is None:
        return {"ok": False, "reason": f"no alignment model for '{lang}' ({_W.get(('align_err', lang))})"}
    model, meta = _W[key]
    t0 = time.time()
    res = whisperx.align(segs, model, meta, audio, "cpu", return_char_alignments=False)
    words, nsegs = [], []
    for s in res.get("segments", []):
        ws = [w for w in s.get("words", []) if "start" in w and "end" in w]
        if not ws:
            continue
        nsegs.append({"start": round(ws[0]["start"], 3), "end": round(ws[-1]["end"], 3), "text": s["text"].strip()})
        for w in ws:
            words.append({"word": w["word"], "start": round(w["start"], 3), "end": round(w["end"], 3),
                          "score": round(float(w.get("score", 0)), 3)})
    n_fw = len(display_words(sp))
    ok = bool(nsegs) and len(words) >= 0.6 * max(1, n_fw)
    return {"ok": ok, "reason": None if ok else f"alignment kept {len(words)} of {n_fw} words - using whisper times",
            "model_lang": lang, "elapsed_s": round(time.time() - t0, 2), "segments": nsegs, "words": words}


def diarize(audio, words):
    import numpy as np
    import torch
    from pyannote.audio import Pipeline
    if "diar" not in _W:
        tok = os.environ.get("HF_TOKEN") or os.environ.get("HUGGINGFACE_TOKEN")
        _W["diar"] = Pipeline.from_pretrained("pyannote/speaker-diarization-community-1", token=tok)
    t0 = time.time()
    out = _W["diar"]({"waveform": torch.from_numpy(np.ascontiguousarray(audio))[None], "sample_rate": SR})
    ann = getattr(out, "speaker_diarization", out)
    turns = [{"start": round(t.start, 2), "end": round(t.end, 2), "speaker": spk}
             for t, _, spk in ann.itertracks(yield_label=True)]
    for w in words:
        best, ov = None, 0.0
        for t in turns:
            o = min(w["end"], t["end"]) - max(w["start"], t["start"])
            if o > ov:
                best, ov = t["speaker"], o
        w["speaker"] = best
    return {"turns": turns, "speakers": sorted({t["speaker"] for t in turns}), "elapsed_s": round(time.time() - t0, 2)}


# ---------------------------------------------------------------- scenes + frames

def scenes(src, dur):
    r = run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(src), "-an", "-vf",
             "scale=320:-2,select='gte(scene,0)',metadata=print", "-f", "null", "-"])
    times, scores, cur = [], [], None
    for line in r.stderr.splitlines():
        m = re.search(r"pts_time:([\d.]+)", line)
        if m:
            cur = float(m.group(1))
            continue
        m = re.search(r"lavfi\.scene_score=([\d.]+)", line)
        if m and cur is not None:
            times.append(cur)
            scores.append(float(m.group(1)))
    cuts = []
    for t, s in zip(times, scores):
        if s > SCENE_T and t > 0.2 and (not cuts or t - cuts[-1] > 0.4):
            cuts.append(round(t, 2))
    bounds = [0.0] + cuts + [round(dur, 2)]
    sc = [{"start": bounds[i], "end": bounds[i + 1]} for i in range(len(bounds) - 1) if bounds[i + 1] - bounds[i] > 0.05]
    mean = sum(scores) / len(scores) if scores else 0
    p90 = sorted(scores)[int(0.9 * (len(scores) - 1))] if scores else 0
    psd, psd_err = None, None
    try:
        from scenedetect import detect, ContentDetector
        psd = [round(s[0].get_seconds(), 2) for s in detect(str(src), ContentDetector(threshold=27.0, min_scene_len=15))][1:]
    except Exception as e:
        psd_err = f"{type(e).__name__}: {str(e)[:120]}"
    motion = None  # not classified: a low scene-score mean did not mean a steady camera (handheld POV read "steady")
    return {"method": f"ffmpeg scene score > {SCENE_T} (routing-table measure)", "cuts": cuts, "scenes": sc,
            "cuts_per_min": round(len(cuts) / (dur / 60), 1) if dur > 0 else 0,
            "motion_mean": round(mean, 4), "motion_p90": round(p90, 4), "motion": motion,
            "cuts_pyscenedetect": psd, "pyscenedetect": "ContentDetector(threshold=27, min_scene_len=15)",
            "pyscenedetect_error": psd_err}


def frames(src, cdir, sc, dur, still):
    from PIL import Image, ImageDraw
    fdir = cdir / "frames"
    fdir.mkdir(exist_ok=True)
    ts = []
    if still:
        ts = [0.0]
    else:
        for s in sc["scenes"]:
            L = s["end"] - s["start"]
            ts.append(round(s["start"] + L / 2, 2))
            if L > 4:
                t = s["start"] + 1.0
                while t < s["end"] - 0.5:
                    ts.append(round(t, 2))
                    t += 2.0
        ts = sorted({min(max(0.0, t), max(0.0, dur - 0.05)) for t in ts})[:80]
    out = []
    for t in ts:
        f = fdir / f"t{t:07.2f}.jpg"
        if not f.exists():
            cmd = ["ffmpeg", "-v", "error", "-y"] + ([] if still else ["-ss", f"{t:.2f}"]) + \
                  ["-i", str(src), "-frames:v", "1", "-vf", "scale=384:-2", "-q:v", "6", str(f)]
            run(cmd)
        if f.exists():
            out.append({"t": t, "path": str(f)})
    sheet = cdir / "contact.jpg"
    if out and not sheet.exists():
        thumbs = [Image.open(o["path"]) for o in out]
        tw = 192
        th = max(1, int(thumbs[0].height * tw / thumbs[0].width))
        cols = min(6, len(thumbs))
        rows = (len(thumbs) + cols - 1) // cols
        S = Image.new("RGB", (cols * tw, rows * (th + 14)), (20, 20, 20))
        d = ImageDraw.Draw(S)
        for i, (im, o) in enumerate(zip(thumbs, out)):
            x, y = (i % cols) * tw, (i // cols) * (th + 14)
            S.paste(im.resize((tw, th)), (x, y))
            d.text((x + 3, y + th + 1), mmss(o["t"]), fill=(230, 230, 230))
        S.save(sheet, quality=70)
    return {"frames": out, "contact_sheet": str(sheet) if sheet.exists() else None,
            "note": "384 px from the proxy; low-res, for recognition only"}


# ---------------------------------------------------------------- audio

def audio_analysis(audio, cdir, words):
    import numpy as np
    from faster_whisper.vad import VadOptions, get_speech_timestamps
    res = {}
    r = run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(cdir / "audio.flac"), "-af", "ebur128=peak=true", "-f", "null", "-"])
    tail = r.stderr[r.stderr.rfind("Summary:"):] if "Summary:" in r.stderr else ""
    for key, rx in (("lufs_integrated", r"I:\s+(-?[\d.]+) LUFS"), ("lra_lu", r"LRA:\s+(-?[\d.]+) LU"),
                    ("true_peak_dbfs", r"Peak:\s+(-?[\d.inf]+) dBFS")):
        m = re.search(rx, tail)
        res[key] = float(m.group(1)) if m and m.group(1) not in ("-inf", "inf") else None
    dur = len(audio) / SR
    vad = get_speech_timestamps(audio, VadOptions(min_silence_duration_ms=400, speech_pad_ms=100))
    speech = [{"start": round(v["start"] / SR, 2), "end": round(v["end"] / SR, 2)} for v in vad]
    silence, last = [], 0.0
    for s in speech:
        if s["start"] - last >= 0.5:
            silence.append({"start": round(last, 2), "end": s["start"]})
        last = s["end"]
    if dur - last >= 0.5:
        silence.append({"start": round(last, 2), "end": round(dur, 2)})
    res["speech_regions"], res["silence_regions"] = speech, silence
    res["speech_ratio_vad"] = round(sum(s["end"] - s["start"] for s in speech) / dur, 3) if dur else 0
    # loud bursts on a 100 ms RMS envelope
    hop = SR // 10
    n = len(audio) // hop
    bursts = []
    if n > 5:
        rms = np.sqrt(np.mean(audio[: n * hop].reshape(n, hop) ** 2, axis=1) + 1e-12)
        db = 20 * np.log10(rms)
        med = float(np.median(db))
        thr = max(med + 10.0, -30.0)
        hot = db > thr
        i = 0
        while i < n:
            if hot[i]:
                j = i
                while j < n and hot[j]:
                    j += 1
                t0, t1 = i / 10, j / 10
                if t1 - t0 >= 0.3:
                    in_speech = any(min(t1, w["end"]) - max(t0, w["start"]) > 0 for w in words)
                    bursts.append({"start": round(t0, 2), "end": round(t1, 2), "peak_db": round(float(db[i:j].max()), 1),
                                   "over_median_db": round(float(db[i:j].max()) - med, 1),
                                   "kind": "loud speech" if in_speech else "loud non-speech (laugh/cheer/applause/noise - unclassified)"})
                i = j
            else:
                i += 1
        res["median_db"] = round(med, 1)
    res["bursts"] = sorted(bursts, key=lambda b: -b["over_median_db"])[:8]
    res["classifier"] = "none installed (no YAMNet/PANNs/CLAP): bursts are unclassified loudness events"
    return res


# ---------------------------------------------------------------- moments

EMO = r"\b(love|loved|lovely|cry|crying|tears|beautiful|amazing|incredible|happy|happiness|blessed|bless|god|jesus|christ|lord|holy|faith|pray|prayer|peace|war|afraid|scared|fear|thank|thanks|grateful|family|home|hope|miracle|dream|heart|proud|kind|kindness|hate|kill|killed|die|died|death|safe|free|freedom|hug|friend|brother|sister|mother|father|baby|wow|oh my god)\b"
REVEAL = r"(news (won't|will not|doesn't|does not|don't|never)|won't see|will not show|nobody (knows|talks)|no one (knows|talks)|you won't believe|the truth|actually|turns out|first time|never (seen|been|heard)|secret|surpris|did you know|believe it or not|for the first time|the reason)"
NUM_WORDS = r"\b(hundreds?|thousands?|millions?|billions?|dozens?|percent|half|twice|twenty|thirty|forty|fifty|sixty|seventy|eighty|ninety)\b"
DATE = r"\b(1[89]\d\d|20\d\d|january|february|march|april|may|june|july|august|september|october|november|december|years? ago|centur(y|ies)|today|yesterday|tomorrow|christmas|easter|ramadan|shabbat|sabbath|passover|hanukkah)\b"
PLACES = r"\b(israel|israeli|jerusalem|tel aviv|jaffa|haifa|nazareth|bethlehem|galilee|jordan( river)?|dead sea|gaza|west bank|golan|eilat|negev|tiberias|jericho|hebron|akko|acre|capernaum|yardenit|qasr al[- ]yahud|old city|western wall|kotel|temple mount|church|mosque|synagogue|philippines|filipino|america|usa|united states|europe|africa|nigeria|india|china|korea|brazil|russia|ukraine|lebanon|syria|egypt|iran|jordan|arab|palestin\w*|middle east)\b"
W = {"reveal": 3.0, "question": 2.0, "emotion": 1.5, "stat": 2.0, "place": 1.5, "date": 1.5, "laugh": 3.0,
     "audio": 1.5, "hook": 2.5}


QSTART = r"^(what|why|how|where|who|when|which|whose)\b|^(do|does|did|are|is|was|were|can|could|would|will|have|has|should|shall|may)\s+(you|we|they|i|he|she|it|there|people)\b"


def sentences(words):
    """Rebuild sentences from words: end on . ? ! or a pause > 1.2 s or 30 words."""
    out, cur = [], []
    for i, w in enumerate(words):
        cur.append(w)
        nxt = words[i + 1] if i + 1 < len(words) else None
        end_p = bool(re.search(r"[.?!]['\"]?$", w["word"])) and not re.fullmatch(r"\d+\.", w["word"])
        if not nxt or end_p or nxt["start"] - w["end"] > 1.2 or len(cur) >= 30:
            s = {"start": cur[0]["start"], "end": cur[-1]["end"], "text": " ".join(x["word"] for x in cur).strip()}
            spk = [x.get("speaker") for x in cur if x.get("speaker")]
            if spk:
                s["speaker"] = max(set(spk), key=spk.count)
            out.append(s)
            cur = []
    return out


def moments(segs, bursts, anns, dur):
    """segs: display segments with timings. Returns sorted candidate moments with reasons."""
    out = []
    for i, s in enumerate(segs):
        txt, low = s["text"], s["text"].lower()
        if not txt:
            continue
        reasons = []
        if re.search(REVEAL, low):
            reasons.append(("reveal", re.search(REVEAL, low).group(0)))
        if txt.rstrip().endswith("?") or re.search(QSTART, low.strip()):
            reasons.append(("question", "asks a question"))
        em = sorted(set(m.group(0) for m in re.finditer(EMO, low)))
        if em:
            reasons.append(("emotion", ", ".join(em[:4])))
        nums = re.findall(r"\b\d[\d,.]*\b", txt) + [m.group(0) for m in re.finditer(NUM_WORDS, low)
                                                     if m.group(0) not in ("one", "first", "second")]
        if nums:
            reasons.append(("stat", ", ".join(dict.fromkeys(nums))[:60]))
        pl = sorted(set(m.group(0) for m in re.finditer(PLACES, low)))
        if pl:
            reasons.append(("place", ", ".join(pl[:4])))
        dt = sorted(set(m.group(0) for m in re.finditer(DATE, low)))
        if dt:
            reasons.append(("date", ", ".join(dt[:3])))
        if i == 0 and len(txt.split()) >= 6 and not txt.endswith("?"):
            reasons.append(("hook", "first spoken line of the clip"))
        if not reasons:
            continue
        t0, t1 = s["start"], s["end"]
        kinds = [k for k, _ in reasons]
        if "question" in kinds and i + 1 < len(segs) and segs[i + 1]["start"] - t1 < 3:
            t1 = segs[i + 1]["end"]  # a line and its reply are ONE unit
            txt = txt + " / " + segs[i + 1]["text"]
        score = sum(W[k] for k in set(kinds)) + min(2.0, len(txt.split()) / 15)
        out.append({"start": round(t0, 2), "end": round(t1, 2),
                    "cut_in": round(max(0, t0 - 0.12), 2), "cut_out": round(min(dur, t1 + 0.45), 2),
                    "kinds": kinds, "reason": "; ".join(f"{k}: {v}" for k, v in reasons), "text": txt,
                    "score": round(score, 2)})
    for b in bursts:
        if b["kind"].startswith("loud non-speech"):
            out.append({"start": b["start"], "end": b["end"], "cut_in": max(0, b["start"] - 0.5),
                        "cut_out": min(dur, b["end"] + 0.5), "kinds": ["audio"],
                        "reason": f"audio: non-speech burst +{b['over_median_db']} dB over the clip median",
                        "text": "", "score": round(W["audio"] + min(1.5, b["over_median_db"] / 10), 2)})
    for a in anns:
        k = next((k for k, rx in ANNOT_KIND if re.search(rx, a["text"], re.I)), None)
        if k == "laugh":
            out.append({"start": a["start"], "end": a["end"], "cut_in": max(0, a["start"] - 0.5),
                        "cut_out": min(dur, a["end"] + 0.5), "kinds": ["laugh"],
                        "reason": f"whisper heard {a['text']}", "text": a["text"], "score": W["laugh"]})
    return sorted(out, key=lambda m: -m["score"])


# ---------------------------------------------------------------- one clip

def process_clip(job):
    src, name, opts = Path(job["path"]), job["name"], _W["opts"]
    t_all = time.time()
    log = []
    if free_gb() < MIN_FREE_GB:
        return {"name": name, "path": str(src), "error": f"LOW DISK {free_gb():.1f} GB < {MIN_FREE_GB} - stopped"}
    h = clip_hash(src)
    cdir = IDX / h
    cdir.mkdir(parents=True, exist_ok=True)
    force = opts.get("force")
    rec = {"name": name, "file": src.name, "path": str(src), "hash": h, "cache_dir": str(cdir)}
    try:
        # probe
        p = None if force else jload(cdir / "probe.json")
        if not p:
            p = probe(src, opts.get("capture_lookup"))
            jsave(cdir / "probe.json", p)
        rec["probe"] = p
        dur = p["duration"]
        model = opts["model"]
        # speech
        sp, al, dz, audio = None, None, None, None
        if not p["still"] and p["has_audio"] and dur > 0.3:
            spf = cdir / f"speech.{model}.json"
            sp = None if force else jload(spf)
            if not sp or sp.get("lang_opt") != opts["lang"]:
                audio = load_audio(src, cdir)
                sp = transcribe(audio, model, opts["lang"])
                sp["lang_opt"] = opts["lang"]
                jsave(spf, sp)
                log.append(f"asr {model}/{sp['device']} {sp['elapsed_s']}s for {sp['duration']}s audio")
            else:
                log.append("asr cached")
            # WRONG LANGUAGE = invented text (frameio-transcribe.mjs: French on an Arabic clip, Korean on Hebrew).
            # This footage is Hebrew/Arabic/English: anything else with real words is re-run forced to each of
            # the three, keeping the one whisper is most confident in. Recorded, never silent.
            expected = set(opts.get("expect_langs") or EXPECTED_LANGS)
            if (opts["lang"] == "auto" and sp["language"] not in expected and len(display_words(sp)) >= 3
                    and not sp.get("escalated_from")):
                audio = audio if audio is not None else load_audio(src, cdir)
                tries = []
                for L in sorted(expected):
                    t = transcribe(audio, model, L)
                    lp = [s["avg_logprob"] for s in t["segments"] if s["display"]]
                    tries.append((sum(lp) / len(lp) if lp else -9, L, t))
                score, L, t = max(tries, key=lambda x: x[0])
                t["escalated_from"] = {"language": sp["language"], "p": sp["language_probability"],
                                       "tried": {x[1]: round(x[0], 3) for x in tries}}
                t["lang_opt"] = opts["lang"]
                sp = t
                jsave(spf, sp)
                (cdir / f"align.{model}.json").unlink(missing_ok=True)
                log.append(f"language {t['escalated_from']['language']} not expected -> re-run as {L} (logprob {score:.2f})")
            if job.get("stage") == "asr":  # phase 1: transcribe only, so the ASR model and aligner never share a process
                return {"name": name, "path": str(src), "stage": "asr", "log": log,
                        "elapsed_s": round(time.time() - t_all, 2)}
            alf = cdir / f"align.{model}.json"
            al = None if force else jload(alf)
            if al is None:
                audio = audio if audio is not None else load_audio(src, cdir)
                try:
                    al = align(audio, sp)
                except Exception as e:
                    al = {"ok": False, "reason": f"{type(e).__name__}: {str(e)[:140]}"}
                jsave(alf, al)
                log.append(f"align {'ok' if al.get('ok') else 'skip: ' + str(al.get('reason'))[:60]}")
        # words: aligned when alignment kept them, else whisper's
        if sp:
            if al and al.get("ok"):
                words, segs, wsrc = [dict(w) for w in al["words"]], al["segments"], "whisperx.align"
            else:
                words = [{k: w[k] for k in ("word", "start", "end", "p")} for w in display_words(sp)]
                segs = [{"start": s["start"], "end": s["end"], "text": s["display"]} for s in sp["segments"]
                        if not s["suspect"] and s["display"]]
                wsrc = f"faster-whisper {model}"
        else:
            words, segs, wsrc = [], [], None
        if words:
            segs = sentences(words)  # whisper segments break mid-sentence; moments want whole sentences
        if opts.get("diarize") and words:
            dzf = cdir / f"diarize.{model}.json"
            dz = None if force else jload(dzf)
            if dz is None:
                audio = audio if audio is not None else load_audio(src, cdir)
                try:
                    dz = diarize(audio, words)
                    dz["word_speakers"] = [w.get("speaker") for w in words]
                except Exception as e:
                    dz = {"error": f"{type(e).__name__}: {str(e)[:160]}"}
                jsave(dzf, dz)
            if dz.get("word_speakers") and len(dz["word_speakers"]) == len(words):
                for w, s in zip(words, dz["word_speakers"]):
                    w["speaker"] = s
                segs = sentences(words)  # again, now that words carry speakers
        # scenes + frames
        sc = None if force else jload(cdir / "scenes.json")
        if not sc:
            sc = scenes(src, dur) if not p["still"] else {"cuts": [], "scenes": [{"start": 0, "end": 0}], "motion": "still"}
            jsave(cdir / "scenes.json", sc)
        fr = frames(src, cdir, sc, dur, p["still"])
        # audio
        aa = None if force else jload(cdir / "audio.json")
        if aa is None and sp:
            audio = audio if audio is not None else load_audio(src, cdir)
            aa = audio_analysis(audio, cdir, words)
            jsave(cdir / "audio.json", aa)
        aa = aa or {}
        anns = []
        if sp:
            for s in sp["segments"]:
                for a in s["annotations"]:
                    anns.append({"text": a, "start": s["start"], "end": s["end"]})
        mo = moments(segs, aa.get("bursts", []), anns, dur)
        # gemini (stub: gates only)
        if opts.get("gemini") == "on":
            sys.path.insert(0, str(SYSTEM / "tools"))
            from providers import gemini_video
            try:
                gemini_video.check_allowed(opts["slug"])
                rec["gemini"] = "gates passed; stub does not send (nothing sent)"
            except gemini_video.ExternalCallRefused as e:
                rec["gemini"] = str(e)
        # summary
        n_words = len(words)
        speech_s = sum(w["end"] - w["start"] for w in words)
        spk = sorted({w.get("speaker") for w in words if w.get("speaker")})
        if p["still"]:
            kind = "still photo"
        elif dur < 1.5:
            kind = "fragment (<1.5 s, likely accidental)"
        elif n_words < 3:
            kind = "b-roll / ambient, no speech"
        else:
            ratio = (aa.get("speech_ratio_vad") or 0)
            base = f"conversation ({len(spk)} speakers)" if len(spk) >= 2 else \
                "talking, mostly continuous speech" if ratio > 0.6 else "action with some speech"
            kind = base
            if sc.get("cuts"):
                kind += f"; {len(sc['cuts'])} visual cut(s)"
        text = " ".join(s["text"] for s in segs).strip()
        gist = (mo[0]["text"] if mo and mo[0]["text"] else (segs[0]["text"] if segs else "")) if n_words >= 3 else ""
        flags = []
        if sp and n_words >= 3 and sp["language_probability"] < 0.6 and not sp.get("escalated_from"):
            flags.append(f"language uncertain ({sp['language']} p={sp['language_probability']})")
        if sp and sp.get("escalated_from"):
            e = sp["escalated_from"]
            flags.append(f"whisper first heard '{e['language']}' (p={e['p']}); re-run forced, kept {sp['language']} "
                         f"(mean logprob by language {e['tried']}) - check the words")
        if sp and any(s["suspect"] for s in sp["segments"]):
            flags.append(f"{sum(s['suspect'] for s in sp['segments'])} suspect segment(s) dropped (likely hallucination)")
        if al and not al.get("ok") and n_words:
            flags.append("timings from whisper, not forced alignment: " + str(al.get("reason"))[:80])
        rec.update({
            "duration": dur, "language": sp["language"] if sp else None,
            "language_probability": sp["language_probability"] if sp else None,
            "asr": {"model": sp["model"], "device": sp["device"], "elapsed_s": sp["elapsed_s"],
                    "cuda_error": sp.get("cuda_error")} if sp else None,
            "words_source": wsrc, "speakers": spk or None, "shot_kind": kind, "gist": gist[:140], "flags": flags,
            "transcript": text, "sentences": segs, "words": words,
            "annotations": anns, "scenes": sc, "frames": fr, "audio": aa, "moments": mo[:12],
            "diarize": ({"error": dz["error"]} if dz and dz.get("error") else
                        {"speakers": dz.get("speakers"), "turns": dz.get("turns")} if dz else None),
        })
        rec["log"] = log
        rec["elapsed_s"] = round(time.time() - t_all, 2)
        return rec
    except Exception as e:
        rec["error"] = f"{type(e).__name__}: {str(e)[:300]}"
        rec["trace"] = traceback.format_exc()[-1500:]
        return rec


# ---------------------------------------------------------------- device probe

def probe_device(want, allow_download):
    if want == "cpu":
        return "cpu", "forced cpu"
    # In a child process, so a CUDA context (and its host memory) never lives in the parent.
    # A model can LOAD on CUDA and then die at transcribe (cublas64_12.dll missing), so it transcribes.
    code = ("import sys,numpy as np,ctranslate2\n"
            "if ctranslate2.get_cuda_device_count()<1: print('NODEV'); sys.exit()\n"
            "from faster_whisper import WhisperModel\n"
            f"m=WhisperModel('tiny',device='cuda',compute_type='int8',local_files_only={not allow_download})\n"
            "s,_=m.transcribe(np.zeros(16000,dtype='float32')+1e-4,language='en'); list(s); print('CUDAOK')\n")
    r = run([sys.executable, "-W", "ignore", "-c", code], timeout=180)
    if "CUDAOK" in r.stdout:
        return "cuda", "cuda int8 ok"
    if "NODEV" in r.stdout:
        return "cpu", "no CUDA device seen by CTranslate2"
    err = (r.stderr.strip().splitlines() or ["unknown"])[-1][:140]
    return "cpu", f"cuda failed -> cpu int8 ({err})"


# ---------------------------------------------------------------- INDEX.md

def mark_takes(clips):
    """Retakes: a piece to camera said again in a later clip (same words, within 15 min). Groups them in
    capture order; the last complete take is usually the keeper, but that is a guess, so it is only a hint."""
    import difflib
    from datetime import datetime

    def norm(t):
        return re.sub(r"[^a-z0-9֐-׿؀-ۿ ]", " ", (t or "").lower()).split()

    def ts(c):
        try:
            return datetime.fromisoformat(re.sub(r"([+-]\d\d)(\d\d)$", r"\1:\2", c["probe"]["creation_time"])).timestamp()
        except Exception:
            return None
    live = [c for c in clips if not c.get("error") and len(norm(c.get("transcript"))) >= 3]
    gid = 0
    for i, c in enumerate(live):
        if c.get("takes"):
            continue
        group = [c]
        for d in live[i + 1:]:
            if d.get("takes"):
                continue
            a, b = norm(group[0]["transcript"]), norm(d["transcript"])  # vs the first take: no chaining
            t1, t2 = ts(group[-1]), ts(d)
            if t1 and t2 and t2 - t1 > 900:
                break
            sm = difflib.SequenceMatcher(a=a, b=b, autojunk=False)
            common = sum(x.size for x in sm.get_matching_blocks())
            # same short line said again, or a short line fully inside a longer take (6+ words in common)
            if (common >= 3 and common / max(len(a), len(b)) >= 0.6) or (common >= 6 and common / min(len(a), len(b)) >= 0.8):
                group.append(d)
        if len(group) > 1:
            gid += 1
            for k, g in enumerate(group, 1):
                g["takes"] = {"group": gid, "take": k, "of": len(group), "clips": [x["name"] for x in group]}


def write_md(slug, clips, meta, path):
    L = [f"# Footage index - {slug}", "",
         f"{len(clips)} clips, {meta['audio_min']:.1f} min. Built {meta['built_at']} by {TOOL_VERSION}. "
         f"ASR: faster-whisper {meta['model']} int8 on {meta['device']} ({meta['device_note']}). "
         f"Word timing: WhisperX forced alignment where a model exists, else whisper's own.",
         f"Order: {meta['order_note']}",
         f"Frames: {meta['frames_note']}",
         "Shot kind is a heuristic from speech ratio, word count and duration, not a visual model (camera motion is not classified: the scene-score mean called handheld POV 'steady', so it is only stored as a number). "
         "'take k/n' = the same words said again in later clips (retakes), in capture order. "
         "Moments are transcript/loudness rules, not judgement: read them as leads. Times are m:ss in the source clip.",
         "Full data: index.json (words, scenes, frames, audio) next to this file.", ""]
    for i, c in enumerate(clips, 1):
        if c.get("error"):
            L.append(f"**{i}. {c['name']}** - ERROR: {c['error'][:120]}")
            continue
        p = c["probe"]
        lang = f"{c['language']} {c['language_probability']:.2f}" if c.get("language") else "-"
        cap = (p.get("creation_time") or "")[:19].replace("T", " ")
        head = f"**{i}. {c['name']}** {mmss(c['duration'])} | {lang} | {c['shot_kind']}" + (f" | shot {cap}" if cap else "")
        if c.get("takes"):
            t = c["takes"]
            head += f" | take {t['take']}/{t['of']} (group {t['group']})"
        if c.get("speakers"):
            head += f" | speakers {len(c['speakers'])}"
        L.append(head)
        if c.get("gist"):
            L.append(f"  > {c['gist']}")
        best = [m for m in c["moments"] if m["score"] >= 3.5][:3]
        if best:
            L.append("  - " + " · ".join(f"{mmss(m['start'])}-{mmss(m['end'])} [{','.join(dict.fromkeys(m['kinds']))}] "
                                          f"\"{(m['text'] or m['reason'])[:70]}\"" for m in best))
        if c.get("flags"):
            L.append("  - flags: " + "; ".join(c["flags"]))
    L += ["", "## Top moments across the shoot", ""]
    allm = sorted(((m, c) for c in clips if not c.get("error") for m in c["moments"] if m["text"]),
                  key=lambda x: -x[0]["score"])
    seen = set()
    k = 0
    for m, c in allm:
        if (c["name"], m["start"]) in seen:
            continue
        seen.add((c["name"], m["start"]))
        k += 1
        L.append(f"{k}. {c['name']} {mmss(m['start'])}-{mmss(m['end'])} ({m['score']}) {m['reason'][:90]}: \"{m['text'][:120]}\"")
        if k >= 20:
            break
    Path(path).write_text("\n".join(L) + "\n", encoding="utf8")
    return len(L)


# ---------------------------------------------------------------- main

def order_key(c):
    ct = (c.get("probe") or {}).get("creation_time")
    m = re.search(r"(\d+)", c["name"])
    return (0 if ct else 1, ct or "", int(m.group(1)) if m else 10 ** 9, c["name"])


def main():
    ap = argparse.ArgumentParser(description="local, cached footage understanding index")
    ap.add_argument("folder")
    ap.add_argument("--slug", required=True)
    ap.add_argument("--lang", default="auto")
    ap.add_argument("--diarize", action="store_true")
    ap.add_argument("--expect-langs", default="en,he,ar",
                    help="languages this shoot can contain; any other detection is re-run forced to these")
    ap.add_argument("--gemini", default="off", choices=["off", "on"])
    ap.add_argument("--quality", default="fast", choices=["fast", "best"],
                    help="fast=small (0.38x realtime on 3 CPU threads, ~2.6 GB), best=medium (1.0x, ~5.1 GB)")
    ap.add_argument("--list", help="Frame.io discover json (files[].id/name) or a text file of names/ids to include")
    ap.add_argument("--capture-lookup", help="folder of originals to read creation_time from when a proxy has none")
    ap.add_argument("--workers", type=int, default=0)
    ap.add_argument("--threads", type=int, default=2)
    ap.add_argument("--device", default="auto", choices=["auto", "cpu", "cuda"])
    ap.add_argument("--allow-download", action="store_true")
    ap.add_argument("--force", action="store_true")
    ap.add_argument("--limit", type=int, default=0)
    a = ap.parse_args()

    folder = Path(a.folder).resolve()
    files = sorted(f for f in folder.iterdir() if f.is_file() and f.suffix.lower() in VIDEO_EXT)
    names = {f.name: f.name for f in files}
    if a.list:
        j = jload(a.list)
        if j and isinstance(j, dict) and "files" in j:
            want = {x["id"]: x["name"] for x in j["files"]}
        else:
            want = {l.strip(): l.strip() for l in Path(a.list).read_text(encoding="utf8").splitlines() if l.strip()}
        files = [f for f in files if f.stem in want or f.name in want]
        names = {f.name: want.get(f.stem, want.get(f.name, f.name)) for f in files}
    if a.limit:
        files = files[: a.limit]
    proj = SYSTEM / "projects" / a.slug / "index"
    proj.mkdir(parents=True, exist_ok=True)
    IDX.mkdir(parents=True, exist_ok=True)
    plog = open(proj / "progress.log", "a", encoding="utf8")

    def say(msg):
        line = f"[{time.strftime('%H:%M:%S')}] {msg}"
        print(line, flush=True)
        plog.write(line + "\n")
        plog.flush()

    if free_gb() < MIN_FREE_GB:
        say(f"STOP: only {free_gb():.1f} GB free on C: (< {MIN_FREE_GB})")
        sys.exit(3)
    if a.gemini == "on":
        sys.path.insert(0, str(SYSTEM / "tools"))
        from providers import gemini_video
        try:
            gemini_video.check_allowed(a.slug)
            say("gemini: gates pass, but the provider is a STUB - nothing will be sent")
        except gemini_video.ExternalCallRefused as e:
            say(str(e))
    if not a.allow_download:
        os.environ["HF_HUB_OFFLINE"] = "1"
    device, note = probe_device(a.device, a.allow_download)
    # Whisper scales badly past ~4 threads (CLAUDE.md 7), so parallel clips at -t 2 is the fast shape - but
    # every worker commits RAM (measured 2026-12-09: small int8 ~2.6 GB, medium int8 ~5.1 GB, + ~1.4 GB for
    # the WhisperX English aligner). On a machine with little commit headroom the pagefile grows and eats C:.
    # So the pool is sized by CPU AND by the free commit charge.
    per = {"small": 4.2, "medium": 6.8}[MODELS[a.quality]]
    head = commit_headroom_gb()
    by_mem = max(1, int((head - 2.0) // per)) if head else 4
    workers = a.workers or (1 if device == "cuda" else max(1, min(4, (os.cpu_count() or 4) // 2, by_mem)))
    model = MODELS[a.quality]
    say(f"START {a.slug}: {len(files)} clips from {folder} | asr faster-whisper {model} int8 on {device} ({note}) | "
        f"{workers} workers x {a.threads} threads | lang {a.lang} | diarize {a.diarize} | free disk {free_gb():.1f} GB"
        + (f" | commit headroom {head:.1f} GB" if head else ""))
    opts = {"model": model, "lang": a.lang, "diarize": a.diarize, "gemini": a.gemini, "slug": a.slug,
            "threads": a.threads, "device": device, "allow_download": a.allow_download, "force": a.force,
            "capture_lookup": a.capture_lookup, "expect_langs": [x.strip() for x in a.expect_langs.split(",") if x.strip()]}
    sizes = {f: f.stat().st_size for f in files}
    jobs = [{"path": str(f), "name": names[f.name]} for f in sorted(files, key=lambda f: -sizes[f])]
    t0 = time.time()
    results, stop = [], False
    # Two phases, each in a fresh pool: (1) transcribe every clip, (2) align + everything else. The worker
    # holding whisper AND the WhisperX aligner measured 4.6 GB committed; split, each phase peaks lower.
    for phase in ("asr", "all"):
        if stop:
            break
        results = []
        say(f"phase {phase}")
        with ProcessPoolExecutor(max_workers=workers, initializer=init_worker, initargs=(opts,)) as ex:
            futs = {ex.submit(process_clip, {**j, "stage": phase}): j for j in jobs}
            for n, fu in enumerate(as_completed(futs), 1):
                r = fu.result()
                results.append(r)
                if r.get("error"):
                    say(f"[{phase} {n}/{len(jobs)}] {r['name']} ERROR {r['error'][:200]}")
                    if r["error"].startswith("LOW DISK"):
                        stop = True
                elif phase == "asr":
                    if not r.get("log") or r["log"] != ["asr cached"]:
                        say(f"[asr {n}/{len(jobs)}] {r['name']} | {'; '.join(r.get('log', [])) or 'no audio'} | {r['elapsed_s']}s")
                else:
                    say(f"[{n}/{len(jobs)}] {r['name']} {r['duration']:.1f}s {r.get('language') or '-'} "
                        f"{len(r['words'])} words {len(r['scenes'].get('cuts', []))} cuts {len(r['moments'])} moments "
                        f"| {'; '.join(r.get('log', []))} | {r['elapsed_s']}s")
                if stop:
                    for f2 in futs:
                        f2.cancel()
                    say("STOPPED: disk below threshold")
                    break
                if n % 10 == 0 and free_gb() < MIN_FREE_GB:
                    stop = True
    wall = time.time() - t0
    results = [r for r in results if r.get("stage") != "asr"]  # stopped during phase 1: nothing complete to index
    if not results:
        say("no complete clips this run (stopped in the transcription phase); cached work is kept - re-run to resume")
        return
    ok =[r for r in results if not r.get("error")]
    audio_min = sum(r["duration"] for r in ok) / 60
    asr_runs = [r["asr"] for r in ok if r.get("asr") and r["asr"].get("elapsed_s")]
    asr_s = sum(x["elapsed_s"] for x in asr_runs)
    devices = sorted({x["device"] for x in asr_runs})
    results.sort(key=order_key)
    mark_takes(results)
    n_ct = sum(1 for r in ok if r["probe"].get("creation_time"))
    order_note = (f"{n_ct} of {len(ok)} clips have a real capture time ("
                  + ", ".join(sorted({r['probe']['capture_source'].split(' ')[0] for r in ok if r['probe'].get('capture_source')}) or ["none"])
                  + "); those come first in capture order, the rest follow in FILENAME-NUMBER order, which is only a guess "
                  "(no creation_time in the file and no matching original found).") if n_ct < len(ok) else "capture time (creation_time) for every clip."
    meta = {"slug": a.slug, "built_at": time.strftime("%Y-%m-%d %H:%M"), "tool": TOOL_VERSION, "model": model,
            "device": "/".join(devices) or device, "device_note": note, "workers": workers, "threads": a.threads,
            "audio_min": audio_min, "wall_s": round(wall, 1),
            "asr_cpu_s_total": round(asr_s, 1),
            "wall_s_per_audio_min": round(wall / audio_min, 1) if audio_min else None,
            "order_note": order_note,
            "frames_note": "384 px JPGs cut from the input files" + (
                " - these are low-res Frame.io proxies, good for recognising a shot, not for judging focus or grade."
                if "proxies" in str(folder).lower() else "."),
            "source_folder": str(folder), "lang": a.lang, "diarize": a.diarize, "gemini": a.gemini,
            "errors": [{"name": r["name"], "error": r["error"]} for r in results if r.get("error")]}
    for r in results:
        r.pop("log", None)
        r.pop("trace", None) if not r.get("error") else None
    jsave(proj / "index.json", {"meta": meta, "clips": results})
    n_lines = write_md(a.slug, results, meta, proj / "INDEX.md")
    say(f"DONE {len(ok)}/{len(jobs)} ok, {len(meta['errors'])} errors | {audio_min:.1f} audio min in {wall:.0f}s wall "
        f"= {meta['wall_s_per_audio_min']}s wall per audio minute | asr device {meta['device']} | INDEX.md {n_lines} lines")
    plog.close()


if __name__ == "__main__":
    main()
