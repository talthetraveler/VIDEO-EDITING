#!/usr/bin/env python
"""ref-analyze.py - deep, permanent, cached analysis of Tal's REFERENCE videos.

    python tools/ref-analyze.py <ref-folder-or-video> [--layer local|semantic|all]
                                [--provider gemini|claude-sheets] [--workers 2] [--force]
    python tools/ref-analyze.py --report          # writes _ANALYSIS-STATUS.md + _library.json

Run from system/ (paths are resolved from the repo root either way).

Output, per video: assets/references/<ref>/analysis/            (folder holds ONE video)
                   assets/references/<ref>/analysis/<slug>/     (folder holds several)
  local.json     every number (probe, shots, motion, transcript, audio, visual)
  LOCAL.md       the same, readable
  keyframes/     one 360 px JPG per shot (middle frame)
  sheet-NN.jpg   contact sheets of those keyframes, shot number + start time burned in
  timeline-NN.jpg  one frame per 1 s (2 s if > 2 min) with the time burned in: shows captions over time
  semantic.<provider>.json + BREAKDOWN.<provider>.md   (semantic layer; semantic.json/BREAKDOWN.md = latest)

LOCAL layer (free, deterministic). Instruments and what they are NOT:
  * shots: PySceneDetect ContentDetector, threshold CONTENT_T (calibrated against the repo's legacy
    ffmpeg `select=gt(scene,0.20)` count, see CALIBRATION below); legacy count is also stored.
    A detector hit is not always a real cut: zooms, whips and flashes fire it (motion labels help).
  * motion: Farneback optical flow at 160 px, ~10 fps; global translation, radial divergence (zoom),
    jitter. Labels are rules on those numbers, not a model.
  * transcript: faster-whisper small (int8, CPU) on the Demucs VOCALS stem, word timestamps,
    language auto; WhisperX forced alignment for en/fr/es/ar/he (the only align models cached
    offline here). Whisper can hallucinate on music: words with p<0.3 are flagged.
  * audio: Demucs htdemucs -> vocals / no_vocals, IN MEMORY ONLY (never written to disk).
    Loudness is a BS.1770 K-weighted implementation (momentary 400 ms, every 0.5 s); validated
    against ffmpeg ebur128 (see CALIBRATION). Music = tonal (low spectral flatness) energy in
    no_vocals; ambient street noise also lands in no_vocals, which is why flatness is used.
    SFX = transients in no_vocals that are off the beat grid: CANDIDATES, not confirmed effects.
  * visual: per-shot luma/saturation/contrast, k-means-3 colours; text regions WITHOUT OCR
    (morphological-gradient text-line detector in 20 horizontal bands). It can say WHERE text sits,
    HOW BIG, HOW OFTEN it changes and a rough colour. It cannot read it, name a font, or tell a
    caption from a sign in the street.
CALIBRATION (2026-12-09, 12 refs: 6 tal-own-reels, 2 nasdaily, 2 ig-2026-11-17, C-0yIm-ykQo, DR7WUo_iAAh):
  ContentDetector hits vs legacy ffmpeg scene>0.20 counts, summed |error| over 11 (one outlier excluded):
  T=27: 82, T=30: 56, T=35: 43, T=40: 54  -> T=35. Outlier DQSJn8zirnY: ffmpeg 310 hits vs 33 at T=35
  (ffmpeg over-fires on flicker/flash; the visual check sides with ~35). Per-video error at T=35 is
  typically within +-8 cuts; treat cut COUNTS as +-15%, and real-vs-detector shots still need the sheet.
SEMANTIC layer: see semantic_* below. gemini is gated by system/.env GEMINI_API_KEY AND
assets/references/_consent.json {"gemini": true}; every call is logged to _analysis-costs.jsonl.
"""
import argparse, bisect, ctypes, datetime, glob, hashlib, json, math, os, re, shutil, subprocess, sys, tempfile, time, traceback

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))  # repo root
REFS = os.path.join(ROOT, "assets", "references")
ENV = os.path.join(ROOT, "system", ".env")
VERSION = 1
VIDEO_EXT = {".mp4", ".mov", ".webm", ".mkv", ".m4v"}
SKIP_DIRS = {"sidequester-kit"}          # private, no video, never analysed
CONTENT_T = 35.0                          # PySceneDetect ContentDetector threshold (see CALIBRATION)
MIN_SCENE_FRAMES = 3
MIN_FREE_GB = 10.0
THREADS = 4
WAIT_DISK = False  # --wait-disk: pause (not quit) while C: is under the floor, resume when it recovers
ALIGN = False   # WhisperX alignment is opt-in (--align): on this 16 GB laptop the extra ~1.5 GB pushed the pagefile
                # past the 10 GB disk floor on 2026-12-09 (mkl_malloc failure, C: 13.4 -> 6.7 GB free)
ALIGN_LANGS = {"en", "fr", "es", "ar", "he"}   # wav2vec2 models cached offline on this laptop
CALIBRATION = {}                          # filled from tools/ref-analyze.calibration.json if present

os.environ.setdefault("HF_HUB_OFFLINE", "1")
os.environ.setdefault("TRANSFORMERS_OFFLINE", "1")
os.environ.setdefault("PYTHONUTF8", "1")


def low_priority():
    if os.name == "nt":
        try:
            ctypes.windll.kernel32.SetPriorityClass(ctypes.windll.kernel32.GetCurrentProcess(), 0x4000)  # BELOW_NORMAL
        except Exception:
            pass


def free_gb(path=ROOT):
    return shutil.disk_usage(path).free / 1e9


def sha1(path):
    h = hashlib.sha1()
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def ts(t):
    t = max(0.0, float(t))
    return f"{int(t // 60):02d}:{t % 60:04.1f}"


def rel(p):
    try:
        r = os.path.relpath(p, ROOT)
    except ValueError:                      # another drive (a reference kept on A:, see ref-deep.py --external)
        return os.path.abspath(p).replace(os.sep, "/")
    return r.replace(os.sep, "/")


def _np(o):
    try:
        import numpy as np
        if isinstance(o, np.generic):
            return o.item()
        if isinstance(o, np.ndarray):
            return o.tolist()
    except Exception:
        pass
    raise TypeError(f"not serialisable: {type(o)}")


def jdump(obj, path):
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, indent=1, default=_np)
    os.replace(tmp, path)


# ----------------------------------------------------------------------------- discovery
def videos_under(path):
    path = os.path.abspath(path)
    if os.path.isfile(path):
        return [path]
    out = []
    for dp, dn, fn in os.walk(path):
        dn[:] = [d for d in dn if not d.startswith("_") and d != "analysis" and d not in SKIP_DIRS]
        for f in fn:
            if os.path.splitext(f)[1].lower() in VIDEO_EXT:
                out.append(os.path.join(dp, f))
    return sorted(out)


def ref_of(video):
    r = os.path.relpath(os.path.abspath(video), REFS).replace(os.sep, "/")
    if r.startswith(".."):
        raise SystemExit(f"not under assets/references: {video}")
    return r.split("/")[0]


def out_dir_for(video):
    ref = ref_of(video)
    refdir = os.path.join(REFS, ref)
    vids = videos_under(refdir)
    if len(vids) <= 1:
        return os.path.join(refdir, "analysis")
    r = os.path.relpath(video, refdir).replace(os.sep, "/")
    slug = re.sub(r"[^A-Za-z0-9_.-]+", "_", os.path.splitext(r)[0].replace("/", "__"))
    return os.path.join(refdir, "analysis", slug)


# ----------------------------------------------------------------------------- probe
def probe(video):
    o = subprocess.run(["ffprobe", "-v", "error", "-show_format", "-show_streams", "-of", "json", video],
                       capture_output=True, text=True, encoding="utf-8")
    j = json.loads(o.stdout or "{}")
    v = next((s for s in j.get("streams", []) if s.get("codec_type") == "video"), {})
    a = next((s for s in j.get("streams", []) if s.get("codec_type") == "audio"), None)

    def frac(x):
        try:
            n, d = x.split("/")
            return float(n) / float(d) if float(d) else 0.0
        except Exception:
            return 0.0
    fps = frac(v.get("avg_frame_rate", "0/1")) or frac(v.get("r_frame_rate", "0/1"))
    rot = 0
    for sd in v.get("side_data_list", []) or []:
        if "rotation" in sd:
            rot = int(sd["rotation"])
    w, h = int(v.get("width", 0)), int(v.get("height", 0))
    if abs(rot) in (90, 270):
        w, h = h, w
    return {
        "duration_s": round(float(j.get("format", {}).get("duration", 0) or 0), 3),
        "width": w, "height": h, "rotation": rot, "fps": round(fps, 3),
        "vcodec": v.get("codec_name"), "pix_fmt": v.get("pix_fmt"),
        "color_range": v.get("color_range"),
        "bitrate_kbps": round(int(j.get("format", {}).get("bit_rate", 0) or 0) / 1000),
        "acodec": a.get("codec_name") if a else None,
        "audio_channels": int(a.get("channels", 0)) if a else 0,
        "audio_rate": int(a.get("sample_rate", 0)) if a else 0,
        "size_mb": round(os.path.getsize(video) / 1e6, 2),
        "aspect": f"{w}:{h}" if w and h else None,
        "orientation": "vertical" if h > w else ("horizontal" if w > h else "square"),
    }


# ----------------------------------------------------------------------------- shots
def detect_shots(video, fps, dur, threshold=None):
    from scenedetect import detect, ContentDetector
    scenes = detect(video, ContentDetector(threshold=threshold or CONTENT_T, min_scene_len=MIN_SCENE_FRAMES),
                    show_progress=False)
    shots = []
    for s, e in scenes:
        shots.append([s.seconds, e.seconds, s.frame_num, e.frame_num])
    if not shots:
        shots = [[0.0, dur, 0, int(round(dur * fps))]]
    return shots


def ffmpeg_scene_count(video, thr=0.20):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", video, "-vf",
                        f"select='gt(scene,{thr})',metadata=print", "-an", "-f", "null", "-"],
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    times = [float(x) for x in re.findall(r"pts_time:([0-9.]+)", (r.stdout or "") + (r.stderr or ""))]
    return times


# ----------------------------------------------------------------------------- frames pass
def colour_name(bgr):
    import cv2, numpy as np
    hsv = cv2.cvtColor(np.uint8([[bgr]]), cv2.COLOR_BGR2HSV)[0, 0]
    h, s, v = int(hsv[0]), int(hsv[1]), int(hsv[2])
    if v < 50:
        return "black"
    if s < 40:
        return "white" if v > 200 else "grey"
    if h < 8 or h >= 170:
        return "red"
    if h < 18:
        return "orange"
    if h < 34:
        return "yellow/gold"
    if h < 85:
        return "green"
    if h < 130:
        return "blue"
    return "purple/pink"


def kmeans_colours(img, k=3):
    import cv2, numpy as np
    px = img.reshape(-1, 3).astype(np.float32)
    if len(px) > 6000:
        px = px[:: len(px) // 6000]
    k = min(k, len(px))
    _, lab, cen = cv2.kmeans(px, k, None, (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 20, 1.0), 2,
                             cv2.KMEANS_PP_CENTERS)
    cnt = np.bincount(lab.ravel(), minlength=k)
    order = np.argsort(-cnt)
    out = []
    for i in order:
        b, g, r = [int(x) for x in cen[i]]
        out.append({"hex": f"#{r:02x}{g:02x}{b:02x}", "share": round(float(cnt[i] / cnt.sum()), 3),
                    "name": colour_name((b, g, r))})
    return out


def text_boxes(gray):
    """Text-line candidates without OCR: strong morphological gradient, joined horizontally."""
    import cv2, numpy as np
    H, W = gray.shape
    grad = cv2.morphologyEx(gray, cv2.MORPH_GRADIENT, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (3, 3)))
    thr, bw = cv2.threshold(grad, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
    bw[grad < 70] = 0
    conn = cv2.morphologyEx(bw, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_RECT, (11, 3)))
    n, lab, stats, _ = cv2.connectedComponentsWithStats(conn, connectivity=8)
    boxes = []
    for i in range(1, n):
        x, y, w, h, area = [int(v) for v in stats[i]]
        if h < 0.012 * H or h > 0.10 * H or w < 1.8 * h or w > 0.97 * W:
            continue
        if area / float(w * h) < 0.45:
            continue
        dens = float(bw[y:y + h, x:x + w].mean()) / 255.0
        if dens < 0.22:
            continue
        boxes.append((x, y, w, h))
    return boxes, bw


def frames_pass(video, info, shots, outdir):
    import cv2, numpy as np
    cv2.setNumThreads(2)
    fps = info["fps"] or 30.0
    dur = info["duration_s"]
    # decode ONCE through ffmpeg, scaled to 360 px wide (2-3x faster than cv2 at 1080p under CPU contention)
    W360 = 360
    H360 = max(2, int(round(info["height"] * W360 / max(1, info["width"]) / 2)) * 2)
    proc = subprocess.Popen(["ffmpeg", "-v", "error", "-i", video, "-an", "-sn", "-fps_mode", "passthrough",
                             "-vf", f"scale={W360}:{H360}:flags=area", "-f", "rawvideo", "-pix_fmt", "bgr24", "-"],
                            stdout=subprocess.PIPE, bufsize=W360 * H360 * 3 * 4)
    fsize = W360 * H360 * 3
    step = max(1, int(round(fps / 10.0)))
    starts = [s[2] for s in shots]
    mids = {int((s[2] + max(s[2], s[3] - 1)) // 2): i for i, s in enumerate(shots)}
    tl_every = 1.0 if dur <= 120 else 2.0
    tl_next = 0.0
    kdir = os.path.join(outdir, "keyframes")
    os.makedirs(kdir, exist_ok=True)
    per_shot = [{"luma": [], "sat": [], "con": [], "flow": [], "key": None, "colours": None} for _ in shots]
    luma_all = []
    timeline = []
    NB = 20
    band_occ = np.zeros(NB)
    band_changes = np.zeros(NB)
    band_h = [[] for _ in range(NB)]
    band_pix = [[] for _ in range(NB)]
    prev_band_sig = [None] * NB
    text_samples = 0
    any_text = 0
    prev_g = None
    prev_shot = -1
    i = -1
    while True:
        buf = proc.stdout.read(fsize)
        if not buf or len(buf) < fsize:
            break
        i += 1
        t = i / fps
        fr = np.frombuffer(buf, np.uint8).reshape(H360, W360, 3)
        tiny = cv2.resize(fr, (48, 86), interpolation=cv2.INTER_AREA)
        lt = float(cv2.cvtColor(tiny, cv2.COLOR_BGR2GRAY).mean())
        luma_all.append(lt)
        si = max(0, bisect.bisect_right(starts, i) - 1)
        if i in mids or i % step == 0 or t >= tl_next:
            h0, w0 = fr.shape[:2]
            f360 = cv2.resize(fr, (360, max(2, int(round(h0 * 360 / w0)))), interpolation=cv2.INTER_AREA)
        if t >= tl_next:
            timeline.append((t, cv2.resize(f360, (120, max(2, int(f360.shape[0] * 120 / 360))))))
            tl_next += tl_every
        if i in mids:
            k = mids[i]
            cv2.imwrite(os.path.join(kdir, f"shot{k + 1:03d}.jpg"), f360, [cv2.IMWRITE_JPEG_QUALITY, 72])
            per_shot[k]["key"] = f"keyframes/shot{k + 1:03d}.jpg"
            per_shot[k]["colours"] = kmeans_colours(cv2.resize(f360, (64, int(64 * f360.shape[0] / 360))))
        if i % step:
            continue
        g160 = cv2.cvtColor(cv2.resize(f360, (160, max(2, int(f360.shape[0] * 160 / 360)))), cv2.COLOR_BGR2GRAY)
        hsv = cv2.cvtColor(cv2.resize(f360, (90, max(2, int(f360.shape[0] * 90 / 360)))), cv2.COLOR_BGR2HSV)
        ps = per_shot[si]
        ps["luma"].append(float(g160.mean()))
        ps["sat"].append(float(hsv[..., 1].mean()))
        ps["con"].append(float(g160.std()))
        if prev_g is not None and prev_shot == si and prev_g.shape == g160.shape:
            fl = cv2.calcOpticalFlowFarneback(prev_g, g160, None, 0.5, 3, 15, 3, 5, 1.2, 0)
            Hh, Ww = g160.shape
            dt = step / fps
            dx, dy = float(fl[..., 0].mean()), float(fl[..., 1].mean())
            yy, xx = np.mgrid[0:Hh, 0:Ww]
            rx, ry = xx - Ww / 2.0, yy - Hh / 2.0
            r = np.sqrt(rx ** 2 + ry ** 2) + 1e-6
            m = r > 0.15 * Ww
            radial = float(((fl[..., 0] * rx + fl[..., 1] * ry) / r)[m].mean())
            mag = np.sqrt(fl[..., 0] ** 2 + fl[..., 1] ** 2)
            resid = float(np.sqrt((fl[..., 0] - dx) ** 2 + (fl[..., 1] - dy) ** 2).mean())
            # normalised to frame WIDTHS per second
            ps["flow"].append([dx / Ww / dt, dy / Ww / dt, radial / Ww / dt, float(mag.mean()) / Ww / dt,
                               resid / Ww / dt])
        prev_g, prev_shot = g160, si
        # text bands at ~5 fps
        if (i // step) % 2 == 0:
            gray = cv2.cvtColor(f360, cv2.COLOR_BGR2GRAY)
            H = gray.shape[0]
            boxes, bw = text_boxes(gray)
            text_samples += 1
            if boxes:
                any_text += 1
            sig = [None] * NB
            masks = {}
            for (x, y, w, h) in boxes:
                b = min(NB - 1, int((y + h / 2) / H * NB))
                band_h[b].append(h / H)
                m = masks.setdefault(b, np.zeros_like(bw))
                m[y:y + h, x:x + w] = bw[y:y + h, x:x + w]      # text strokes inside the boxes only
                if len(band_pix[b]) < 60:
                    band_pix[b].append(f360[y:y + h, x:x + w].reshape(-1, 3)[::7].copy())
            for b, m in masks.items():
                y0, y1 = max(0, int((b - 1) * H / NB)), min(H, int((b + 2) * H / NB))
                sig[b] = cv2.resize(m[y0:y1], (48, 12), interpolation=cv2.INTER_AREA) > 30
            for b in range(NB):
                if sig[b] is not None:
                    band_occ[b] += 1
                p, held = prev_band_sig[b] if prev_band_sig[b] else (None, 0)
                changed = False
                if p is None and sig[b] is not None:
                    changed = True                     # text appeared
                elif p is not None and sig[b] is not None:
                    inter = np.logical_and(p, sig[b]).sum()
                    uni = np.logical_or(p, sig[b]).sum() + 1e-6
                    changed = inter / uni < 0.4        # text replaced
                # count a change only when the previous state had held >= 2 samples (~0.4 s):
                # flicker from textured backgrounds does not hold, captions do
                if changed and held >= 2:
                    band_changes[b] += 1
                prev_band_sig[b] = (sig[b], 1 if (changed or (p is None) != (sig[b] is None)) else held + 1)
    proc.stdout.close()
    proc.wait()
    nframes = len(luma_all)
    real_fps = fps
    # black / flash runs
    runs = []
    cur = None
    for j, l in enumerate(luma_all):
        kind = "black" if l < 18 else ("white" if l > 235 else None)
        if j > 0 and kind is None and l - luma_all[j - 1] > 70:
            kind = "flash"
        if cur and cur[0] == kind:
            cur[2] = j
        else:
            if cur and cur[0]:
                runs.append(cur)
            cur = [kind, j, j]
    if cur and cur[0]:
        runs.append(cur)
    bf = [{"kind": k, "start": round(a / real_fps, 3), "end": round((b + 1) / real_fps, 3),
           "frames": b - a + 1} for k, a, b in runs]
    # text bands summary
    dmin = max(dur, 1e-6) / 60.0
    bands = []
    for b in range(NB):
        occ = band_occ[b] / max(1, text_samples)
        bands.append({"band": b, "y_from": round(b / NB, 2), "y_to": round((b + 1) / NB, 2),
                      "occupancy": round(float(occ), 3), "changes_per_min": round(float(band_changes[b] / dmin), 1),
                      "median_text_h": round(float(np.median(band_h[b])), 4) if band_h[b] else None})
    return {"per_shot": per_shot, "black_flash": bf, "bands": bands, "band_pix": band_pix,
            "text_share": round(any_text / max(1, text_samples), 3), "text_samples": text_samples,
            "timeline": timeline, "frames_decoded": nframes, "analysis_step": step}


def summarise_text(bands, band_pix):
    import numpy as np, cv2
    # caption band: lower 3/4 of frame, occupied, and CHANGING (captions change, titles and logos do not)
    cands = [b for b in bands if 0.25 <= b["y_from"] < 0.95 and b["occupancy"] >= 0.12]
    cap = None
    if cands:
        best = max(cands, key=lambda b: b["occupancy"] * min(b["changes_per_min"], 90) / 90.0)
        if best["changes_per_min"] >= 6:
            group = [b for b in bands if abs(b["band"] - best["band"]) <= 1 and b["occupancy"] >= 0.5 * best["occupancy"]]
            ys = [((b["y_from"] + b["y_to"]) / 2, b["occupancy"]) for b in group]
            yc = sum(y * w for y, w in ys) / sum(w for _, w in ys)
            px = [p for b in group for p in band_pix[b["band"]]]
            palette = []
            fill = None
            if px:
                allpx = np.concatenate(px).reshape(-1, 1, 3)
                palette = kmeans_colours(allpx, 3)
                bright = [c for c in palette if c["name"] in ("white", "yellow/gold") and c["share"] > 0.12]
                fill = bright[0]["name"] if bright else None
            cap = {"y_center": round(yc, 3), "bands": [b["band"] for b in group],
                   "occupancy": best["occupancy"], "changes_per_min": best["changes_per_min"],
                   "line_height_frac": best["median_text_h"], "palette_in_text_boxes": palette,
                   "fill_guess": fill,
                   "confidence": "medium" if best["occupancy"] > 0.35 and best["changes_per_min"] > 12 else "low"}
    title = None
    tops = [b for b in bands if b["y_from"] < 0.3 and b["occupancy"] >= 0.3]
    if tops:
        t = max(tops, key=lambda b: b["occupancy"])
        title = {"y_center": round((t["y_from"] + t["y_to"]) / 2, 3), "occupancy": t["occupancy"],
                 "changes_per_min": t["changes_per_min"], "line_height_frac": t["median_text_h"],
                 "kind": "persistent (title/handle/logo?)" if t["changes_per_min"] < 6 else "changing"}
    return cap, title


def label_from_stats(dx, dy, rad, mag, peak, jit, shot_len):
    """Rules validated 2026-12-09 on synthetic clips (static, zoom in/out 12 %/s, Ken Burns 3 %/s,
    pan 33 %/s and 8 %/s of width, tilt, sinusoidal handheld shake): 8/8 correct. Units: frame widths per second.
    A forward walk reads as zoom-in (radial expansion); fast real-world motion inside a static frame can read as handheld."""
    tm = math.hypot(dx, dy)
    if peak > 1.2 and (shot_len < 0.6 or peak > 3 * max(mag, 1e-6)):
        return "whip"
    if abs(rad) > 0.006 and abs(rad) > 0.6 * tm and jit < 0.05:
        return ("zoom-in" if rad > 0 else "zoom-out") + (" (slow)" if abs(rad) < 0.02 else "")
    if jit > 0.03 and jit > 1.5 * tm:
        return "handheld"
    if tm > 0.02:
        if abs(dx) >= abs(dy):
            lab = "pan-right" if dx < 0 else "pan-left"     # content moving left = camera panning right
        else:
            lab = "tilt-down" if dy < 0 else "tilt-up"
        return lab + (" (slow)" if tm < 0.05 else "")
    if jit > 0.03 or mag > 0.06:
        return "handheld"
    return "static"


def motion_label(flows, shot_len):
    import numpy as np
    if len(flows) < 1:
        return {"label": "too-short", "n": 0}
    f = np.array(flows)
    dx, dy, rad, mag, resid = [float(np.median(f[:, k])) for k in range(5)]
    peak = float(f[:, 3].max())
    jit = float(np.sqrt(f[:, 0].std() ** 2 + f[:, 1].std() ** 2)) if len(f) > 2 else 0.0
    lab = label_from_stats(dx, dy, rad, mag, peak, jit, shot_len)
    return {"label": lab, "n": len(flows), "dx": round(dx, 4), "dy": round(dy, 4), "zoom": round(rad, 4),
            "mag": round(mag, 4), "peak": round(peak, 3), "jitter": round(jit, 4), "subject_motion": round(resid, 4)}


def relabel_all():
    """Recompute motion labels from the stored flow numbers (no video decode) and rewrite LOCAL.md."""
    n = 0
    for lj in glob.glob(os.path.join(REFS, "*", "analysis", "**", "local.json"), recursive=True):
        try:
            R = json.load(open(lj, encoding="utf-8"))
        except Exception:
            continue
        if R.get("duplicate_of") or not R.get("shot_list"):
            continue
        labs = {}
        for r in R["shot_list"]:
            m = r["motion"]
            if m.get("n"):
                m["label"] = label_from_stats(m["dx"], m["dy"], m["zoom"], m["mag"], m["peak"], m["jitter"], r["len"])
            labs[m["label"]] = labs.get(m["label"], 0) + 1
        R.setdefault("visual", {})["motion_labels"] = labs
        R["motion_rules"] = "label_from_stats v2 (2026-12-09)"
        jdump(R, lj)
        with open(os.path.join(os.path.dirname(lj), "LOCAL.md"), "w", encoding="utf-8") as f:
            f.write(local_md(R))
        n += 1
    print("relabelled", n)


def contact_sheets(outdir, shots, per_shot, timeline):
    import cv2, numpy as np
    for old in glob.glob(os.path.join(outdir, "sheet-*.jpg")) + glob.glob(os.path.join(outdir, "timeline-*.jpg")):
        os.remove(old)
    sheets = []
    cols, rows, tw = 6, 5, 180
    thumbs = []
    for k, ps in enumerate(per_shot):
        p = os.path.join(outdir, ps["key"]) if ps["key"] else None
        im = cv2.imread(p) if p and os.path.exists(p) else None
        if im is None:
            im = np.zeros((320, 180, 3), np.uint8)
        im = cv2.resize(im, (tw, int(im.shape[0] * tw / im.shape[1])))
        s, e = shots[k][0], shots[k][1]
        lab = f"#{k + 1} {ts(s)} {e - s:.1f}s"
        cv2.rectangle(im, (0, 0), (tw, 18), (0, 0, 0), -1)
        cv2.putText(im, lab, (3, 13), cv2.FONT_HERSHEY_SIMPLEX, 0.4, (255, 255, 255), 1, cv2.LINE_AA)
        thumbs.append(im)

    def grid(ims, cols, rows, name):
        out = []
        th = max(i.shape[0] for i in ims)
        per = cols * rows
        for pg in range(0, len(ims), per):
            chunk = ims[pg:pg + per]
            r = math.ceil(len(chunk) / cols)
            W = ims[0].shape[1]
            canvas = np.full((r * (th + 2), cols * (W + 2), 3), 30, np.uint8)
            for j, im in enumerate(chunk):
                y, x = (j // cols) * (th + 2), (j % cols) * (W + 2)
                canvas[y:y + im.shape[0], x:x + im.shape[1]] = im
            fn = f"{name}-{pg // per + 1:02d}.jpg"
            cv2.imwrite(os.path.join(outdir, fn), canvas, [cv2.IMWRITE_JPEG_QUALITY, 75])
            out.append(fn)
        return out
    if thumbs:
        sheets = grid(thumbs, cols, rows, "sheet")
    tl = []
    tims = []
    for t, im in timeline:
        im = im.copy()
        cv2.rectangle(im, (0, 0), (im.shape[1], 14), (0, 0, 0), -1)
        cv2.putText(im, ts(t), (2, 11), cv2.FONT_HERSHEY_SIMPLEX, 0.36, (255, 255, 255), 1, cv2.LINE_AA)
        tims.append(im)
    if tims:
        tl = grid(tims, 10, 6, "timeline")
    return sheets, tl


# ----------------------------------------------------------------------------- audio
_DEMUCS = None
_WHISPER = None
_ALIGN = {}


def kweight(x, sr):
    from scipy.signal import lfilter
    import numpy as np

    def shelf(G, Q, fc):
        A = 10 ** (G / 40.0); w0 = 2 * math.pi * fc / sr; al = math.sin(w0) / (2 * Q); c = math.cos(w0)
        b = [A * ((A + 1) + (A - 1) * c + 2 * math.sqrt(A) * al), -2 * A * ((A - 1) + (A + 1) * c),
             A * ((A + 1) + (A - 1) * c - 2 * math.sqrt(A) * al)]
        a = [(A + 1) - (A - 1) * c + 2 * math.sqrt(A) * al, 2 * ((A - 1) - (A + 1) * c),
             (A + 1) - (A - 1) * c - 2 * math.sqrt(A) * al]
        return b, a

    def hp(Q, fc):
        w0 = 2 * math.pi * fc / sr; al = math.sin(w0) / (2 * Q); c = math.cos(w0)
        return [(1 + c) / 2, -(1 + c), (1 + c) / 2], [1 + al, -2 * c, 1 - al]
    b1, a1 = shelf(3.99984385397, 0.7071752369554193, 1681.9744509555319)
    b2, a2 = hp(0.5003270373253953, 38.13547087613982)
    return lfilter(b2, a2, lfilter(b1, a1, x, axis=-1), axis=-1)


def momentary(x, sr, hop=0.5, win=0.4):
    """x: (ch, n). Returns times, LUFS-ish momentary loudness per hop."""
    import numpy as np
    y = kweight(x, sr)
    p = (y ** 2).sum(axis=0)
    cs = np.concatenate([[0], np.cumsum(p)])
    W = int(win * sr)
    out, tt = [], []
    t = 0.0
    n = x.shape[1]
    while t * sr < n:
        c = int(t * sr)
        a, b = max(0, c - W // 2), min(n, c + W // 2)
        ms = (cs[b] - cs[a]) / max(1, b - a)
        out.append(-0.691 + 10 * math.log10(ms + 1e-12))
        tt.append(t)
        t += hop
    return np.array(tt), np.array(out)


def integrated(x, sr):
    import numpy as np
    y = kweight(x, sr)
    p = (y ** 2).sum(axis=0)
    W, H = int(0.4 * sr), int(0.1 * sr)
    cs = np.concatenate([[0], np.cumsum(p)])
    blocks = np.array([(cs[i + W] - cs[i]) / W for i in range(0, len(p) - W, H)]) if len(p) > W else np.array([p.mean()])
    L = -0.691 + 10 * np.log10(blocks + 1e-12)
    g = blocks[L > -70]
    if not len(g):
        return None
    rel_gate = -0.691 + 10 * math.log10(g.mean()) - 10
    g2 = blocks[(L > -70) & (L > rel_gate)]
    return round(-0.691 + 10 * math.log10(g2.mean()), 2) if len(g2) else None


def load_audio(video, sr=44100):
    import numpy as np
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", video, "-vn", "-f", "f32le", "-ac", "2", "-ar", str(sr), "-"],
                         capture_output=True).stdout
    if not raw:
        return None
    return np.frombuffer(raw, dtype=np.float32).reshape(-1, 2).T.copy()


def separate(a):
    global _DEMUCS
    import torch
    from demucs.pretrained import get_model
    from demucs.apply import apply_model
    if _DEMUCS is None:
        _DEMUCS = get_model("htdemucs"); _DEMUCS.eval()
    wav = torch.from_numpy(a)
    ref = wav.mean(0)
    mu, sd = ref.mean(), ref.std() + 1e-8
    with torch.no_grad():
        out = apply_model(_DEMUCS, ((wav - mu) / sd)[None], shifts=0, split=True, overlap=0.1, progress=False)[0]
    out = out * sd + mu
    names = _DEMUCS.sources
    voc = out[names.index("vocals")].numpy()
    rest = sum(out[i] for i in range(len(names)) if names[i] != "vocals").numpy()
    return voc, rest


def audio_analysis(video, cuts, fps, words):
    import numpy as np, librosa
    from scipy.signal import resample_poly
    a = load_audio(video)
    if a is None or a.shape[1] < 44100 * 0.5:
        return None, None
    sr = 44100
    res = {"stems": "demucs htdemucs, in memory, never written"}
    try:
        voc, mus = separate(a)
    except Exception as e:
        res["stems"] = f"demucs FAILED ({e!s:.120}); vocals=mix, no_vocals=none"
        voc, mus = a, np.zeros_like(a)
    res["integrated_lufs_mix"] = integrated(a, sr)
    tt, Lmix = momentary(a, sr)
    _, Lvoc = momentary(voc, sr)
    _, Lmus = momentary(mus, sr)
    res["loudness_curve"] = {"hop_s": 0.5, "mix": [round(float(x), 1) for x in Lmix],
                             "vocals": [round(float(x), 1) for x in Lvoc], "no_vocals": [round(float(x), 1) for x in Lmus]}
    # music presence: tonal energy in no_vocals
    m22 = librosa.to_mono(resample_poly(mus, 1, 2, axis=-1).astype(np.float32))
    flat = librosa.feature.spectral_flatness(y=m22, n_fft=2048, hop_length=1024)[0]
    ft = np.arange(len(flat)) * 1024 / 22050.0
    win_music = []
    for j, t in enumerate(tt):
        k = (ft >= t - 0.25) & (ft < t + 0.25)
        fl = float(np.median(flat[k])) if k.any() else 1.0
        win_music.append(bool(Lmus[j] > -42 and fl < 0.06))
    share = float(np.mean(win_music)) if win_music else 0.0
    res["music"] = {"present": share >= 0.35, "share_of_windows": round(share, 3),
                    "median_no_vocals_lufs": round(float(np.median(Lmus)), 1),
                    "median_flatness": round(float(np.median(flat)), 4),
                    "rule": "window = no_vocals > -42 LUFS AND spectral flatness < 0.06; present if >= 35% of windows"}
    # tempo + beats
    oenv = librosa.onset.onset_strength(y=m22, sr=22050, hop_length=512)
    tempo, beats = librosa.beat.beat_track(onset_envelope=oenv, sr=22050, hop_length=512, units="time")
    tempo = float(np.atleast_1d(tempo)[0]) if np.size(tempo) else 0.0
    beats = [round(float(b), 3) for b in beats]
    res["music"]["tempo_bpm"] = round(tempo, 1)
    res["music"]["beats"] = beats
    tol = 2.0 / (fps or 30.0)
    if beats and cuts:
        al = [c for c in cuts if min(abs(c - b) for b in beats) <= tol]
        bps = len(beats) / max(1e-6, beats[-1] - beats[0]) if len(beats) > 1 else 0
        res["music"]["cuts_on_beat_pct"] = round(100 * len(al) / len(cuts), 1)
        res["music"]["cuts_on_beat_chance_pct"] = round(100 * min(1.0, 2 * tol * bps), 1)
        res["music"]["cuts_on_beat_rule"] = f"cut within 2 frames ({tol * 1000:.0f} ms) of a librosa beat"
    # voice level during speech
    sp = np.zeros(len(tt), bool)
    for w in words or []:
        sp |= (tt >= w["s"] - 0.2) & (tt <= w["e"] + 0.2)
    vlev = float(np.median(Lvoc[sp])) if sp.any() else (float(np.percentile(Lvoc, 90)) if len(Lvoc) else -70)
    res["voice_median_lufs_during_speech"] = round(vlev, 1)
    if sp.any() and (~sp).any():
        res["music_under_voice_db"] = round(float(np.median(Lmus[sp])) - vlev, 1)
    # SFX candidates: sharp transients in no_vocals, off the beat grid
    ons = librosa.onset.onset_detect(onset_envelope=oenv, sr=22050, hop_length=512, units="time", delta=0.25)
    env = librosa.feature.rms(y=m22, frame_length=1024, hop_length=256)[0]
    et = np.arange(len(env)) * 256 / 22050.0
    edb = 20 * np.log10(env + 1e-9)
    cent = librosa.feature.spectral_centroid(y=m22, sr=22050, n_fft=1024, hop_length=256)[0]
    sfx = []
    for o in ons:
        k = int(o * 22050 / 256)
        if k < 4 or k >= len(edb) - 2:
            continue
        before = float(edb[max(0, k - 12):k - 2].mean())
        peak = float(edb[k:k + 6].max())
        jump = peak - before
        if jump < 8 or peak < -45:
            continue
        on_beat = bool(beats) and res["music"]["present"] and min(abs(o - b) for b in beats) <= 0.06
        if on_beat:
            continue
        c = float(np.median(cent[k:k + 8]))
        kind = "high (whoosh/hiss/riser?)" if c > 4000 else ("low (boom/hit?)" if c < 400 else "mid (click/pop/ding?)")
        near = min((abs(o - c2) for c2 in cuts), default=99)
        sfx.append({"t": round(float(o), 2), "jump_db": round(jump, 1), "peak_dbfs": round(peak, 1),
                    "vs_voice_db": round(peak - (vlev + 0.691 - 3), 1), "band": kind,
                    "on_cut": near <= 0.12})
    sfx.sort(key=lambda s: -s["jump_db"])
    res["sfx_candidates"] = sorted(sfx[:60], key=lambda s: s["t"])
    res["sfx_count"] = len(sfx)
    res["sfx_on_cut"] = sum(1 for s in sfx if s["on_cut"])
    res["sfx_rule"] = "onset in no_vocals, >=8 dB jump in 50 ms, not within 60 ms of a beat when music is present; CANDIDATES"
    # silence
    sil, cur = [], None
    for j, l in enumerate(Lmix):
        if l < -50:
            cur = [tt[j], tt[j]] if cur is None else [cur[0], tt[j]]
        else:
            if cur and cur[1] - cur[0] >= 0.5:
                sil.append({"start": round(float(cur[0]), 1), "end": round(float(cur[1]) + 0.5, 1)})
            cur = None
    if cur and cur[1] - cur[0] >= 0.5:
        sil.append({"start": round(float(cur[0]), 1), "end": round(float(cur[1]) + 0.5, 1)})
    res["silences"] = sil
    voc16 = resample_poly(voc.mean(axis=0), 160, 441).astype(np.float32)
    del a, voc, mus, m22
    import gc; gc.collect()
    return res, voc16


# ----------------------------------------------------------------------------- transcript
def transcribe(audio16k):
    global _WHISPER
    import numpy as np
    from faster_whisper import WhisperModel
    if _WHISPER is None:
        _WHISPER = WhisperModel("small", device="cpu", compute_type="int8", cpu_threads=THREADS)
    segs, info = _WHISPER.transcribe(audio16k, word_timestamps=True, vad_filter=True, beam_size=1,
                                     condition_on_previous_text=False)
    segs = list(segs)
    words = [{"w": w.word.strip(), "s": round(w.start, 3), "e": round(w.end, 3), "p": round(w.probability, 3)}
             for s in segs for w in (s.words or [])]
    lang = info.language
    out = {"engine": "faster-whisper small int8 (vocals stem)", "language": lang,
           "language_p": round(info.language_probability, 3),
           "segments": [{"s": round(s.start, 2), "e": round(s.end, 2), "text": s.text.strip()} for s in segs],
           "aligned": False}
    if ALIGN and lang in ALIGN_LANGS and words:
        try:
            import whisperx
            if lang not in _ALIGN:
                _ALIGN[lang] = whisperx.load_align_model(language_code=lang, device="cpu")
            ma, meta = _ALIGN[lang]
            r = whisperx.align([{"start": s.start, "end": s.end, "text": s.text} for s in segs], ma, meta,
                               audio16k, "cpu", return_char_alignments=False)
            aw = [w for sg in r["segments"] for w in sg.get("words", []) if "start" in w and "end" in w]
            if len(aw) >= 0.8 * len(words):
                pmap = {}
                for w in words:
                    pmap.setdefault(w["w"].lower(), w["p"])
                words = [{"w": w["word"].strip(), "s": round(w["start"], 3), "e": round(w["end"], 3),
                          "p": round(float(w.get("score", pmap.get(w["word"].strip().lower(), 0.5))), 3)} for w in aw]
                out["aligned"] = True
                out["engine"] += " + WhisperX wav2vec2 alignment"
        except Exception as e:
            out["align_error"] = f"{e!s:.160}"
    out["words"] = words
    return out


def speech_stats(tr, dur):
    words = tr.get("words", []) if tr else []
    if not words:
        return {"n_words": 0}
    n = len(words)
    speech = sum(max(0.0, w["e"] - w["s"]) for w in words)
    pauses = []
    for a, b in zip(words, words[1:]):
        g = b["s"] - a["e"]
        if g > 0.3:
            pauses.append({"at": round(a["e"], 2), "len": round(g, 2), "after": a["w"]})
    wps = []
    t = 0.0
    while t < dur:
        c = sum(1 for w in words if t <= w["s"] < t + 2)
        wps.append(round(c / 2.0, 2))
        t += 2
    if n < 4 or speech < 1.0:
        return {"n_words": 0, "rejected_words": n, "note": "fewer than 4 words / 1 s of speech: treated as no speech (whisper hallucinates on music)"}
    hook = [w["w"] for w in words if w["s"] < 3.0]
    low = sum(1 for w in words if w["p"] < 0.3)
    return {"n_words": n, "wpm_over_runtime": round(n / max(dur, 1e-6) * 60, 1),
            "wps_while_talking": round(n / max(speech, 1e-6), 2),
            "speech_share": round(min(1.0, speech / max(dur, 1e-6)), 3),
            "first_word_at": words[0]["s"], "last_word_at": words[-1]["e"],
            "hook_first_3s": " ".join(hook), "wps_per_2s": wps,
            "pauses_over_0_3s": pauses, "n_pauses": len(pauses),
            "low_confidence_words": low}


# ----------------------------------------------------------------------------- local layer driver
def analyse_local(video, force=False):
    low_priority()
    outdir = out_dir_for(video)
    os.makedirs(outdir, exist_ok=True)
    lj = os.path.join(outdir, "local.json")
    h = sha1(video)
    if not force and os.path.exists(lj):
        try:
            old = json.load(open(lj, encoding="utf-8"))
            if old.get("sha1") == h and old.get("version") == VERSION and old.get("status") == "ok":
                return {"video": rel(video), "status": "cached", "secs": 0}
        except Exception:
            pass
    paused = False
    while free_gb() < MIN_FREE_GB:
        if not WAIT_DISK:
            return {"video": rel(video), "status": "stopped-disk", "secs": 0}
        if not paused:
            print(json.dumps({"pause": "free disk under %.0f GB (%.1f GB): waiting" % (MIN_FREE_GB, free_gb()),
                              "at": datetime.datetime.now().isoformat(timespec="seconds"), "next": rel(video)}), flush=True)
            paused = True
        time.sleep(120)
    if paused:
        print(json.dumps({"resume": "%.1f GB free" % free_gb(), "at": datetime.datetime.now().isoformat(timespec="seconds")}), flush=True)
    t0 = time.time()
    timings, errors = {}, []
    R = {"version": VERSION, "tool": "system/tools/ref-analyze.py", "video": rel(video), "ref": ref_of(video),
         "sha1": h, "created": datetime.datetime.now().isoformat(timespec="seconds")}
    # dedupe: identical bytes already analysed elsewhere?
    for other in glob.glob(os.path.join(REFS, "*", "analysis", "**", "local.json"), recursive=True):
        if os.path.abspath(other) == os.path.abspath(lj):
            continue
        try:
            with open(other, encoding="utf-8") as fh:
                if h not in fh.read(1500):
                    continue
            o = json.load(open(other, encoding="utf-8"))
        except Exception:
            continue
        if o.get("sha1") == h and o.get("version") == VERSION and o.get("status") == "ok" and not o.get("duplicate_of"):
            o2 = dict(o)
            o2.update({"video": rel(video), "ref": ref_of(video), "duplicate_of": rel(os.path.dirname(other)),
                       "created": R["created"]})
            jdump(o2, lj)
            with open(os.path.join(outdir, "LOCAL.md"), "w", encoding="utf-8") as f:
                f.write(f"# {rel(video)}\n\nByte-identical to `{o['video']}`: see `{rel(os.path.dirname(other))}/LOCAL.md`.\n")
            return {"video": rel(video), "status": "duplicate", "secs": round(time.time() - t0, 1)}

    def stage(name, fn):
        s = time.time()
        try:
            return fn()
        except Exception as e:
            errors.append({"stage": name, "error": f"{type(e).__name__}: {e!s:.300}",
                           "trace": traceback.format_exc()[-800:]})
            return None
        finally:
            timings[name] = round(time.time() - s, 1)

    info = stage("probe", lambda: probe(video))
    if not info or not info["duration_s"]:
        R.update({"status": "failed", "errors": errors or [{"stage": "probe", "error": "no duration"}]})
        jdump(R, lj)
        return {"video": rel(video), "status": "failed", "secs": round(time.time() - t0, 1)}
    R["probe"] = info
    dur, fps = info["duration_s"], info["fps"] or 30.0
    shots = stage("shots", lambda: detect_shots(video, fps, dur)) or [[0.0, dur, 0, int(dur * fps)]]
    legacy = stage("ffmpeg_scene_0_20", lambda: ffmpeg_scene_count(video))
    fp = stage("frames", lambda: frames_pass(video, info, shots, outdir))
    words_tr = None
    aud, voc16 = (None, None)
    if info["audio_channels"]:
        aud_v = stage("audio", lambda: audio_analysis(video, [s[0] for s in shots[1:]], fps, []))
        if aud_v:
            aud, voc16 = aud_v
        if voc16 is not None:
            words_tr = stage("transcript", lambda: transcribe(voc16))
            # re-derive voice level / music-under-voice now that words exist
            if aud and words_tr and words_tr.get("words"):
                import numpy as np
                tt = np.arange(len(aud["loudness_curve"]["vocals"])) * 0.5
                Lv = np.array(aud["loudness_curve"]["vocals"]); Lm = np.array(aud["loudness_curve"]["no_vocals"])
                sp = np.zeros(len(tt), bool)
                for w in words_tr["words"]:
                    sp |= (tt >= w["s"] - 0.2) & (tt <= w["e"] + 0.2)
                if sp.any():
                    aud["voice_median_lufs_during_speech"] = round(float(np.median(Lv[sp])), 1)
                    aud["music_under_voice_db"] = round(float(np.median(Lm[sp]) - np.median(Lv[sp])), 1)
                    for s in aud["sfx_candidates"]:
                        s["vs_voice_db"] = round(s["peak_dbfs"] - (aud["voice_median_lufs_during_speech"] + 0.691 - 3), 1)
    # assemble
    cuts = [round(s[0], 3) for s in shots[1:]]
    lens = [s[1] - s[0] for s in shots]
    import numpy as np
    R["shots"] = {
        "detector": f"PySceneDetect ContentDetector threshold={CONTENT_T} min_scene_len={MIN_SCENE_FRAMES}f",
        "count": len(shots), "cuts": len(cuts),
        "cuts_per_min": round(len(cuts) / (dur / 60.0), 1),
        "avg_shot_s": round(float(np.mean(lens)), 2), "median_shot_s": round(float(np.median(lens)), 2),
        "longest_shot": {"i": int(np.argmax(lens)) + 1, "start": round(shots[int(np.argmax(lens))][0], 2),
                         "len": round(float(max(lens)), 2)},
        "legacy_ffmpeg_scene_0_20": {"count": len(legacy) if legacy is not None else None,
                                     "times": [round(x, 2) for x in (legacy or [])][:400]},
    }
    rows = []
    if fp:
        for k, s in enumerate(shots):
            ps = fp["per_shot"][k]
            mo = motion_label(ps["flow"], s[1] - s[0])
            rows.append({"i": k + 1, "start": round(s[0], 3), "end": round(s[1], 3), "len": round(s[1] - s[0], 3),
                         "motion": mo,
                         "luma": round(float(np.mean(ps["luma"])), 1) if ps["luma"] else None,
                         "sat": round(float(np.mean(ps["sat"])), 1) if ps["sat"] else None,
                         "contrast": round(float(np.mean(ps["con"])), 1) if ps["con"] else None,
                         "colours": ps["colours"], "keyframe": ps["key"]})
        cap, title = summarise_text(fp["bands"], fp["band_pix"])
        sheets, tl = stage("sheets", lambda: contact_sheets(outdir, shots, fp["per_shot"], fp["timeline"])) or ([], [])
        labs = {}
        for r in rows:
            labs[r["motion"]["label"]] = labs.get(r["motion"]["label"], 0) + 1
        R["visual"] = {
            "frames_decoded": fp["frames_decoded"], "analysis_every_n_frames": fp["analysis_step"],
            "luma_mean": round(float(np.mean([r["luma"] for r in rows if r["luma"] is not None] or [0])), 1),
            "saturation_mean": round(float(np.mean([r["sat"] for r in rows if r["sat"] is not None] or [0])), 1),
            "contrast_mean": round(float(np.mean([r["contrast"] for r in rows if r["contrast"] is not None] or [0])), 1),
            "motion_labels": labs, "black_flash": fp["black_flash"],
            "text": {"share_of_samples_with_text": fp["text_share"], "samples": fp["text_samples"],
                     "caption_band": cap, "top_text": title, "bands": fp["bands"],
                     "method": "morphological-gradient text lines in 20 bands at ~5 fps; NO OCR"},
            "sheets": sheets, "timeline_sheets": tl,
        }
    R["shot_list"] = rows
    if words_tr:
        R["transcript"] = words_tr
        R["speech"] = speech_stats(words_tr, dur)
        cap = (R.get("visual") or {}).get("text", {}).get("caption_band")
        if cap and R["speech"].get("n_words"):
            wpm = R["speech"]["wpm_over_runtime"]
            if cap["changes_per_min"]:
                cap["words_per_caption_est"] = round(wpm / cap["changes_per_min"], 1)
    if aud:
        R["audio"] = aud
    R["timings_s"] = timings
    R["errors"] = errors
    R["status"] = "ok" if not errors else "partial"     # partial is re-run next time (not cached)
    R["seconds"] = round(time.time() - t0, 1)
    jdump(R, lj)
    with open(os.path.join(outdir, "LOCAL.md"), "w", encoding="utf-8") as f:
        f.write(local_md(R))
    if words_tr:
        with open(os.path.join(outdir, "words.txt"), "w", encoding="utf-8") as f:
            for s in words_tr["segments"]:
                f.write(f"{ts(s['s'])}-{ts(s['e'])}  {s['text']}\n")
    return {"video": rel(video), "status": R["status"], "secs": R["seconds"], "dur": dur,
            "errors": [e["stage"] + ": " + e["error"][:100] for e in errors]}


def local_md(R):
    p = R.get("probe", {}); sh = R.get("shots", {}); v = R.get("visual", {}); a = R.get("audio", {}); s = R.get("speech", {})
    L = [f"# Local analysis: `{R['video']}`", "",
         f"Tool `{R['tool']}` v{R['version']}, {R['created']}, sha1 `{R['sha1'][:12]}`, status **{R['status']}**. "
         "All numbers are measured by instruments (see the tool header for what each one can and cannot do).", "",
         "## Probe",
         f"{p.get('duration_s')} s, {p.get('width')}x{p.get('height')} {p.get('orientation')}, {p.get('fps')} fps, "
         f"{p.get('vcodec')} {p.get('bitrate_kbps')} kbps, audio {p.get('acodec')} {p.get('audio_channels')}ch.", "",
         "## Pacing",
         f"- shots {sh.get('count')} ({sh.get('detector')}), **{sh.get('cuts_per_min')} cuts/min**, "
         f"avg {sh.get('avg_shot_s')} s, median {sh.get('median_shot_s')} s; longest #{sh.get('longest_shot', {}).get('i')} "
         f"at {ts(sh.get('longest_shot', {}).get('start', 0))} ({sh.get('longest_shot', {}).get('len')} s)",
         f"- legacy ffmpeg scene>0.20 hits: {sh.get('legacy_ffmpeg_scene_0_20', {}).get('count')}",
         f"- camera/motion labels per shot: {v.get('motion_labels')}"]
    if s.get("n_words"):
        L += ["", "## Speech",
              f"- {s['n_words']} words, **{s['wpm_over_runtime']} wpm over runtime**, {s['wps_while_talking']} words/s while talking, "
              f"speech {int(100 * s['speech_share'])}% of runtime, language {R['transcript']['language']} "
              f"(p={R['transcript']['language_p']}), aligned={R['transcript']['aligned']}",
              f"- first word at {s['first_word_at']} s. **Hook (first 3 s):** \"{s['hook_first_3s']}\"",
              f"- {s['n_pauses']} pauses > 0.3 s; {s['low_confidence_words']} low-confidence words (p<0.3)"]
    else:
        L += ["", "## Speech", "- no words detected"]
    if a:
        m = a.get("music", {})
        L += ["", "## Sound",
              f"- integrated loudness {a.get('integrated_lufs_mix')} LUFS (mix); voice median {a.get('voice_median_lufs_during_speech')} LUFS during speech",
              f"- music: **{'yes' if m.get('present') else 'no'}** ({int(100 * m.get('share_of_windows', 0))}% of windows tonal), "
              f"tempo {m.get('tempo_bpm')} bpm, music under voice {a.get('music_under_voice_db')} dB",
              f"- cuts on beat: {m.get('cuts_on_beat_pct')}% (chance {m.get('cuts_on_beat_chance_pct')}%)",
              f"- SFX candidates: {a.get('sfx_count')} ({a.get('sfx_on_cut')} on a cut): " +
              ", ".join(f"{ts(x['t'])} {x['band'].split(' ')[0]} {x['vs_voice_db']:+.0f}dB" for x in a.get("sfx_candidates", [])[:25]),
              f"- silences >= 0.5 s: {len(a.get('silences', []))}"]
    if v:
        t = v.get("text", {}); c = t.get("caption_band"); tt = t.get("top_text")
        L += ["", "## Look",
              f"- luma {v.get('luma_mean')}, saturation {v.get('saturation_mean')}, contrast {v.get('contrast_mean')} (0-255)",
              f"- black/flash runs: {len(v.get('black_flash', []))}: " + ", ".join(f"{x['kind']}@{ts(x['start'])}({x['frames']}f)" for x in v.get('black_flash', [])[:12]),
              f"- text on screen in {int(100 * t.get('share_of_samples_with_text', 0))}% of samples",
              (f"- **caption band** y={c['y_center']} of height, line height {c['line_height_frac']}, changes {c['changes_per_min']}/min, "
               f"~{c.get('words_per_caption_est')} words/caption, fill guess {c['fill_guess']}, palette {[x['name'] for x in c['palette_in_text_boxes']]} ({c['confidence']} confidence)")
              if c else "- caption band: none detected (no changing text in the lower 3/4)",
              (f"- top text y={tt['y_center']} ({tt['kind']}, occupancy {tt['occupancy']})" if tt else "- top text: none"),
              f"- sheets: {', '.join(v.get('sheets', []))}; timeline: {', '.join(v.get('timeline_sheets', []))}"]
    L += ["", "## Shot list", "", "| # | start | len | motion | luma | sat | colours |", "|---|---|---|---|---|---|---|"]
    for r in R.get("shot_list", []):
        L.append(f"| {r['i']} | {ts(r['start'])} | {r['len']:.2f} | {r['motion']['label']} | {r['luma']} | {r['sat']} | "
                 f"{' '.join(c['name'] for c in (r['colours'] or []))} |")
    if R.get("transcript", {}).get("segments"):
        L += ["", "## Transcript (segments)", ""]
        L += [f"- {ts(x['s'])} {x['text']}" for x in R["transcript"]["segments"]]
    if R.get("errors"):
        L += ["", "## Errors"] + [f"- {e['stage']}: {e['error']}" for e in R["errors"]]
    L += ["", f"Timings (s): {R.get('timings_s')}"]
    return "\n".join(L) + "\n"


# ----------------------------------------------------------------------------- semantic layer
SEM_SCHEMA = {
    "type": "object",
    "properties": {
        "summary": {"type": "object", "properties": {
            "hook_type": {"type": "string"}, "hook_text": {"type": "string"}, "hook_visual": {"type": "string"},
            "structure": {"type": "string"},
            "beat_map": {"type": "array", "items": {"type": "object", "properties": {
                "t": {"type": "string"}, "beat": {"type": "string"}, "note": {"type": "string"}}, "required": ["t", "beat", "note"]}},
            "ending_type": {"type": "string"}, "ending_text": {"type": "string"},
            "voiceover": {"type": "string", "description": "who speaks, tone, speed, emphasis, emotional changes with timestamps"},
            "music": {"type": "string", "description": "genre/mood, emotional arc with timestamps, sync with cuts"},
            "sfx": {"type": "string", "description": "which effects, when, how loud, what for"},
            "broll_relation": {"type": "string"}, "motion_graphics": {"type": "string"},
            "typography": {"type": "string", "description": "caption font look, case, colour, outline, position, animation, words per caption, emphasis rule, titles"},
            "transitions_camera_vfx": {"type": "string"}, "grade_composition_quality": {"type": "string"},
            "pacing_retention": {"type": "string", "description": "cut frequency, retention techniques, pattern interrupts with timestamps"},
            "what_makes_it_work": {"type": "array", "items": {"type": "string"}},
            "what_to_steal": {"type": "array", "items": {"type": "string"}},
            "format_fit": {"type": "string"}},
            "required": ["hook_type", "hook_text", "structure", "beat_map", "ending_type", "voiceover", "music", "sfx",
                         "broll_relation", "motion_graphics", "typography", "transitions_camera_vfx",
                         "grade_composition_quality", "pacing_retention", "what_makes_it_work", "what_to_steal", "format_fit"]},
        "scenes": {"type": "array", "items": {"type": "object", "properties": {
            "t_start": {"type": "string"}, "t_end": {"type": "string"},
            "narration_or_dialogue": {"type": "string"}, "on_screen_text": {"type": "string"},
            "visual": {"type": "string"}, "motion_graphics": {"type": "string"}, "transition": {"type": "string"},
            "sfx": {"type": "string"}, "music": {"type": "string"}, "caption_style": {"type": "string"},
            "purpose_for_viewer": {"type": "string"}, "retention_device": {"type": "string"}},
            "required": ["t_start", "t_end", "narration_or_dialogue", "on_screen_text", "visual", "motion_graphics",
                         "transition", "sfx", "music", "caption_style", "purpose_for_viewer", "retention_device"]}},
        "confidence_notes": {"type": "string"},
    },
    "required": ["summary", "scenes", "confidence_notes"],
}


def local_digest(R, max_words=900):
    """The measured numbers handed to any semantic provider, so it does not contradict them."""
    sh, a, s, v = R.get("shots", {}), R.get("audio", {}), R.get("speech", {}), R.get("visual", {})
    lines = [f"MEASURED FACTS (instruments; do not contradict cut times):",
             f"duration {R['probe']['duration_s']} s, {R['probe']['width']}x{R['probe']['height']}, {R['probe']['fps']} fps",
             f"shots {sh.get('count')}, cuts/min {sh.get('cuts_per_min')}, median shot {sh.get('median_shot_s')} s",
             "shot starts (s) + motion label: " + "; ".join(f"#{r['i']} {r['start']:.2f} {r['motion']['label']}" for r in R.get("shot_list", [])[:250])]
    if a:
        m = a.get("music", {})
        lines += [f"music present={m.get('present')} tempo={m.get('tempo_bpm')} bpm, cuts on beat {m.get('cuts_on_beat_pct')}% (chance {m.get('cuts_on_beat_chance_pct')}%), music under voice {a.get('music_under_voice_db')} dB",
                  "SFX transient candidates (s): " + ", ".join(f"{x['t']}{'*cut' if x['on_cut'] else ''}" for x in a.get("sfx_candidates", [])),
                  f"integrated loudness {a.get('integrated_lufs_mix')} LUFS"]
    c = (v.get("text") or {}).get("caption_band")
    if c:
        lines.append(f"caption band centre y={c['y_center']} of frame height, line height {c['line_height_frac']}, changes {c['changes_per_min']}/min")
    if s.get("n_words"):
        lines.append(f"speech: {s['n_words']} words, {s['wpm_over_runtime']} wpm, language {R['transcript']['language']}")
        ws = R["transcript"]["words"][:max_words]
        lines.append("WORDS (start s:word): " + " ".join(f"{w['s']:.1f}:{w['w']}" for w in ws))
    return "\n".join(lines)


SEM_PROMPT = """You are a senior short-form video editor breaking down a REFERENCE video for an editor who must
reproduce its craft (never its content). Watch AND listen to the whole video. Produce the JSON schema exactly.
Rules:
- Every timestamp is mm:ss.s from the start of the video (seconds always below 60: 01:01.8, never 00:61.8).
- Read every on-screen text you can (numbers, UI, headlines) and quote it.
- Voice: say whether it sounds human or synthetic, male or female, and how sure you are.
- Scenes: one row per meaningful beat (group consecutive measured shots that serve one purpose; split when the
  narration, purpose or visual idea changes). Cover the whole video with no gaps. Use the measured shot starts
  as scene boundaries where they apply; do not invent cuts the measurement does not show.
- narration_or_dialogue: the words spoken in that span (quote, translate to English in [brackets] if not English).
- on_screen_text: every visible text other than burned-in captions (titles, labels, numbers, maps); captions go in caption_style.
- caption_style: font look (e.g. heavy sans, serif), case, colour, outline/shadow/box, position, how it animates in,
  words per caption, key-word emphasis.
- sfx: name each effect you HEAR (whoosh, riser, hit, ding, pop, record scratch, camera shutter...) with its time and
  purpose; "none" if none. music: mood, changes, drops, and whether cuts land on beats.
- purpose_for_viewer / retention_device: why this beat keeps a viewer watching (open loop, reveal, pattern interrupt,
  payoff, curiosity gap, contrast, humour, emotional spike...).
- what_makes_it_work: exactly 5 bullets. what_to_steal: exactly 5 concrete, reusable editing techniques with how
  to do them (numbers: frames, seconds, sizes) that a Remotion/ffmpeg editor could implement on DIFFERENT footage.
- format_fit: which of these formats it fits best and why: nas-explainer, kindness-test, pov-walk-up, voiceover-broll,
  ai-story-reel, ai-explainer, podcast-clip, cinematic-trailer, aesthetic-beat-montage, talking-to-camera-effects,
  no-money-travel, country-template-reels, portraits-of-strangers, split-debate, other.
- confidence_notes: what you could not perceive reliably.
The measured numbers below come from deterministic instruments; where your perception disagrees, say so in
confidence_notes instead of overriding them.
"""


def semantic_paths(outdir, provider):
    return os.path.join(outdir, f"semantic.{provider}.json"), os.path.join(outdir, f"BREAKDOWN.{provider}.md")


def breakdown_md(S, R):
    sm = S["summary"]
    L = [f"# Breakdown: `{R['video']}`", "",
         f"Provider **{S.get('provider')}** ({S.get('model')}), {S.get('created')}. "
         f"Measured numbers come from `local.json` (shots {R['shots']['count']}, {R['shots']['cuts_per_min']} cuts/min"
         + (f", {R['speech']['wpm_over_runtime']} wpm" if R.get('speech', {}).get('n_words') else "") + ").", ""]
    if S.get("provenance"):
        L += ["**Provenance:** " + "; ".join(f"{k}: {', '.join(v)}" for k, v in S["provenance"].items()), ""]
    L += [f"**Hook ({sm.get('hook_type')}):** {sm.get('hook_text')}" + (f" / visual: {sm['hook_visual']}" if sm.get("hook_visual") else ""), "",
          f"**Structure:** {sm.get('structure')}", ""]
    if sm.get("beat_map"):
        L += ["**Beat map:** " + " | ".join(f"{b['t']} {b['beat']}: {b['note']}" for b in sm["beat_map"]), ""]
    for k, lab in [("voiceover", "Voice"), ("music", "Music"), ("sfx", "SFX"), ("broll_relation", "B-roll vs words"),
                   ("motion_graphics", "Motion graphics / maps"), ("typography", "Typography / captions"),
                   ("transitions_camera_vfx", "Transitions, camera, VFX"), ("grade_composition_quality", "Grade, composition, quality"),
                   ("pacing_retention", "Pacing and retention")]:
        if sm.get(k):
            L.append(f"**{lab}:** {sm[k]}  ")
    L += ["", f"**Ending ({sm.get('ending_type')}):** {sm.get('ending_text', '')}", "",
          "## Timestamped breakdown", "",
          "| time | words | on-screen text | visual | graphics | transition | sfx | music | captions | purpose | retention |",
          "|---|---|---|---|---|---|---|---|---|---|---|"]
    esc = lambda x: str(x or "").replace("|", "/").replace("\n", " ")
    for r in S["scenes"]:
        L.append(f"| {r['t_start']}-{r['t_end']} | {esc(r['narration_or_dialogue'])} | {esc(r['on_screen_text'])} | {esc(r['visual'])} | "
                 f"{esc(r['motion_graphics'])} | {esc(r['transition'])} | {esc(r['sfx'])} | {esc(r['music'])} | {esc(r['caption_style'])} | "
                 f"{esc(r['purpose_for_viewer'])} | {esc(r['retention_device'])} |")
    L += ["", "## What makes it work", ""] + [f"{i + 1}. {x}" for i, x in enumerate(sm.get("what_makes_it_work", []))]
    L += ["", "## What to steal", ""] + [f"{i + 1}. {x}" for i, x in enumerate(sm.get("what_to_steal", []))]
    L += ["", f"**Format fit:** {sm.get('format_fit')}", "", f"**Confidence notes:** {S.get('confidence_notes')}", ""]
    return "\n".join(L)


def validate_semantic(S):
    miss = [k for k in SEM_SCHEMA["required"] if k not in S]
    miss += [f"summary.{k}" for k in SEM_SCHEMA["properties"]["summary"]["required"] if k not in S.get("summary", {})]
    req = SEM_SCHEMA["properties"]["scenes"]["items"]["required"]
    for i, r in enumerate(S.get("scenes", [])):
        miss += [f"scenes[{i}].{k}" for k in req if k not in r]
    return miss


def _fix_ts(x):
    """Models sometimes write 00:61.8; normalise any m:ss(.s) with ss >= 60."""
    m = re.fullmatch(r"\s*(\d+):(\d+(?:\.\d+)?)\s*", str(x or ""))
    if not m:
        return x
    return ts(int(m.group(1)) * 60 + float(m.group(2)))


def normalise_semantic(S):
    for r in S.get("scenes", []):
        r["t_start"], r["t_end"] = _fix_ts(r.get("t_start")), _fix_ts(r.get("t_end"))
    for b in S.get("summary", {}).get("beat_map", []):
        b["t"] = _fix_ts(b.get("t"))
    return S


def write_semantic(outdir, provider, S, R):
    S = normalise_semantic(S)
    jp, mp = semantic_paths(outdir, provider)
    jdump(S, jp)
    md = breakdown_md(S, R)
    with open(mp, "w", encoding="utf-8") as f:
        f.write(md)
    shutil.copyfile(jp, os.path.join(outdir, "semantic.json"))
    shutil.copyfile(mp, os.path.join(outdir, "BREAKDOWN.md"))


def semantic_claude_sheets(video):
    """No API call. If semantic.claude-sheets.json exists (written by Claude from local.json + sheets),
    validate it and render BREAKDOWN; otherwise write the request pack for Claude to answer."""
    outdir = out_dir_for(video)
    R = json.load(open(os.path.join(outdir, "local.json"), encoding="utf-8"))
    jp, mp = semantic_paths(outdir, "claude-sheets")
    if os.path.exists(jp):
        S = json.load(open(jp, encoding="utf-8"))
        miss = validate_semantic(S)
        if miss:
            print("INVALID semantic.claude-sheets.json, missing:", miss[:20]); return False
        write_semantic(outdir, "claude-sheets", S, R)
        print("rendered", rel(mp)); return True
    req = os.path.join(outdir, "semantic-request.md")
    with open(req, "w", encoding="utf-8") as f:
        f.write(SEM_PROMPT + "\n\n" + local_digest(R) + "\n\nLook at: " +
                ", ".join(R.get("visual", {}).get("sheets", []) + R.get("visual", {}).get("timeline_sheets", [])) +
                f"\n\nWrite semantic.claude-sheets.json (schema in tools/ref-analyze.py SEM_SCHEMA) with provider "
                f"'claude-sheets' and a 'provenance' map of measured/looked/inferred fields.\n")
    print("request pack written:", rel(req)); return False


GEMINI_MODELS = ["gemini-3.8-flash", "gemini-3.7-flash", "gemini-3.6-flash", "gemini-3.5-flash", "gemini-2.5-flash"]
# USD per 1M tokens, PAID tier (https://aistudio.google.com/docs/pricing, read 2026-12-09). Free tier = $0.
GEMINI_RATES = {"gemini-3.8-flash": (0.75, 0.75, 3.75), "gemini-3.7-flash": (0.75, 0.75, 3.75),
                "gemini-3.6-flash": (0.75, 0.75, 3.75), "gemini-3.5-flash": (0.75, 0.75, 3.75),
                "gemini-2.5-flash": (0.30, 1.00, 2.50)}   # (text/image/video in, audio in, out incl. thinking)
_exhausted = {}
USE_SCHEMA = [True]
_busy = {}


def gemini_gate():
    key = None
    if os.path.exists(ENV):
        for line in open(ENV, encoding="utf-8"):
            if line.strip().startswith("GEMINI_API_KEY="):
                key = line.split("=", 1)[1].strip().strip('"').strip("'")
    cj = os.path.join(REFS, "_consent.json")
    ok = False
    if os.path.exists(cj):
        try:
            ok = json.load(open(cj, encoding="utf-8")).get("gemini") is True
        except Exception:
            ok = False
    if not key:
        raise SystemExit("REFUSED: GEMINI_API_KEY missing from system/.env")
    if not ok:
        raise SystemExit('REFUSED: assets/references/_consent.json does not say {"gemini": true}')
    return key


def progress(msg):
    line = f"{datetime.datetime.now().isoformat(timespec='seconds')} {msg}"
    print(line, flush=True)
    with open(os.path.join(REFS, "_semantic-progress.log"), "a", encoding="utf-8") as f:
        f.write(line + "\n")


def gemini_cleanup():
    """Delete any proxy this tool uploaded that a killed run left behind (display_name refsem-proxy480)."""
    from google import genai
    client = genai.Client(api_key=gemini_gate())
    n = 0
    for f in client.files.list():
        if (getattr(f, "display_name", "") or "") == "refsem-proxy480":
            try:
                client.files.delete(name=f.name); n += 1
            except Exception:
                pass
    progress(f"cleanup: deleted {n} leftover uploaded proxies")


def semantic_gemini(video, force=False):
    from google import genai
    from google.genai import types
    vabs = os.path.abspath(video)
    if not vabs.startswith(os.path.abspath(REFS) + os.sep):
        raise SystemExit("REFUSED: gemini only sends files under assets/references")
    outdir = out_dir_for(video)
    jp, _ = semantic_paths(outdir, "gemini")
    if os.path.exists(jp) and not force:
        return "cached"
    lj = os.path.join(outdir, "local.json")
    if not os.path.exists(lj):
        return "no-local"
    R = json.load(open(lj, encoding="utf-8"))
    key = gemini_gate()
    client = genai.Client(api_key=key)
    tmpd = tempfile.mkdtemp(prefix="refsem-")
    proxy = os.path.join(tmpd, "proxy480.mp4")
    try:
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", vabs, "-vf",
                        "scale='if(gt(iw,ih),-2,480)':'if(gt(iw,ih),480,-2)'", "-c:v", "libx264", "-preset", "veryfast",
                        "-crf", "30", "-c:a", "aac", "-b:a", "64k", "-ac", "1", "-movflags", "+faststart", proxy], check=True)
        prompt = SEM_PROMPT + "\n\n" + local_digest(R)
        last_err = None
        if all(_exhausted.get(m, 0) > time.time() for m in GEMINI_MODELS):
            return "quota"
        order = sorted(GEMINI_MODELS, key=lambda m: (_busy.get(m, 0) > time.time(), GEMINI_MODELS.index(m)))
        for model in order:                      # a model that answered 503 twice drops to the back for 30 min
            if _exhausted.get(model, 0) > time.time():
                continue
            for attempt in range(6):
                up = None
                try:
                    up = client.files.upload(file=proxy, config={"mime_type": "video/mp4", "display_name": "refsem-proxy480"})
                    for _ in range(90):
                        f = client.files.get(name=up.name)
                        st = str(getattr(f.state, "name", f.state))
                        if st == "ACTIVE":
                            break
                        if st == "FAILED":
                            raise RuntimeError("file processing FAILED")
                        time.sleep(2)
                    t0 = time.time()
                    if USE_SCHEMA[0]:
                        cfg = types.GenerateContentConfig(response_mime_type="application/json",
                                                          response_json_schema=SEM_SCHEMA, temperature=0.2)
                        ptxt = prompt
                    else:
                        cfg = types.GenerateContentConfig(response_mime_type="application/json", temperature=0.2)
                        ptxt = prompt + "\n\nReturn JSON matching this JSON Schema exactly:\n" + json.dumps(SEM_SCHEMA)
                    resp = client.models.generate_content(model=model, contents=[f, ptxt], config=cfg)
                    S = json.loads(resp.text)
                    miss = validate_semantic(S)
                    if miss:
                        raise ValueError(f"schema gaps: {miss[:8]}")
                    um = resp.usage_metadata
                    pt = getattr(um, "prompt_token_count", 0) or 0
                    ot = (getattr(um, "candidates_token_count", 0) or 0) + (getattr(um, "thoughts_token_count", 0) or 0)
                    mods = {}
                    for d in getattr(um, "prompt_tokens_details", None) or []:
                        mods[str(getattr(d.modality, "name", d.modality))] = d.token_count
                    rin, rau, rout = GEMINI_RATES.get(model, GEMINI_RATES["gemini-2.5-flash"])
                    aud_t = mods.get("AUDIO", 0)
                    est = ((pt - aud_t) * rin + aud_t * rau + ot * rout) / 1e6
                    S.update({"provider": "gemini", "model": model, "created": datetime.datetime.now().isoformat(timespec="seconds"),
                              "provenance": {"looked+listened": ["scenes", "summary"], "measured (given in prompt)": ["shot times", "cut rate", "tempo", "sfx transient times", "caption band", "word timings"]}})
                    write_semantic(outdir, "gemini", S, R)
                    with open(os.path.join(REFS, "_analysis-costs.jsonl"), "a", encoding="utf-8") as fc:
                        fc.write(json.dumps({"t": S["created"], "video": rel(vabs), "model": model, "tier": "free",
                                             "prompt_tokens": pt, "output_tokens": ot, "by_modality": mods,
                                             "video_s": R["probe"]["duration_s"], "latency_s": round(time.time() - t0, 1),
                                             "est_paid_usd": round(est, 5), "actual_usd": 0.0}) + "\n")
                    progress(f"OK {rel(vabs)} model={model} in={pt} out={ot} est_paid=${est:.4f}")
                    return "ok"
                except Exception as e:
                    msg = f"{e!s}"
                    last_err = msg
                    if "429" in msg or "RESOURCE_EXHAUSTED" in msg:
                        if re.search(r"per ?day|PerDay|daily", msg, re.I):
                            _exhausted[model] = time.time() + 3600
                            progress(f"QUOTA-DAY {model}: switching model ({rel(vabs)})")
                            break
                        m = re.search(r"retry in ([0-9.]+)s|retryDelay['\": ]+([0-9.]+)s", msg)
                        wait = float(next(g for g in m.groups() if g)) + 2 if m else min(600, 30 * 2 ** attempt)
                        progress(f"429 {model}, waiting {wait:.0f}s ({rel(vabs)})")
                        time.sleep(wait)
                        continue
                    if re.search(r"schema", msg, re.I) and USE_SCHEMA[0] and re.search(r"400|INVALID", msg):
                        USE_SCHEMA[0] = False
                        progress(f"SCHEMA-REJECTED by {model}: retrying with the schema in the prompt")
                        continue
                    if re.search(r"404|not found|not supported|INVALID_ARGUMENT|400", msg, re.I) and attempt == 0:
                        progress(f"MODEL-ERR {model}: {msg[:160]} -> next model")
                        break
                    progress(f"ERR {model} attempt {attempt + 1}: {msg[:200]}")
                    if ("503" in msg or "UNAVAILABLE" in msg) and attempt >= 1:
                        _busy[model] = time.time() + 1800
                        progress(f"BUSY {model}: two 503s, trying the next model (demoted for 30 min)")
                        break
                    time.sleep(min(300, 20 * 2 ** attempt))
                finally:
                    if up is not None:
                        try:
                            client.files.delete(name=up.name)
                        except Exception:
                            pass
        progress(f"FAIL {rel(vabs)}: {str(last_err)[:200]}")
        return "failed"
    finally:
        shutil.rmtree(tmpd, ignore_errors=True)


# ----------------------------------------------------------------------------- report: status + library
def report():
    import numpy as np
    draft = {}
    dp = os.path.join(ROOT, "system", "AUDIT-2026-12-09", "references-index.draft.json")
    if os.path.exists(dp):
        for r in json.load(open(dp, encoding="utf-8"))["refs"]:
            draft[r["id"]] = r
    styles, style_fmts = {}, {}
    # accounts in instagram-harvest that the audit's style table names only by folder
    styles.update({"nasdaily": "NAS Daily (the creator's own reels)", "talthetraveler": "Tal POV walk-up (his own reels)"})
    style_fmts.update({"nasdaily": ["nas-explainer.md"], "talthetraveler": ["pov-walk-up.md", "pov-meta-glasses.md"]})
    am = os.path.join(ROOT, "system", "AUDIT-2026-12-09", "references.md")
    if os.path.exists(am):
        txt = open(am, encoding="utf-8").read()
        sec = txt.split("## 2.")[1].split("## 3.")[0]
        for line in sec.splitlines():
            if line.startswith("|") and not line.startswith("|---") and "Style / creator" not in line:
                cells = [c.strip() for c in line.strip("|").split("|")]
                if len(cells) >= 3:
                    fmts = re.findall(r"[a-z0-9\-]+\.md", cells[2])
                    for tok in re.findall(r"[A-Za-z0-9_./-]+", cells[1]):
                        tok = tok.rstrip(".").split("/")[-1]      # "instagram-harvest/mdmotivator" keys the account only
                        styles.setdefault(tok, cells[0])
                        style_fmts.setdefault(tok, fmts)
    rows, status_lines = [], []
    for ref in sorted(os.listdir(REFS)):
        d = os.path.join(REFS, ref)
        if not os.path.isdir(d) or ref.startswith("_"):
            continue
        vids = videos_under(d) if ref not in SKIP_DIRS else []
        ext_src = None
        sj = os.path.join(d, "analysis", "source.json")
        if not vids and os.path.exists(sj):              # video kept off the repo (ref-deep.py --external)
            try:
                ext_src = json.load(open(sj, encoding="utf-8"))["video"]
                vids = [ext_src] if os.path.exists(ext_src) else []
            except Exception:
                ext_src = None
        # prior analysis (everything except analysis/)
        prior_files = []
        for dp2, dn, fn in os.walk(d):
            dn[:] = [x for x in dn if x != "analysis"]
            prior_files += [os.path.join(dp2, f) for f in fn]
        names = [os.path.basename(p).lower() for p in prior_files]
        has_frames = any(n.endswith((".jpg", ".png")) for n in names)
        has_tr = any(("transcript" in n or n.startswith("words")) for n in names)
        has_nums = any(n.endswith(("stats.json", "shots.json", "cuts.txt", "bands.json", "audio.txt", ".scenes.txt", ".csv")) for n in names)
        DIMS = {"hook": r"\bhook", "script/lines": r"transcript|script|\bline", "voice delivery": r"voice|delivery|tone|vo\b",
                "sfx": r"\bsfx|sound effect|whoosh|riser", "music": r"music|song|beat\b|bpm", "b-roll": r"b-roll|broll|cutaway",
                "graphics/maps": r"graphic|\bmap|counter|lower third|title card", "transitions/camera": r"transition|zoom|whip|punch-in|pan\b",
                "captions": r"caption|subtitle", "pacing": r"cuts?/min|cuts per|shot length|pacing|wpm",
                "grade": r"grade|colour|color|lut|contrast", "ending": r"ending|\bend\b|outro|payoff|cta"}
        covered, deep = set(), False
        notes = [p for p in prior_files if p.lower().endswith((".md", ".txt")) and "transcript" not in p.lower()
                 and not os.path.basename(p).lower().startswith(("words", "cuts"))]
        for p in notes:
            try:
                t = open(p, encoding="utf-8", errors="ignore").read()
            except Exception:
                continue
            tl = t.lower()
            for k, rx in DIMS.items():
                if re.search(rx, tl):
                    covered.add(k)
            stamps = len(re.findall(r"\b\d{1,2}:\d{2}(?:\.\d)?\b|\b\d{1,3}\.\d ?s\b", t))
            if stamps >= 15 and sum(1 for k, rx in DIMS.items() if re.search(rx, tl)) >= 8:
                deep = True
        cat = draft.get(ref, {}).get("catalogue_status")
        kn = {k: v for k, v in (draft.get(ref, {}).get("key_numbers") or {}).items() if k != "source"}
        if deep:
            prior = "DEEP"
        elif has_nums or (cat == "MEASURED" and kn):
            prior = "MEASURED"
        elif has_frames or has_tr or notes or cat == "MEASURED":
            prior = "SHALLOW"
        else:
            prior = "NONE"
        never = [k for k in DIMS if k not in covered]
        # new analyses
        locs = sorted(glob.glob(os.path.join(d, "analysis", "**", "local.json"), recursive=True))
        Ls = []
        for lp in locs:
            try:
                Ls.append((lp, json.load(open(lp, encoding="utf-8"))))
            except Exception:
                pass
        sems = glob.glob(os.path.join(d, "analysis", "**", "semantic.*.json"), recursive=True)
        sem_prov = sorted({os.path.basename(s).split(".")[1] for s in sems})
        n_ok = sum(1 for _, r in Ls if r.get("status") == "ok")
        now = "DEEP" if sems else ("MEASURED" if n_ok else prior)
        lacks = []
        if vids and n_ok < len(vids):
            lacks.append(f"local layer {n_ok}/{len(vids)} videos")
        if vids and len({os.path.dirname(s) for s in sems}) < len(vids):
            lacks.append(f"semantic breakdown {len({os.path.dirname(s) for s in sems})}/{len(vids)}")
        if not vids:
            lacks.append("no video on disk: nothing can be re-measured")
        if prior in ("NONE", "SHALLOW") and not vids:
            lacks.append("never measured")
        if never:
            lacks.append("in local notes, never studied: " + ", ".join(never))
        status_lines.append((ref, prior, now, len(vids), n_ok, ",".join(sem_prov) or "-", "; ".join(lacks) or "-"))
        # library rows: ONE PER VIDEO (a bundle folder gives one row per member: retrieval needs that grain);
        # a folder with no video gives one folder row.
        byvid = {}
        for lp, r in Ls:
            byvid[os.path.normcase(os.path.abspath(os.path.join(ROOT, r.get("video", ""))))] = (lp, r)
        for v in (vids or [None]):
            lp, r = byvid.get(os.path.normcase(os.path.abspath(v)), (None, {})) if v else (None, {})
            ok = r.get("status") in ("ok", "partial")
            odir = os.path.dirname(lp) if lp else (os.path.join(d, "analysis") if ext_src else (out_dir_for(v) if v else None))
            sem = None
            if odir and os.path.exists(os.path.join(odir, "semantic.json")):
                try:
                    sem = json.load(open(os.path.join(odir, "semantic.json"), encoding="utf-8"))
                except Exception:
                    sem = None
            provs = sorted(os.path.basename(x).split(".")[1] for x in glob.glob(os.path.join(odir, "semantic.*.json"))) if odir else []
            creator = None
            if v:
                stem = os.path.splitext(v)[0]
                for ij in [stem + ".info.json", os.path.join(os.path.dirname(v), "info.json"),
                           os.path.join(os.path.dirname(v), os.path.basename(os.path.dirname(v)) + ".info.json")]:
                    if os.path.exists(ij):
                        try:
                            j = json.load(open(ij, encoding="utf-8"))
                            creator = j.get("uploader") or j.get("channel"); break
                        except Exception:
                            pass
            creator = creator or draft.get(ref, {}).get("creator")
            sub = os.path.relpath(os.path.dirname(v), d).replace(os.sep, "/") if (v and not ext_src) else ""
            deep = None
            if odir and os.path.exists(os.path.join(odir, "DEEP.json")):
                try:
                    deep = json.load(open(os.path.join(odir, "DEEP.json"), encoding="utf-8"))
                except Exception:
                    deep = None
            dn = (deep or {}).get("numbers", {})
            keys = [k for k in ([os.path.basename(os.path.splitext(v)[0])] if v else []) + sub.split("/") + [ref] if k and k != "."]
            m = r.get("audio", {}).get("music", {}) if ok else {}
            sp = r.get("speech", {}) if ok else {}
            cb = ((r.get("visual") or {}).get("text") or {}).get("caption_band") if ok else None
            rows.append({
                "id": ref if (not v or len(vids) == 1) else f"{ref}/{os.path.relpath(os.path.splitext(v)[0], d).replace(os.sep, '/')}",
                "folder": ref, "account_or_subfolder": None if sub in ("", ".") else sub,
                "creator": creator,
                "style": next((styles[k] for k in keys if k in styles), None),
                "formats": next((style_fmts[k] for k in keys if style_fmts.get(k)), None) or draft.get(ref, {}).get("format", []),
                "video": rel(v) if v else None,
                "duration_s": r.get("probe", {}).get("duration_s") if ok else None,
                "cuts_per_min": r.get("shots", {}).get("cuts_per_min") if ok else None,
                "median_shot_s": r.get("shots", {}).get("median_shot_s") if ok else None,
                "wps_while_talking": sp.get("wps_while_talking"), "wpm": sp.get("wpm_over_runtime"),
                "music": m.get("present") if ok else None,
                "tempo_bpm": m.get("tempo_bpm") if m.get("present") else None,
                "sfx_count": r.get("audio", {}).get("sfx_count") if ok else None,
                "caption_band_y": cb.get("y_center") if cb else None,
                "caption_changes_per_min": cb.get("changes_per_min") if cb else None,
                "language": (r.get("transcript") or {}).get("language") if ok else None,
                "hook_text": (sem or {}).get("summary", {}).get("hook_text") or sp.get("hook_first_3s"),
                "hook_type": dn.get("hook_type") or (sem or {}).get("summary", {}).get("hook_type"),
                "ending_type": dn.get("ending_type") or (sem or {}).get("summary", {}).get("ending_type"),
                "sfx_per_min": dn.get("sfx_per_min"), "music_changes": dn.get("music_changes"),
                "animation_count": dn.get("animation_count") if (deep or {}).get("semantic_provider") else None,
                "transition_mix": dn.get("transition_mix"),
                "deep_cut_level": (deep or {}).get("semantic_provider") or ("measured-only" if deep else None),
                "format_fit": (sem or {}).get("summary", {}).get("format_fit"),
                "what_to_steal": (sem or {}).get("summary", {}).get("what_to_steal", [])[:5],
                "status_before": prior,
                "status": "DEEP" if (provs or (deep or {}).get("semantic_provider")) else ("MEASURED" if ok else ("PENDING (local layer not run yet)" if v else prior)),
                "semantic_providers": provs,
                "catalogue_status": cat,
                "analysis": rel(odir) if odir and os.path.isdir(odir) else None,
            })
    jdump({"_note": "One row per reference VIDEO (bundle folders give one row per member; a folder without video gives "
                    "one folder row). Built by system/tools/ref-analyze.py --report from analysis/**/local.json and "
                    "semantic.json; style from AUDIT-2026-12-09 section 2, formats from its draft index (folder level). "
                    "Search it with: python tools/ref-search.py \"<words>\"",
           "built": datetime.datetime.now().isoformat(timespec="seconds"), "rows": len(rows), "refs": rows},
          os.path.join(REFS, "_library.json"))
    from collections import Counter
    cb, cn = Counter(x[1] for x in status_lines), Counter(x[2] for x in status_lines)
    L = ["# Reference analysis status", "",
         f"Built {datetime.datetime.now().isoformat(timespec='seconds')} by `system/tools/ref-analyze.py --report`.", "",
         "Classes: **NONE** nothing; **SHALLOW** frames, transcript or notes only; **MEASURED** numbers exist; "
         "**DEEP** a timestamped breakdown across the creative dimensions (hook, script, voice, SFX, music, B-roll, graphics, "
         "transitions, captions, pacing, grade, ending).", "",
         "BEFORE = what existed in the folder before this tool. Heuristic, text only: DEEP = one note with >=15 timestamps "
         "touching >=8 of the 12 dimensions; MEASURED = a numbers file (stats/shots/cuts/bands/audio) or a MEASURED catalogue "
         "row WITH a number in the 2026-12-09 audit; SHALLOW = frames, transcript or notes only (a catalogue 'MEASURED' with no "
         "number found lands here); NONE = nothing. 'never studied' lists the dimensions no note in the folder mentions "
         "(the format files may cover some of them; this column is about the folder). NOW = after the local layer and any "
         "semantic breakdowns.", "",
         f"Totals BEFORE: {dict(cb)}. NOW: {dict(cn)}.", "",
         "| reference | before | now | videos | local ok | semantic | what it still lacks |", "|---|---|---|---|---|---|---|"]
    for r in status_lines:
        L.append("| " + " | ".join(str(x) for x in r) + " |")
    with open(os.path.join(REFS, "_ANALYSIS-STATUS.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(L) + "\n")
    print("wrote _library.json and _ANALYSIS-STATUS.md:", dict(cb), "->", dict(cn))


# ----------------------------------------------------------------------------- main
def _worker(v):
    try:
        return analyse_local(v, FORCE)
    except Exception as e:
        return {"video": rel(v), "status": "failed", "errors": [f"{type(e).__name__}: {e!s:.200}"], "secs": 0}


FORCE = False


def _init(force, threads=4, align=False, wait_disk=False):
    global FORCE, THREADS, ALIGN, WAIT_DISK
    FORCE, THREADS, ALIGN, WAIT_DISK = force, threads, align, wait_disk
    low_priority()
    try:
        import torch
        torch.set_num_threads(THREADS)
    except Exception:
        pass


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("target", nargs="*")
    ap.add_argument("--layer", choices=["local", "semantic", "all"], default="local")
    ap.add_argument("--provider", choices=["gemini", "claude-sheets"], default="claude-sheets")
    ap.add_argument("--workers", type=int, default=1)
    ap.add_argument("--threads", type=int, default=4)
    ap.add_argument("--align", action="store_true", help="WhisperX alignment (needs ~1.5 GB more RAM)")
    ap.add_argument("--wait-disk", action="store_true", help="pause while free disk < 10 GB instead of quitting")
    ap.add_argument("--force", action="store_true")
    ap.add_argument("--report", action="store_true")
    ap.add_argument("--relabel", action="store_true", help="recompute motion labels from stored numbers")
    ap.add_argument("--order", choices=["short-first", "name"], default="short-first")
    ap.add_argument("--min-gap", type=float, default=12.0, help="gemini: seconds between requests")
    ap.add_argument("--follow", action="store_true", help="gemini: keep looping until the local layer has caught up")
    args = ap.parse_args()
    low_priority()
    if args.relabel:
        relabel_all(); return
    if args.report:
        report(); return
    vids = []
    for t in args.target or [REFS]:
        vids += videos_under(t)
    vids = list(dict.fromkeys(vids))
    if args.order == "short-first":
        def d(v):
            try:
                return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", v],
                                            capture_output=True, text=True).stdout.strip() or 0)
            except Exception:
                return 0
        vids.sort(key=d)
    print(f"{len(vids)} videos", flush=True)
    if args.layer in ("local", "all"):
        t0 = time.time()
        done = 0
        if args.workers <= 1:
            _init(args.force, args.threads, args.align, args.wait_disk)
            it = map(_worker, vids)
        else:
            import multiprocessing as mp
            pool = mp.Pool(args.workers, initializer=_init, initargs=(args.force, args.threads, args.align, args.wait_disk), maxtasksperchild=25)
            it = pool.imap_unordered(_worker, vids)
        for r in it:
            done += 1
            print(json.dumps({"n": done, "of": len(vids), "elapsed_min": round((time.time() - t0) / 60, 1), **r},
                             ensure_ascii=False), flush=True)
            if r.get("status") == "stopped-disk":
                print("STOP: free disk under", MIN_FREE_GB, "GB", flush=True)
                break
    if args.layer in ("semantic", "all"):
        if args.provider == "claude-sheets":
            for v in vids:
                semantic_claude_sheets(v)
        else:
            gemini_gate()
            last = 0.0
            fails = {}
            progress(f"START gemini over {len(vids)} videos (follow={args.follow})")
            try:
                gemini_cleanup()
            except Exception as e:
                progress(f"cleanup failed: {e!s:.120}")
            while True:
                pending = 0
                for k, v in enumerate(vids):
                    if fails.get(v, 0) >= 2:
                        continue
                    if os.path.exists(semantic_paths(out_dir_for(v), "gemini")[0]) and not args.force:
                        continue
                    lj = os.path.join(out_dir_for(v), "local.json")
                    try:
                        ok = json.load(open(lj, encoding="utf-8")).get("status") in ("ok", "partial")
                    except Exception:
                        ok = False
                    if not ok:
                        pending += 1          # local layer not done yet
                        continue
                    wait = args.min_gap - (time.time() - last)
                    if wait > 0:
                        time.sleep(wait)
                    if free_gb() < MIN_FREE_GB:
                        if not args.wait_disk:
                            progress("STOP: free disk under 10 GB"); return
                        progress(f"PAUSE: free disk {free_gb():.1f} GB < {MIN_FREE_GB} GB; waiting")
                        while free_gb() < MIN_FREE_GB:
                            time.sleep(120)
                        progress(f"RESUME: {free_gb():.1f} GB free")
                    last = time.time()
                    r = semantic_gemini(v, args.force)
                    while r == "quota":
                        until = min(_exhausted.values())
                        progress(f"QUOTA: every model is out of daily quota; sleeping until "
                                 f"{datetime.datetime.fromtimestamp(until).isoformat(timespec='minutes')}")
                        time.sleep(max(60, until - time.time() + 5))
                        r = semantic_gemini(v, args.force)
                    if r == "failed":
                        fails[v] = fails.get(v, 0) + 1
                    progress(f"[{k + 1}/{len(vids)}] {r} {rel(v)}")
                if not args.follow or pending == 0:
                    break
                progress(f"waiting for the local layer: {pending} videos without local.json; next pass in 5 min")
                time.sleep(300)
            done = sum(1 for v in vids if os.path.exists(semantic_paths(out_dir_for(v), "gemini")[0]))
            progress(f"END gemini: {done}/{len(vids)} have semantic.gemini.json; failed twice: {sum(1 for x in fails.values() if x >= 2)}")


if __name__ == "__main__":
    main()
