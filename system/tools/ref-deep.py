#!/usr/bin/env python
"""ref-deep.py - EXTREME-detail reference analysis: one row per CUT, plus sound / animation / script ledgers.

Tal, 2026-12-09: "I want the reference analysis to be extremely detailed, including every cut, sound effect,
animation, voiceover, script structure, transition and creative decision."

    python tools/ref-deep.py <ref-folder-or-video> ...            local + deep-local + semantic (auto provider)
    python tools/ref-deep.py --external <ref>=<video> [--public]   a ref whose video lives off C: (A:/...)
    python tools/ref-deep.py --queue                                everything, job refs first, resumable, quota-aware
    python tools/ref-deep.py --render <analysis-dir>                re-merge DEEP.json/DEEP.md (after a claude-sheets answer)
    python tools/ref-deep.py --status
    python tools/ref-deep.py <targets> --retransition                re-run only the transition rules (cheap)
    python tools/ref-deep.py <targets> --request                     (re)write deep-request.md for a claude-sheets answer
    python tools/ref-deep.py --queue --wait-others                   background: starts when no other job runs

Memory: ONE heavy job at a time (Demucs + Whisper ~1.5 GB each); three at once failed with mkl_malloc on 2026-12-09.
Accuracy (2026-12-09, see the run's report): transition rules agree with frame-checked labels on 174/202 cuts (86%);
Gemini 'seen' ~90-100% per row with labelled keyframes; flash-lite captions drift (re-read them), SFX confirmations by
Gemini tend to echo the instrument's label: treat sfx 'type' as a candidate unless a human listened.

Layers (each cached, each resumable; a killed run loses at most the video it was on):
  1. local.json        ref-analyze.py local layer (shots, motion, transcript, loudness, beats).        [measured]
  2. deep-local.json   THIS tool, no network:                                                         [measured]
       * per-frame 64 px features at full fps -> transition INTO every shot (hard / jump / flash / dip-to-black /
         dissolve / whip / glitch / light-leak?) by rules on luma, frame difference, blur and warmth;
       * word timing vs each cut -> audio edge (J-cut? / L-cut? / over a continuous line / in a pause / on a word);
       * Demucs stems again (in memory) -> every transient in no_vocals with features (centroid, flatness, decay,
         pre-ramp) -> heuristic SFX type (whoosh / swoosh / pop-click / ding / impact / riser / typing / camera /
         diegetic) and level vs the voice in dB;
       * music state per 0.25 s (same tonal rule as the local layer) -> events: in / out / stop / dip / swell /
         drop / silence, each with dB and the sentence under it;
       * voice per sentence: words/s, pauses, emphasis words = louder (>= +4 dB) or higher (>= +3 semitones, YIN
         F0) than THIS speaker's median word;
       * per shot: Haar face size on the keyframe -> CU/MCU/MS/WS hint; text boxes on the keyframe (no OCR).
  3. deep.<provider>.json  the semantic fill FOR THE MEASURED SHOT TIMES (one row per shot, validated):
       gemini (public refs only, consent file) gets the video + every number above and returns, per shot: shot type,
       what is seen, exact on-screen text, caption style, transition (confirmed or corrected), SFX heard, why the
       cut is there; plus the SFX/music ledgers it hears, the animation ledger, script beats, curiosity gaps, ending,
       and 5-10 evidence-backed creative decisions. claude-sheets = Claude answers the same request from the
       contact sheets (deep-request.md); used for private references and when Gemini quota is out.
  4. DEEP.json + DEEP.md   the merge, with provider + model recorded per field.
Instruments and their limits are listed in DEEP.md under "How measured". Heuristic labels are CANDIDATES.
"""
import argparse, datetime, glob, importlib.util, json, math, os, re, shutil, subprocess, sys, tempfile, time, traceback

HERE = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location("ref_analyze", os.path.join(HERE, "ref-analyze.py"))
ra = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(ra)
ROOT, REFS = ra.ROOT, ra.REFS
DEEP_LOCAL_VERSION = 1
DEEP_VERSION = 1
TRANS_RULES = "v3 2026-12-09 (snap +-4 frames; relative blur + max motion for whips; flash-whip; warm transient leaks; strict jump cut)"
PROMPT_VERSION = 2   # 2 = one labelled keyframe per shot + no identity guessing; answers below this are redone by --queue
LOG = os.path.join(REFS, "_deep-progress.log")
COSTS = os.path.join(REFS, "_analysis-costs.jsonl")
ts = ra.ts

# ----------------------------------------------------------------------------- external sources
EXT = {}          # normcase abs video -> ref folder name
EXT_PUBLIC = {}   # normcase abs video -> bool
EXT_PATH = {}     # normcase abs video -> the path as given (case kept)
_orig_ref_of, _orig_out_dir_for = ra.ref_of, ra.out_dir_for


def _k(v):
    return os.path.normcase(os.path.abspath(v))


def _ref_of(v):
    return EXT[_k(v)] if _k(v) in EXT else _orig_ref_of(v)


def _out_dir_for(v):
    return os.path.join(REFS, EXT[_k(v)], "analysis") if _k(v) in EXT else _orig_out_dir_for(v)


ra.ref_of, ra.out_dir_for = _ref_of, _out_dir_for
ref_of, out_dir_for = _ref_of, _out_dir_for


def register_external(ref, video, public, write=True):
    video = os.path.abspath(video)
    if not os.path.isdir(os.path.join(REFS, ref)):
        raise SystemExit(f"no such reference folder: assets/references/{ref}")
    if not os.path.exists(video):
        raise SystemExit(f"missing source video: {video}")
    EXT[_k(video)] = ref
    EXT_PUBLIC[_k(video)] = bool(public)
    EXT_PATH[_k(video)] = video
    if write:
        d = os.path.join(REFS, ref, "analysis")
        os.makedirs(d, exist_ok=True)
        ra.jdump({"video": video.replace("\\", "/"), "public": bool(public),
                  "note": "The reference's video is kept off the repo (C: is small). Analysed in place, never copied."},
                 os.path.join(d, "source.json"))


def load_externals():
    out = []
    for sj in glob.glob(os.path.join(REFS, "*", "analysis", "source.json")):
        try:
            j = json.load(open(sj, encoding="utf-8"))
            ref = os.path.basename(os.path.dirname(os.path.dirname(sj)))
            if os.path.exists(j["video"]):
                register_external(ref, j["video"], j.get("public", False), write=False)
                out.append(os.path.abspath(j["video"]))
        except Exception:
            pass
    return out


def is_public(video):
    """Gemini consent covers PUBLIC references only. Under assets/references: covered by _consent.json's scope,
    EXCEPT folders known to hold Tal's own unposted edits (tab-finished/tab-NN = outputs made from his footage).
    External sources: only when source.json says public (an IG/Frame.io-public reel with a URL)."""
    if _k(video) in EXT:
        return EXT_PUBLIC.get(_k(video), False)
    r = os.path.relpath(os.path.abspath(video), REFS).replace(os.sep, "/")
    if re.match(r"tab-finished/tab-\d+/", r):
        return False
    return True


def log(msg):
    line = f"{datetime.datetime.now().isoformat(timespec='seconds')} {msg}"
    print(line, flush=True)
    try:
        with open(LOG, "a", encoding="utf-8") as f:
            f.write(line + "\n")
    except Exception:
        pass


# ----------------------------------------------------------------------------- deep-local: video
def frame_features(video, fps):
    """Full-fps decode at 64 px: luma, saturation, warmth (R-B), blur (Laplacian var), diff to previous frame,
    and a 16x28 grey thumbnail for framing similarity."""
    import numpy as np, cv2
    W, H = 64, 114
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", video, "-an", "-sn", "-fps_mode", "passthrough",
                          "-vf", f"scale={W}:{H}:flags=area", "-f", "rawvideo", "-pix_fmt", "bgr24", "-"],
                         stdout=subprocess.PIPE, bufsize=W * H * 3 * 16)
    fs = W * H * 3
    lu, sa, wa, bl, df, th = [], [], [], [], [], []
    prev = None
    while True:
        b = p.stdout.read(fs)
        if not b or len(b) < fs:
            break
        f = np.frombuffer(b, np.uint8).reshape(H, W, 3)
        g = cv2.cvtColor(f, cv2.COLOR_BGR2GRAY)
        hsv = cv2.cvtColor(f, cv2.COLOR_BGR2HSV)
        lu.append(float(g.mean()))
        sa.append(float(hsv[..., 1].mean()))
        wa.append(float(f[..., 2].astype(np.int16).mean() - f[..., 0].astype(np.int16).mean()))
        bl.append(float(cv2.Laplacian(g, cv2.CV_32F).var()))
        df.append(float(np.abs(g.astype(np.int16) - prev.astype(np.int16)).mean()) if prev is not None else 0.0)
        th.append(cv2.resize(g, (16, 28), interpolation=cv2.INTER_AREA).astype(np.float32))
        prev = g
    p.stdout.close(); p.wait()
    return {"luma": np.array(lu), "sat": np.array(sa), "warm": np.array(wa), "blur": np.array(bl),
            "diff": np.array(df), "thumb": th}


def _corr(a, b):
    import numpy as np
    a = a - a.mean(); b = b - b.mean()
    d = math.sqrt(float((a * a).sum() * (b * b).sum())) + 1e-6
    return float((a * b).sum() / d)


def classify_transition(F, f, prev_row, row):
    """Rules on the frames around cut frame f. Returns (label, evidence dict)."""
    import numpy as np
    n = len(F["luma"])
    if f <= 2 or f >= n - 2:
        return "start", {}
    # snap to the real cut frame: the biggest frame difference within +-4 frames of the detector's frame. On VFR .mov
    # files the detector's frame numbers drift 1-2 frames from ffmpeg's sequential decode by the end (tab-01/tab-04,
    # measured 2026-12-09); without the snap f-1 and f were both inside one shot and every cut read as a 'jump cut'.
    lo3, hi3 = max(2, f - 4), min(n - 3, f + 4)
    f = lo3 + int(np.argmax(F["diff"][lo3:hi3 + 1]))
    lo, hi = max(1, f - 6), min(n - 1, f + 6)
    d = F["diff"]
    base_idx = list(range(max(1, f - 16), max(1, f - 7))) + list(range(min(n - 1, f + 8), min(n - 1, f + 17)))
    base = float(np.median(d[base_idx])) if base_idx else 1.0
    win = d[lo:hi + 1]
    pk = int(np.argmax(win)) + lo
    peak = float(d[pk])
    rest = (float(win.sum()) - peak) / max(1, len(win) - 1)
    sharp = peak / (rest + 1.0)
    L = F["luma"]
    pre_l, post_l = float(L[max(0, f - 9)]), float(L[min(n - 1, f + 9)])
    wl = L[max(0, f - 4):min(n, f + 5)]
    ev = {"diff_peak": round(peak, 1), "sharpness": round(sharp, 2), "base": round(base, 1),
          "luma_min": round(float(wl.min()), 0), "luma_max": round(float(wl.max()), 0)}
    B = F["blur"]
    bmed = float(np.median(B[max(0, f - 40):min(n, f + 40)])) + 1e-6
    # blur relative to the SAME shot a little further from the cut (a dark or plain frame is 'blurry' all the time),
    # and only counts when the blurred frames also MOVE (frame difference well above the baseline)
    pre_ref = float(np.median(B[max(0, f - 24):max(1, f - 8)])) + 1e-6
    post_ref = float(np.median(B[min(n - 1, f + 8):min(n, f + 24)])) + 1e-6
    pk_pre = max(range(max(1, f - 5), f), key=lambda k: -B[k]) if f > 1 else f
    pk_post = min(range(f + 1, min(n, f + 6)), key=lambda k: B[k]) if f + 1 < n else f
    pre_r, post_r = float(B[pk_pre]) / pre_ref, float(B[pk_post]) / post_ref
    ev["blur_pre"], ev["blur_post"] = round(pre_r, 2), round(post_r, 2)
    mv_pre = float(np.max(d[max(1, f - 3):f])) if f > 1 else 0.0          # a 2-frame whip moves in only 2 frames:
    mv_post = float(np.max(d[f + 1:min(n, f + 4)])) if f + 1 < n else 0.0    # max, not mean (tab-03, 2026-12-09)
    blurry = (pre_r < 0.4 and mv_pre > max(2.5 * base, 6)) or (post_r < 0.4 and mv_post > max(2.5 * base, 6))
    if wl.max() - max(pre_l, post_l) > 40 or (wl.max() > 225 and max(pre_l, post_l) < 200):
        if blurry and int((L[max(0, f - 6):min(n, f + 9)] > 215).sum()) <= 2:
            return "whip with a bright frame (flash-whip)", ev
        W_ = F["warm"]
        burn = int((L[max(0, f - 6):min(n, f + 9)] > 215).sum())
        warm_up = float(W_[max(0, f - 6):min(n, f + 9)].max()) - float(np.median(W_[max(0, f - 16):max(1, f - 8)]))
        ev["white_frames"] = burn
        return ("flash / light-leak burn" if burn >= 3 and warm_up > 8 else ("flash (white burn)" if burn >= 3 else "flash")), ev
    if wl.min() < 20 and pre_l > 40 and post_l > 40:
        return "dip-to-black", ev
    big = [k for k in range(max(1, f - 4), min(n, f + 5)) if d[k] > max(3 * base, 12)]
    if pre_r < 0.4 and mv_pre > max(2.5 * base, 6):
        return "whip / motion-blur pan (out of the previous shot)", ev
    if post_r < 0.4 and mv_post > max(2.5 * base, 6):
        return "whip-in? (motion-blurred entry)", ev
    if len(big) >= 3 and sharp < 3.5:
        # alternating jumps = flicker/glitch; a monotonic run = dissolve or whip
        signs = np.sign(np.diff(L[big[0] - 1:big[-1] + 1]))
        flips = int((np.diff(signs) != 0).sum()) if len(signs) > 1 else 0
        if flips >= 2 and len(big) >= 3:
            return "glitch/flicker", ev
    W = F["warm"]
    wpre = float(np.median(W[max(0, f - 14):max(1, f - 6)]))
    wpost = float(np.median(W[min(n - 1, f + 10):min(n, f + 22)]))
    wpk = float(W[max(0, f - 5):min(n, f + 6)].max())
    if wpk - wpre > 25 and wpk - wpost > 15 and float(wl.max()) - max(pre_l, post_l) > 10:   # warm AND transient
        return "light-leak?", ev
    if (prev_row and prev_row["motion"]["label"] == "whip") or row["motion"]["label"] == "whip":
        return "whip (optical-flow label)", ev
    if sharp < 2.0 and len([k for k in range(lo, hi + 1) if d[k] > 2 * base + 2]) >= 4:
        return "dissolve", ev
    c = _corr(F["thumb"][f - 1], F["thumb"][f])
    ev["framing_corr"] = round(c, 2)
    dl = abs(float(L[f]) - float(L[f - 1]))
    ds = abs(float(F["sat"][f]) - float(F["sat"][f - 1]))
    if c > 0.8 and dl < 10 and ds < 12:          # same framing AND same exposure/colour = same setup
        return "jump cut (same framing)", ev
    return "hard cut", ev


# ----------------------------------------------------------------------------- deep-local: audio
STOP = set("the a an and or but so of to in on at for with from by is are was were be been am it its it's this that these those "
           "i you he she we they me him her us them my your his our their i'm you're we're they're there here as if then than "
           "just do does did not no yes".split())


def sentences_of(words):
    out, cur = [], []
    for k, w in enumerate(words):
        if cur and (w["s"] - cur[-1]["e"] >= 0.7):
            out.append(cur); cur = []
        cur.append(w)
        if re.search(r"[.?!]$", w["w"]):
            out.append(cur); cur = []
    if cur:
        out.append(cur)
    return out


def audio_deep(video, R):
    import numpy as np, librosa
    from scipy.signal import resample_poly, medfilt
    a = ra.load_audio(video)
    if a is None or a.shape[1] < 44100 * 0.5:
        return None
    sr = 44100
    try:
        voc, mus = ra.separate(a)
        stems = "demucs htdemucs (in memory)"
    except Exception as e:
        voc, mus, stems = a, np.zeros_like(a), f"demucs FAILED ({e!s:.80}): vocals = mix"
    words = [w for w in (R.get("transcript") or {}).get("words", []) if (R.get("speech") or {}).get("n_words")]
    dur = R["probe"]["duration_s"]
    m22 = librosa.to_mono(resample_poly(mus, 1, 2, axis=-1).astype(np.float32))
    v22 = librosa.to_mono(resample_poly(voc, 1, 2, axis=-1).astype(np.float32))
    x22 = librosa.to_mono(resample_poly(a, 1, 2, axis=-1).astype(np.float32))
    HOP = 256
    rms = lambda y: 20 * np.log10(librosa.feature.rms(y=y, frame_length=1024, hop_length=HOP)[0] + 1e-9)
    Em, Ev, Ex = rms(m22), rms(v22), rms(x22)
    et = np.arange(len(Em)) * HOP / 22050.0
    cent = librosa.feature.spectral_centroid(y=m22, sr=22050, n_fft=1024, hop_length=HOP)[0]
    flatm = librosa.feature.spectral_flatness(y=m22, n_fft=1024, hop_length=HOP)[0]

    def span(arr, t0, t1):
        k0, k1 = int(t0 * 22050 / HOP), max(int(t0 * 22050 / HOP) + 1, int(t1 * 22050 / HOP))
        return arr[max(0, k0):max(1, min(len(arr), k1))]
    # ---- voice: per-word energy + pitch
    voice = {"sentences": [], "speaker": {}}
    if words:
        v16 = resample_poly(voc.mean(axis=0), 160, 441).astype(np.float32)
        f0 = librosa.yin(v16, fmin=70, fmax=420, sr=16000, frame_length=1024, hop_length=160)
        e16 = 20 * np.log10(librosa.feature.rms(y=v16, frame_length=1024, hop_length=160)[0] + 1e-9)
        n = min(len(f0), len(e16))
        f0, e16 = f0[:n], e16[:n]
        gate = float(np.percentile(e16, 70)) - 18
        wv = []
        for w in words:
            k0, k1 = int(w["s"] * 100), max(int(w["s"] * 100) + 1, int(w["e"] * 100))
            es = e16[k0:k1]; fs = f0[k0:k1]
            en = float(es.mean()) if len(es) else -90.0
            voiced = fs[(es > gate) & (fs > 72) & (fs < 410)] if len(es) else []
            fz = float(np.median(voiced)) if len(voiced) >= 3 else None
            wv.append((en, fz))
        med_e = float(np.median([e for e, _ in wv]))
        fvals = [f for _, f in wv if f]
        med_f = float(np.median(fvals)) if fvals else None
        voice["speaker"] = {"median_word_db": round(med_e, 1), "median_f0_hz": round(med_f, 1) if med_f else None,
                            "rule": "emphasis = (dB vs this speaker's median word)/robust-sd + (semitones vs median F0)/robust-sd >= 1.8, at least +1.5 dB, not a function word"}
        des = np.array([e - med_e for e, _ in wv])
        sts_all = np.array([12 * math.log2(f / med_f) for _, f in wv if f and med_f]) if med_f else np.array([])
        sd_e = max(2.0, float(np.median(np.abs(des))) * 1.4826)
        sd_s = max(1.5, float(np.median(np.abs(sts_all))) * 1.4826) if len(sts_all) else 99
        for w, (en, fz) in zip(words, wv):
            w2 = {"de": round(en - med_e, 1), "st": round(12 * math.log2(fz / med_f), 1) if (fz and med_f) else None}
            core = re.sub(r"[^\w]", "", w["w"]).lower()
            z = w2["de"] / sd_e + ((w2["st"] or 0) / sd_s if w2["st"] is not None else 0)
            w2["z"] = round(z, 2)
            w2["emph"] = len(core) >= 3 and core not in STOP and z >= 1.8 and w2["de"] >= 1.5
            w["_v"] = w2
        for snt in sentences_of(words):
            t0, t1 = snt[0]["s"], snt[-1]["e"]
            gaps = [{"after": a["w"], "at": round(a["e"], 2), "len": round(b["s"] - a["e"], 2)}
                    for a, b in zip(snt, snt[1:]) if b["s"] - a["e"] >= 0.25]
            em = [{"w": w["w"], "t": w["s"], "db": w["_v"]["de"], "st": w["_v"]["st"]} for w in snt if w["_v"]["emph"]]
            em.sort(key=lambda x: -next(w["_v"]["z"] for w in snt if w["s"] == x["t"]))
            sts = [w["_v"]["st"] for w in snt if w["_v"]["st"] is not None]
            voice["sentences"].append({
                "t_in": round(t0, 2), "t_out": round(t1, 2), "text": " ".join(w["w"] for w in snt),
                "wps": round(len(snt) / max(0.3, t1 - t0), 2), "pauses": gaps,
                "emphasis": em[:3], "pitch_vs_median_st": round(float(np.median(sts)), 1) if sts else None,
                "level_vs_median_db": round(float(np.median([w["_v"]["de"] for w in snt])), 1)})
        vmed_rms = float(np.median(np.concatenate([span(Ev, w["s"], w["e"]) for w in words])))
    else:
        vmed_rms = float(np.percentile(Ev, 90)) if len(Ev) else -30.0
    voice["voice_rms_median_dbfs"] = round(vmed_rms, 1)
    # ---- music state per 0.25 s
    hop = 0.25
    tt = np.arange(0, dur, hop)
    _, Lm = ra.momentary(mus, sr, hop=hop)
    _, Lx = ra.momentary(a, sr, hop=hop)
    Lm, Lx = Lm[:len(tt)], Lx[:len(tt)]
    tt = tt[:len(Lm)]
    ft = np.arange(len(flatm)) * HOP / 22050.0
    fl = np.array([float(np.median(flatm[(ft >= t - 0.2) & (ft < t + 0.2)])) if ((ft >= t - 0.2) & (ft < t + 0.2)).any() else 1.0 for t in tt])
    on = (Lm > -42) & (fl < 0.06)
    on_s = medfilt(on.astype(float), 5) > 0.5
    Ls = medfilt(Lm, 5)
    vlufs = (R.get("audio") or {}).get("voice_median_lufs_during_speech")
    sents = voice["sentences"]

    def line_at(t):
        for s in sents:
            if s["t_in"] - 0.1 <= t <= s["t_out"] + 0.1:
                return s["text"][:90]
        nxt = [s for s in sents if 0 < s["t_in"] - t <= 1.5]
        return ("(next) " + nxt[0]["text"][:80]) if nxt else None
    ev = []
    K = len(tt)
    state = bool(on_s[:4].mean() >= 0.5) if K else False
    if state:
        ev.append({"t": 0.0, "kind": "in (from first frame)", "db": round(float(Ls[min(K - 1, 2)]), 1)})
    k = 1
    while k < K:
        t = float(tt[k])
        hold = on_s[k:k + 4]
        if len(hold) >= 4 and bool(hold.all()) != state and (hold == hold[0]).all():   # debounced: new state held >= 1 s
            state = bool(hold[0])
            if state:
                ev.append({"t": round(t, 2), "kind": "in", "db": round(float(Ls[min(K - 1, k + 2)]), 1)})
            else:
                fall = float(Lm[max(0, k - 2)] - Lm[min(K - 1, k + 1)])
                ev.append({"t": round(t, 2), "kind": "stop (hard)" if fall >= 15 else "out (fade)", "db": round(-fall, 1)})
        if on_s[k - 1] and Lx[k] < -45 and k + 1 < K and Lx[k + 1] < -45:
            ev.append({"t": round(t, 2), "kind": "silence", "db": round(float(Lx[k] - Lx[k - 1]), 1)})
            while k < K and Lx[k] < -45:
                k += 1
            continue
        if on_s[k] and k >= 8:
            ref = float(np.median(Ls[k - 8:k]))
            if Ls[k] - ref <= -6 and on_s[max(0, k - 8):k].all():
                j = k
                while j < min(K, k + 24) and Ls[j] < ref - 3:
                    j += 1
                if j < min(K, k + 24):
                    ev.append({"t": round(t, 2), "kind": "dip", "db": round(float(Ls[k:j].min() - ref), 1),
                               "until": round(float(tt[j]), 2)})
                    k = j + 1
                    continue
            if Ls[k] - ref >= 6 and on_s[k:k + 4].all() and k + 4 <= K:
                kind = "drop" if Lm[k] - Lm[k - 2] >= 8 else "swell"
                ev.append({"t": round(t, 2), "kind": kind, "db": round(float(Ls[k] - ref), 1)})
                k += 4
                continue
        k += 1
    ded = []
    for e in ev:
        if ded and e["t"] - ded[-1]["t"] < 0.75 and e["kind"] == ded[-1]["kind"]:
            continue
        e["vs_voice_db"] = round(e.get("db", 0) - vlufs, 1) if (vlufs is not None and e["kind"].startswith("in")) else None
        e["line"] = line_at(e["t"])
        ded.append(e)
    music = {"hop_s": hop, "on": [bool(x) for x in on_s], "level_lufs": [round(float(x), 1) for x in Ls],
             "events": ded, "voice_median_lufs": vlufs,
             "rule": "on = no_vocals > -42 LUFS AND flatness < 0.06, 5-frame median; dip/swell = >=6 dB vs the 2 s before "
                     "(dip recovers within 6 s); drop = +8 dB within 0.5 s; stop = falls >=15 dB within 0.75 s; silence = mix < -45 LUFS"}
    # ---- SFX candidates (all transients in no_vocals, typed)
    beats = ((R.get("audio") or {}).get("music") or {}).get("beats") or []
    mpres = ((R.get("audio") or {}).get("music") or {}).get("present")
    cuts = [r["start"] for r in R.get("shot_list", [])[1:]]
    oenv = librosa.onset.onset_strength(y=m22, sr=22050, hop_length=HOP)
    ons = librosa.onset.onset_detect(onset_envelope=oenv, sr=22050, hop_length=HOP, units="time", delta=0.2)
    sfx = []
    for o in ons:
        kk = int(o * 22050 / HOP)
        if kk < 6 or kk >= len(Em) - 4:
            continue
        before = float(Em[max(0, kk - 15):kk - 2].mean())
        pk = kk + int(np.argmax(Em[kk:kk + 8]))
        peak = float(Em[pk])
        jump = peak - before
        near_cut = min((abs(o - c) for c in cuts), default=99)
        if peak < -50 or jump < (6 if near_cut <= 0.12 else 8):
            continue
        on_beat = bool(beats) and mpres and min(abs(o - b) for b in beats) <= 0.06
        if on_beat and not (near_cut <= 0.12 and jump >= 10):
            continue
        j = pk
        while j < len(Em) - 1 and Em[j] > peak - 12 and (j - pk) * HOP / 22050 < 1.5:
            j += 1
        decay = (j - pk) * HOP / 22050
        c = float(np.median(cent[kk:kk + 6]))
        fz = float(np.median(flatm[kk:kk + 6]))
        r0 = float(np.median(Em[max(0, kk - int(1.2 * 22050 / HOP)):max(1, kk - int(0.8 * 22050 / HOP))]))
        ramp = peak - r0
        steps = np.diff(Em[max(0, kk - int(0.8 * 22050 / HOP)):kk + 1:4])
        mono = float((steps >= -0.5).mean()) if len(steps) else 0.0
        sfx.append({"t": round(float(o), 2), "jump_db": round(jump, 1), "peak_dbfs": round(peak, 1),
                    "vs_voice_db": round(peak - vmed_rms, 1), "centroid_hz": int(c), "flatness": round(fz, 3),
                    "decay_s": round(decay, 2), "ramp_db": round(ramp, 1), "ramp_monotone": round(mono, 2),
                    "on_cut": near_cut <= 0.12, "on_beat": bool(on_beat)})
    for s in sfx:
        c, fz, dcy = s["centroid_hz"], s["flatness"], s["decay_s"]
        if s["ramp_db"] >= 9 and s["ramp_monotone"] >= 0.7:
            t = "riser"
        elif c < 500 and dcy >= 0.15:
            t = "impact"
        elif fz < 0.02 and 800 < c < 7000 and dcy >= 0.25:
            t = "ding"
        elif fz > 0.08 and c > 2500:
            t = "whoosh" if dcy >= 0.28 else "swoosh"
        elif dcy < 0.12 and c >= 500:
            t = "pop/click"
        else:
            t = "diegetic/other"
        s["type"] = t
    for i, s in enumerate(sfx):   # clusters: typing (>=4 clicks in 1.5 s), camera (2 clicks 50-250 ms, bright)
        if s["type"] != "pop/click":
            continue
        grp = [x for x in sfx if x["type"] in ("pop/click", "typing") and 0 <= x["t"] - s["t"] <= 1.5]
        if len(grp) >= 4:
            for x in grp:
                x["type"] = "typing"
        elif i + 1 < len(sfx) and sfx[i + 1]["type"] == "pop/click" and 0.05 <= sfx[i + 1]["t"] - s["t"] <= 0.25 and s["centroid_hz"] > 3000:
            s["type"] = sfx[i + 1]["type"] = "camera"
    # a transient that repeats at a fixed period (>= 3 in a row, +-60 ms) is part of the music loop, not a designed SFX
    for typ in {x["type"] for x in sfx}:
        same = [x for x in sfx if x["type"] == typ]
        for a_, b_ in zip(same, same[1:]):
            P = b_["t"] - a_["t"]
            if P < 0.8:
                continue
            run = [a_, b_]
            nxt = b_["t"] + P
            for c_ in same:
                if abs(c_["t"] - nxt) <= 0.06 or any(abs(c_["t"] - (nxt + j * P)) <= 0.06 for j in (1, 2)):
                    run.append(c_); nxt = c_["t"] + P
            if len(run) >= 3:
                for x in run:
                    x["periodic_s"] = round(P, 2)
    for x in sfx:
        if x.get("periodic_s") and not x["on_cut"]:
            x["type"] = "music-loop? (" + x["type"] + f", every {x['periodic_s']} s)"
    # risers that end ON a cut without an onset firing
    for c in cuts:
        k1 = int(c * 22050 / HOP)
        k0 = k1 - int(1.2 * 22050 / HOP)
        if k0 < 0 or k1 >= len(Em):
            continue
        seg = Em[k0:k1 + 1]
        rise = float(seg[-6:].mean() - seg[:6].mean())
        mono = float((np.diff(seg[::4]) >= -0.5).mean())
        if rise >= 9 and mono >= 0.75 and float(np.median(flatm[k0:k1])) > 0.05 and not any(abs(s["t"] - c) < 0.3 and s["type"] == "riser" for s in sfx):
            sfx.append({"t": round(c, 2), "t_start": round(c - 1.2, 2), "type": "riser", "jump_db": round(rise, 1),
                        "peak_dbfs": round(float(seg.max()), 1), "vs_voice_db": round(float(seg.max()) - vmed_rms, 1),
                        "centroid_hz": int(np.median(cent[k0:k1])), "flatness": round(float(np.median(flatm[k0:k1])), 3),
                        "decay_s": None, "ramp_db": round(rise, 1), "ramp_monotone": round(mono, 2), "on_cut": True, "on_beat": False})
    # band-limited rises AT CUTS: soft-attack whooshes and sub hits under a loud music bed rarely fire a broadband onset
    # (NVIDIA ref: 0 onsets, but the >3 kHz band rose +12 dB at reveal cuts; measured by hand on 2026-12-05)
    from scipy.signal import butter, sosfilt
    hp = sosfilt(butter(4, 3000, "highpass", fs=22050, output="sos"), m22)
    lp = sosfilt(butter(4, 150, "lowpass", fs=22050, output="sos"), m22)
    Eh, El = rms(hp.astype(np.float32)), rms(lp.astype(np.float32))
    fr = lambda t: int(t * 22050 / HOP)
    for c in cuts + [e["t"] for e in ev if e["kind"] == "drop"]:
        a0, a1 = fr(c - 0.35), fr(c + 0.25)
        if a0 < 0 or a1 >= len(Eh) - 1 or any(abs(x["t"] - c) <= 0.3 for x in sfx):
            continue
        refi = list(range(max(0, fr(c - 2.0)), max(0, fr(c - 0.6)))) + list(range(min(len(Eh) - 1, fr(c + 0.6)), min(len(Eh) - 1, fr(c + 2.0))))
        if len(refi) < 10:
            continue
        kh = a0 + int(np.argmax(Eh[a0:a1]))
        rise_h = float(Eh[kh] - np.median(Eh[refi]))
        rise_l = float(El[a0:a1].max() - np.median(El[refi]))
        if rise_h < 9 and rise_l < 10:
            continue
        ramp = float(Eh[kh] - Eh[max(0, kh - fr(0.5))])
        typ = ("impact (sub hit at cut)" if rise_l >= 10 and rise_h < 9 else
               "riser? (high-band ramp into cut)" if ramp >= 9 and kh - a0 > fr(0.2) else "whoosh? (high-band rise at cut)")
        sfx.append({"t": round(kh * HOP / 22050, 2), "type": typ, "jump_db": round(max(rise_h, rise_l), 1),
                    "high_band_rise_db": round(rise_h, 1), "low_band_rise_db": round(rise_l, 1),
                    "peak_dbfs": round(float(Em[kh]), 1), "vs_voice_db": round(float(Em[kh]) - vmed_rms, 1),
                    "centroid_hz": int(cent[kh]), "flatness": round(float(flatm[kh]), 3), "decay_s": None, "ramp_db": round(ramp, 1),
                    "ramp_monotone": None, "on_cut": any(abs(kh * HOP / 22050 - x) <= 0.12 for x in cuts), "on_beat": False,
                    "detector": "band rise at cut (>3 kHz +9 dB or <150 Hz +10 dB vs the 2 s around)"})
    sfx.sort(key=lambda s: s["t"])
    wd = words

    def word_near(t):
        best = min(wd, key=lambda w: abs(w["s"] - t)) if wd else None
        return best["w"] if best and abs(best["s"] - t) <= 0.35 else None
    for s in sfx:
        s["word"] = word_near(s["t"])
        s["near_cut_s"] = round(min((c - s["t"] for c in cuts), key=abs), 2) if cuts else None
    del a, voc, mus, m22, v22, x22
    import gc; gc.collect()
    return {"stems": stems, "voice": voice, "music": music, "sfx": sfx,
            "sfx_rule": "onsets in no_vocals (librosa delta 0.2), >= 8 dB jump (6 dB on a cut), peak > -50 dBFS, "
                        "dropped when within 60 ms of a beat (unless on a cut and >= 10 dB). TYPE is a rule on centroid/"
                        "flatness/decay/pre-ramp: a CANDIDATE label.",
            "words_v": [{"w": w["w"], "s": w["s"], **(w.get("_v") or {})} for w in words]}


# ----------------------------------------------------------------------------- deep-local driver
def audio_edge(t, words, sents):
    if not words:
        return "no speech"
    for w in words:
        if w["s"] < t - 0.08 and w["e"] > t + 0.08:
            return f"mid-word ('{w['w']}')"
    for s in sents:
        if s["t_in"] < t < s["t_out"]:
            if s["t_in"] >= t - 0.8 and s["t_in"] <= t - 0.1:
                prevs = [x for x in sents if x["t_out"] <= s["t_in"]]
                gap = s["t_in"] - prevs[-1]["t_out"] if prevs else 9
                if gap >= 0.3:
                    return f"J-cut? (line starts {t - s['t_in']:.2f} s before picture)"
            if s["t_out"] <= t + 0.8 and s["t_out"] >= t + 0.1:
                nxt = [x for x in sents if x["t_in"] >= s["t_out"]]
                gap = nxt[0]["t_in"] - s["t_out"] if nxt else 9
                if gap >= 0.3:
                    return f"L-cut? (line ends {s['t_out'] - t:.2f} s after picture)"
            on = [w for w in words if abs(w["s"] - t) <= 0.1]
            return f"over line, on word '{on[0]['w']}'" if on else "over a continuous line"
    prev = [w for w in words if w["e"] <= t]
    nxt = [w for w in words if w["s"] >= t]
    if prev and nxt:
        return f"in pause ({nxt[0]['s'] - prev[-1]['e']:.2f} s gap)"
    return "before first word" if nxt else "after last word"


def face_detector():
    """Largest face height in px on a BGR image, or None when no detector is available. OpenCV 5 here has no
    Haar cascades; YuNet (cv2.FaceDetectorYN) is used when its ONNX model is found."""
    import cv2
    if hasattr(cv2, "CascadeClassifier"):
        c = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
        return lambda im: max((h for (_, _, _, h) in c.detectMultiScale(cv2.cvtColor(im, cv2.COLOR_BGR2GRAY), 1.1, 5, minSize=(16, 16))), default=0)
    for m in [os.path.join(ROOT, "system", "models", "face_detection_yunet_2023mar.onnx"), os.environ.get("YUNET_ONNX", ""),
              "A:/tools/repos/ghost-editor/library/models/face_detection_yunet_2023mar.onnx",
              "A:/CLAUDE WORK/repos/AI-Content-Studio/assets/models/face_detection_yunet_2023mar.onnx"]:
        if m and os.path.exists(m):
            def det(im, m=m):
                d = cv2.FaceDetectorYN.create(m, "", (im.shape[1], im.shape[0]), 0.7)
                _, f = d.detect(im)
                return max((float(r[3]) for r in (f if f is not None else [])), default=0)
            return det
    return None


def deep_local(video, force=False):
    import numpy as np, cv2
    outdir = out_dir_for(video)
    lj = os.path.join(outdir, "local.json")
    dj = os.path.join(outdir, "deep-local.json")
    R = json.load(open(lj, encoding="utf-8"))
    if R.get("duplicate_of"):
        src = os.path.join(ROOT, R["duplicate_of"])
        return {"status": "duplicate", "of": R["duplicate_of"]}
    if not force and os.path.exists(dj):
        try:
            D = json.load(open(dj, encoding="utf-8"))
            if D.get("sha1") == R.get("sha1") and D.get("version") == DEEP_LOCAL_VERSION and D.get("status") == "ok":
                return {"status": "cached"}
        except Exception:
            pass
    ra.low_priority()
    t0 = time.time()
    fps = R["probe"]["fps"] or 30.0
    rows = R.get("shot_list", [])
    errors = []
    try:
        F = frame_features(video, fps)
    except Exception as e:
        F = None; errors.append(f"frames: {e!s:.200}")
    try:
        A = audio_deep(video, R) if R["probe"].get("audio_channels") else None
    except Exception as e:
        A = None; errors.append(f"audio: {type(e).__name__}: {e!s:.200} {traceback.format_exc()[-300:]}")
    words = (R.get("transcript") or {}).get("words", []) if (R.get("speech") or {}).get("n_words") else []
    sents = (A or {}).get("voice", {}).get("sentences", []) if A else []
    face = face_detector()
    beats = ((R.get("audio") or {}).get("music") or {}).get("beats") or []
    mpres = ((R.get("audio") or {}).get("music") or {}).get("present")
    shots = []
    for k, r in enumerate(rows):
        t_in, t_out = r["start"], r["end"]
        sh = {"i": r["i"], "t_in": t_in, "t_out": t_out, "dur": r["len"], "camera": r["motion"]["label"]}
        # transition into this shot
        if k == 0:
            sh["transition"] = "start"
        elif F is not None:
            f = int(round(t_in * fps))
            lab, evd = classify_transition(F, min(f, len(F["luma"]) - 3), rows[k - 1], r)
            sh["transition"], sh["transition_evidence"] = lab, evd
        # keyframe: face size + text boxes
        kp = os.path.join(outdir, r.get("keyframe") or "")
        if r.get("keyframe") and os.path.exists(kp):
            im = cv2.imread(kp)
            g = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY)
            H, W = g.shape
            if face is not None:
                fh = face(im) / H
                sh["face_h"] = round(fh, 3)
                sh["shot_type_hint"] = ("CU" if fh >= 0.22 else "MCU" if fh >= 0.12 else "MS" if fh >= 0.06 else
                                        "WS" if fh > 0 else "no face (WS/insert/graphic?)")
            bx, _ = ra.text_boxes(g)
            cap = [b for b in bx if 0.45 <= (b[1] + b[3] / 2) / H <= 0.92]
            top = [b for b in bx if (b[1] + b[3] / 2) / H < 0.3]
            sh["text_boxes"] = {"n": len(bx), "caption_zone": len(cap), "top_zone": len(top),
                                "cover": round(sum(w * h for (_, _, w, h) in bx) / float(W * H), 3),
                                "caption_y": round(float(np.median([(b[1] + b[3] / 2) / H for b in cap])), 2) if cap else None}
        # words over the shot
        ws = [w for w in words if t_in - 0.05 <= w["s"] < t_out - 0.05]
        sh["words"] = " ".join(w["w"] for w in ws)
        sh["wps"] = round(len(ws) / max(0.2, r["len"]), 2)
        if k > 0:
            sh["audio_edge"] = audio_edge(t_in, words, sents)
        # why-cut evidence
        why = []
        if k > 0:
            on_w = [w for w in words if abs(w["s"] - t_in) <= 0.1]
            if on_w:
                why.append(f"word onset '{on_w[0]['w']}' ({on_w[0]['s'] - t_in:+.2f} s)")
                if A:
                    wv = next((x for x in A["words_v"] if x["s"] == on_w[0]["s"]), None)
                    if wv and wv.get("emph"):
                        why.append("on an EMPHASISED word")
            if any(abs(s["t_out"] - t_in) <= 0.5 and s["t_out"] <= t_in + 0.05 for s in sents):
                why.append("sentence just ended")
            if beats and mpres:
                db = min(abs(b - t_in) for b in beats)
                if db <= 2.0 / fps:
                    why.append(f"on beat ({db * 1000:.0f} ms)")
            if A and any(abs(s["t"] - t_in) <= 0.12 for s in A["sfx"]):
                why.append("SFX hit")
            pr = shots[-1] if shots else None
            if pr and "text_boxes" in sh and "text_boxes" in pr and sh["text_boxes"]["cover"] - pr["text_boxes"]["cover"] > 0.03:
                why.append("graphic/text appears (reveal?)")
            if not ws and (k + 1 < len(rows)):
                why.append("no speech in shot (reaction/B-roll beat?)")
        sh["why_evidence"] = why
        # SFX within +-0.3 s of the cut, and inside the shot
        if A:
            sh["sfx_at_cut"] = [{"t": s["t"], "type": s["type"], "vs_voice_db": s["vs_voice_db"]}
                                for s in A["sfx"] if abs(s["t"] - t_in) <= 0.3]
            sh["sfx_in_shot"] = [{"t": s["t"], "type": s["type"], "vs_voice_db": s["vs_voice_db"]}
                                 for s in A["sfx"] if t_in + 0.3 < s["t"] < t_out - 0.3]
            m = A["music"]
            k0, k1 = int(t_in / m["hop_s"]), max(int(t_in / m["hop_s"]) + 1, int(t_out / m["hop_s"]))
            on = m["on"][k0:k1]; lv = m["level_lufs"][k0:k1]
            share = sum(on) / max(1, len(on))
            lev = float(np.median(lv)) if lv else None
            st = {"state": "on" if share >= 0.5 else ("partly" if share > 0.15 else "off"),
                  "level_lufs": round(lev, 1) if lev is not None else None,
                  "vs_voice_db": round(lev - m["voice_median_lufs"], 1) if (lev is not None and m["voice_median_lufs"] is not None and share > 0.15) else None}
            if shots and shots[-1].get("music", {}).get("level_lufs") is not None and lev is not None:
                st["delta_db"] = round(lev - shots[-1]["music"]["level_lufs"], 1)
            sh["music"] = st
        shots.append(sh)
    mix = {}
    for s in shots[1:]:
        mix[s.get("transition", "?")] = mix.get(s.get("transition", "?"), 0) + 1
    D = {"version": DEEP_LOCAL_VERSION, "sha1": R.get("sha1"), "video": R["video"], "created": datetime.datetime.now().isoformat(timespec="seconds"),
         "status": "ok" if not errors else "partial", "errors": errors, "shots": shots, "transition_mix": mix,
         "transition_rules": TRANS_RULES,
         "audio": {k: v for k, v in (A or {}).items() if k != "words_v"}, "words_v": (A or {}).get("words_v", []),
         "seconds": round(time.time() - t0, 1)}
    ra.jdump(D, dj)
    return {"status": D["status"], "secs": D["seconds"], "errors": errors}


def retransition(video):
    """Re-run only the transition rules (64 px decode, no audio, ~10-30 s) and re-merge. For rule changes."""
    outdir = out_dir_for(video)
    dj = os.path.join(outdir, "deep-local.json")
    if not os.path.exists(dj):
        return "no deep-local"
    R = json.load(open(os.path.join(outdir, "local.json"), encoding="utf-8"))
    D = json.load(open(dj, encoding="utf-8"))
    fps = R["probe"]["fps"] or 30.0
    F = frame_features(video, fps)
    rows = R["shot_list"]
    mix = {}
    for k, sh in enumerate(D["shots"]):
        if k == 0:
            continue
        f = int(round(sh["t_in"] * fps))
        lab, evd = classify_transition(F, min(f, len(F["luma"]) - 3), rows[k - 1], rows[k])
        sh["transition"], sh["transition_evidence"] = lab, evd
        mix[lab] = mix.get(lab, 0) + 1
    D["transition_mix"] = mix
    D["transition_rules"] = TRANS_RULES
    ra.jdump(D, dj)
    merge(outdir)
    return mix


# ----------------------------------------------------------------------------- semantic fill (per measured cut)
DEEP_SCHEMA = {
    "type": "object",
    "properties": {
        "cuts": {"type": "array", "items": {"type": "object", "properties": {
            "i": {"type": "integer"},
            "shot_type": {"type": "string", "description": "ECU/CU/MCU/MS/WS/EWS/insert/screen/graphic/split/archival"},
            "seen": {"type": "string", "description": "what is in frame, <= 14 words"},
            "on_screen_text": {"type": "string", "description": "EXACT visible text other than the running caption; '' if none"},
            "caption": {"type": "string", "description": "the burned-in caption text visible in this shot, exact; '' if none"},
            "caption_style": {"type": "string", "description": "font look, case, colour, outline/box, position, animation, key-word colour; 'same' if unchanged from previous shot"},
            "transition_in": {"type": "string", "description": "hard cut/jump cut/whip/zoom punch/flash/glitch/dissolve/light leak/match cut/wipe/mask reveal; confirm or correct the measured guess"},
            "sfx_heard": {"type": "string", "description": "effects you HEAR within 0.3 s of the cut or inside the shot, with type; '' if none"},
            "why_cut": {"type": "string", "description": "why the cut is HERE: on a word / beat / reaction / reveal / sentence end / SFX / new idea; cite the evidence"}},
            "required": ["i", "shot_type", "seen", "on_screen_text", "caption", "caption_style", "transition_in", "sfx_heard", "why_cut"]}},
        "sfx_ledger": {"type": "array", "items": {"type": "object", "properties": {
            "t": {"type": "number"}, "candidate": {"type": "integer", "description": "index k of the measured candidate, -1 if new"},
            "type": {"type": "string", "description": "whoosh/swoosh/pop/riser/impact/ding/typing/camera/glitch/record-scratch/diegetic/music-hit/not-an-sfx"},
            "punctuates": {"type": "string"}}, "required": ["t", "candidate", "type", "punctuates"]}},
        "music_notes": {"type": "array", "items": {"type": "object", "properties": {
            "t": {"type": "number"}, "change": {"type": "string"}, "note": {"type": "string"}}, "required": ["t", "change", "note"]}},
        "music_description": {"type": "string"},
        "voice": {"type": "object", "properties": {"who": {"type": "string"}, "human_or_synthetic": {"type": "string"},
                                                   "delivery": {"type": "string"}}, "required": ["who", "human_or_synthetic", "delivery"]},
        "animations": {"type": "array", "items": {"type": "object", "properties": {
            "t_in": {"type": "number"}, "t_out": {"type": "number"},
            "kind": {"type": "string", "description": "map/counter/title/lower-third/kinetic-text/photo-pop/screen-recording/3d/chart/sticker-emoji/arrow-circle/zoom-frame/logo/split-screen/other"},
            "what": {"type": "string"}, "entry": {"type": "string"}, "exit": {"type": "string"},
            "tied_to": {"type": "string", "description": "the word/line/beat it is synced to and the offset"}},
            "required": ["t_in", "t_out", "kind", "what", "entry", "exit", "tied_to"]}},
        "script": {"type": "object", "properties": {
            "hook_type": {"type": "string"}, "hook_text": {"type": "string"},
            "beats": {"type": "array", "items": {"type": "object", "properties": {
                "t_in": {"type": "number"}, "t_out": {"type": "number"},
                "beat": {"type": "string", "description": "hook/setup/turn/proof/payoff/CTA/outro"}, "summary": {"type": "string"}},
                "required": ["t_in", "t_out", "beat", "summary"]}},
            "curiosity_gaps": {"type": "array", "items": {"type": "object", "properties": {
                "opened_t": {"type": "number"}, "question": {"type": "string"}, "closed_t": {"type": "number", "description": "-1 if never closed"},
                "how_closed": {"type": "string"}}, "required": ["opened_t", "question", "closed_t", "how_closed"]}},
            "ending_type": {"type": "string"}, "ending_device": {"type": "string"}, "cta": {"type": "string"}},
            "required": ["hook_type", "hook_text", "beats", "curiosity_gaps", "ending_type", "ending_device", "cta"]},
        "decisions": {"type": "array", "items": {"type": "object", "properties": {
            "t": {"type": "number"}, "did": {"type": "string"}, "because": {"type": "string"}, "evidence": {"type": "string"}},
            "required": ["t", "did", "because", "evidence"]}},
        "confidence_notes": {"type": "string"}},
    "required": ["cuts", "sfx_ledger", "music_notes", "music_description", "voice", "animations", "script", "decisions", "confidence_notes"],
}

DEEP_PROMPT = """You are a senior short-form editor writing an EXTREME-detail breakdown of a REFERENCE video so another editor
can reproduce its craft (never its content). Watch AND listen to the whole video.

The video has already been MEASURED by instruments. The shot list below is FIXED: return exactly ONE row in "cuts" for
EVERY shot index i listed (same i, same order). Do not merge, split or skip shots. If a measured shot is not a real cut
(a flash, a zoom or a whip fired the detector), still return its row and say so in transition_in (e.g. "not a cut: zoom
continues"). All times are SECONDS from the start (numbers, not mm:ss), inside 0..DURATION.

After the video come the MIDDLE FRAMES of the measured shots, each labelled "SHOT #i (t_in-t_out s)" (or, for very long
lists, contact sheets with "#i start duration" burned in). Row i MUST describe ITS labelled frame: a 0.1-0.3 s shot is
often a white flash or light-leak frame, so say exactly that and do not borrow the next shot's picture. "seen"
describes the shot at its midpoint.
NEVER guess who a person is. Name someone only if the name is spoken or written on screen; otherwise "host",
"guest", "woman in red", etc.

Per row:
- shot_type: ECU/CU/MCU/MS/WS/EWS/insert/screen (screen recording)/graphic (full-frame design)/split/archival.
- seen: what is in frame, <= 14 words, concrete (who, where, action).
- on_screen_text: EXACT text visible other than the running caption (titles, labels, numbers, map names, UI). Quote it.
- caption: the burned-in caption words visible in that shot, exactly as written (case kept). '' if none.
- caption_style: font look, case, colour, outline/shadow/box, position, entry animation, key-word colour. 'same' if
  identical to the previous row.
- transition_in: confirm or correct the measured guess (hard cut, jump cut, whip, zoom punch-in, flash, glitch,
  dissolve, light leak, match cut, wipe, mask reveal...). Add the audio side if relevant (J-cut / L-cut).
- sfx_heard: effects you HEAR at the cut (+-0.3 s) or inside the shot, typed (whoosh, swoosh, pop, riser, impact, ding,
  typing, camera shutter, glitch, record scratch, diegetic). '' if none.
- why_cut: WHY the cut is exactly there (on a word, a beat, a reaction, a reveal, sentence end, an SFX, new idea) and
  cite the measured evidence given for that shot.

Ledgers:
- sfx_ledger: go through the numbered SFX CANDIDATES; for each one you can hear as a designed effect return
  {t, candidate:k, type, punctuates}; type "not-an-sfx" (music hit / speech / ambience) for candidates that are not
  effects; add effects the instruments missed with candidate -1.
- music_notes: confirm/describe each measured music event and add any you hear (in, out, dip, swell, drop, silence,
  genre change), with what line it sits under. music_description: genre, mood, arc.
- voice: who speaks, human or synthetic (how sure), delivery (pace, energy, where it rises/falls, emphasis style).
- animations: EVERY graphic/motion element (map, counter, title, lower-third, kinetic text, photo pop, screen recording,
  3D, chart, sticker/emoji, arrow/circle, zoom frame, logo, split screen) with t_in/t_out, entry and exit style
  (pop, slide, scale-up, typewriter, wipe, cut, fade...), and the word or beat it is tied to (with offset).
- script: beats covering the whole video (hook/setup/turn/proof/payoff/CTA/outro) with times; hook_type; every
  curiosity gap opened (question the viewer now has), where it closes (closed_t, -1 if never) and how; ending_type and
  the ending device; the CTA ('' if none).
- decisions: 5 to 10 explicit "they did X at t because Y" statements, each citing MEASURED evidence from below
  (a dB value, a cut time, a word timing, a cut rate) plus what you saw/heard.
- confidence_notes: what you could not perceive reliably, and where you disagree with a measurement.
"""


def sfx_short(lst):
    return ", ".join(f"{x['t']}:{x['type']}" for x in lst) or "-"


def measured_digest(R, D, max_words=1400):
    sh = R.get("shots", {})
    A = D.get("audio") or {}
    L = [f"DURATION {R['probe']['duration_s']} s, {R['probe']['width']}x{R['probe']['height']}, {R['probe']['fps']} fps; "
         f"{len(D['shots'])} shots, {sh.get('cuts_per_min')} cuts/min (PySceneDetect).",
         "SHOT LIST (i | t_in-t_out | dur | camera motion (optical flow) | measured transition guess | audio edge | "
         "face-size hint | words over the shot | evidence | sfx near cut | music):"]
    for s in D["shots"]:
        mu = s.get("music") or {}
        L.append(f"{s['i']} | {s['t_in']:.2f}-{s['t_out']:.2f} (mid {(s['t_in'] + s['t_out']) / 2:.2f}) | {s['dur']:.2f} | {s['camera']} | {s.get('transition')} | "
                 f"{s.get('audio_edge', '-')} | {s.get('shot_type_hint', '?')} | \"{s.get('words', '')[:160]}\" | "
                 f"{'; '.join(s.get('why_evidence', [])) or '-'} | "
                 f"{sfx_short(s.get('sfx_at_cut', []))} | "
                 f"music {mu.get('state', '?')} {mu.get('vs_voice_db') if mu.get('vs_voice_db') is not None else ''}dB-vs-voice")
    if A.get("sfx"):
        L.append("SFX CANDIDATES (k | t | heuristic type | dB vs voice | centroid Hz | on cut):")
        for k, s in enumerate(A["sfx"][:120]):
            L.append(f"{k} | {s['t']} | {s['type']} | {s['vs_voice_db']:+.0f} | {s['centroid_hz']} | {'cut' if s['on_cut'] else ''}")
    if A.get("music"):
        m = (R.get("audio") or {}).get("music", {})
        L.append(f"MUSIC: present={m.get('present')}, tempo {m.get('tempo_bpm')} bpm, cuts on beat {m.get('cuts_on_beat_pct')}% "
                 f"(chance {m.get('cuts_on_beat_chance_pct')}%), music under voice {(R.get('audio') or {}).get('music_under_voice_db')} dB")
        L.append("MUSIC EVENTS (measured): " + "; ".join(f"{e['t']} {e['kind']} {e.get('db')}dB" for e in A["music"]["events"][:60]))
    v = A.get("voice") or {}
    if v.get("sentences"):
        L.append("SENTENCES (t_in-t_out | words/s | emphasis words: dB/semitones vs speaker median):")
        for s in v["sentences"]:
            L.append(f"{s['t_in']}-{s['t_out']} | {s['wps']} | " + ", ".join(f"{e['w']}({e['db']:+.0f}dB,{e['st'] if e['st'] is not None else '?'}st)" for e in s["emphasis"])
                     + f" | {s['text'][:200]}")
    ws = (R.get("transcript") or {}).get("words", [])[:max_words]
    if ws and (R.get("speech") or {}).get("n_words"):
        L.append(f"WORDS (start:word), language {R['transcript']['language']}: " + " ".join(f"{w['s']:.2f}:{w['w']}" for w in ws))
    return "\n".join(L)


def validate_deep(S, D, dur):
    err = []
    for k in DEEP_SCHEMA["required"]:
        if k not in S:
            err.append(f"missing {k}")
    want = [s["i"] for s in D["shots"]]
    got = [c.get("i") for c in S.get("cuts", [])]
    if sorted(set(got)) != sorted(want):
        miss = sorted(set(want) - set(got)); extra = sorted(set(got) - set(want))
        err.append(f"cuts rows must be exactly i={want[0]}..{want[-1]} ({len(want)} rows); missing {miss[:20]} extra {extra[:20]}")
    if len(got) != len(set(got)):
        err.append("duplicate i in cuts")
    bad = []
    for x in S.get("animations", []) + S.get("sfx_ledger", []) + S.get("decisions", []) + S.get("music_notes", []):
        for k in ("t", "t_in", "t_out"):
            if k in x and isinstance(x[k], (int, float)) and not (-0.5 <= x[k] <= dur + 1):
                bad.append(x[k])
    for b in (S.get("script") or {}).get("beats", []):
        for k in ("t_in", "t_out"):
            if not isinstance(b.get(k), (int, float)) or not (-0.5 <= b[k] <= dur + 1):
                bad.append(b.get(k))
    if bad:
        err.append(f"times outside 0..{dur}: {bad[:10]}")
    nd = len(S.get("decisions", []))
    if nd < 5:
        err.append(f"decisions must be 5-10 (got {nd})")
    return err


GEMINI_DEEP_MODELS = ["gemini-3.8-flash", "gemini-3.7-flash", "gemini-3.6-flash", "gemini-3.5-flash", "gemini-3-flash-preview",
                      "gemini-3.5-flash-lite", "gemini-3.1-flash-lite", "gemini-2.5-flash-lite"]
RATES = {"lite": (0.10, 0.30, 0.40), "flash": (0.75, 0.75, 3.75)}   # est. paid $/1M (in, audio in, out); free tier = $0
_exh, _busy, _dead = {}, {}, set()
REDO_OLD = [False]   # --queue sets it: older-prompt answers are redone (the old answer is kept until the new one lands)


def next_pt_midnight():
    """Gemini per-day quotas reset at midnight Pacific. Approximate PT as UTC-8 (UTC-7 in summer: 1 h early is harmless)."""
    now = datetime.datetime.utcnow()
    pt = now - datetime.timedelta(hours=8)
    nxt = (pt + datetime.timedelta(days=1)).replace(hour=0, minute=5, second=0, microsecond=0)
    return time.time() + (nxt - pt).total_seconds()


def gemini_deep(video, force=False):
    from google import genai
    from google.genai import types
    outdir = out_dir_for(video)
    jp = os.path.join(outdir, "deep.gemini.json")
    if os.path.exists(jp) and not force:
        try:
            old_v = json.load(open(jp, encoding="utf-8")).get("prompt_version", 1)
        except Exception:
            old_v = 0
        if old_v >= PROMPT_VERSION or not REDO_OLD[0]:
            return "cached"
    if not is_public(video):
        return "private"
    R = json.load(open(os.path.join(outdir, "local.json"), encoding="utf-8"))
    D = json.load(open(os.path.join(outdir, "deep-local.json"), encoding="utf-8"))
    dur = R["probe"]["duration_s"]
    live = [m for m in GEMINI_DEEP_MODELS if m not in _dead and _exh.get(m, 0) < time.time()]
    if not live:
        return "quota"
    key = ra.gemini_gate()
    client = genai.Client(api_key=key, http_options=types.HttpOptions(timeout=900_000))   # ms; a hung call must not stall the queue
    tmpd = tempfile.mkdtemp(prefix="refdeep-")
    proxy = os.path.join(tmpd, "proxy.mp4")
    try:
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", os.path.abspath(video), "-vf",
                        "scale='if(gt(iw,ih),-2,540)':'if(gt(iw,ih),540,-2)'", "-c:v", "libx264", "-preset", "veryfast",
                        "-crf", "28", "-c:a", "aac", "-b:a", "64k", "-ac", "1", "-movflags", "+faststart", proxy], check=True)
        fps_s = 4 if dur <= 45 else (2 if dur <= 100 else 1)
        res = types.MediaResolution.MEDIA_RESOLUTION_MEDIUM
        base_prompt = DEEP_PROMPT.replace("DURATION", str(dur)) + "\n\n" + measured_digest(R, D)
        order = sorted(live, key=lambda m: (_busy.get(m, 0) > time.time(), GEMINI_DEEP_MODELS.index(m)))
        last = None
        for model in order:
            if _exh.get(model, 0) > time.time() or model in _dead:
                continue
            prompt = base_prompt
            json_retry = 0
            for attempt in range(6):
                up = None
                try:
                    up = client.files.upload(file=proxy, config={"mime_type": "video/mp4", "display_name": "refdeep-proxy"})
                    for _ in range(90):
                        f = client.files.get(name=up.name)
                        st = str(getattr(f.state, "name", f.state))
                        if st == "ACTIVE":
                            break
                        if st == "FAILED":
                            raise RuntimeError("file processing FAILED")
                        time.sleep(2)
                    part = types.Part(file_data=types.FileData(file_uri=f.uri, mime_type="video/mp4"),
                                      video_metadata=types.VideoMetadata(fps=fps_s))
                    sheet_parts = []
                    kf = [(sh_, os.path.join(outdir, r_.get("keyframe") or "")) for sh_, r_ in zip(D["shots"], R.get("shot_list", []))]
                    if len(kf) <= 160 and all(os.path.exists(p_) for _, p_ in kf):
                        # one labelled keyframe per measured shot: anchors each row to ITS shot (sheets alone let short
                        # flash frames shift the descriptions by one, seen on the Fabian ref 2026-12-09)
                        for sh_, p_ in kf:
                            sheet_parts.append(types.Part.from_text(text=f"SHOT #{sh_['i']} ({sh_['t_in']:.2f}-{sh_['t_out']:.2f} s), middle frame:"))
                            sheet_parts.append(types.Part.from_bytes(data=open(p_, "rb").read(), mime_type="image/jpeg"))
                    else:
                        for sp_ in (R.get("visual") or {}).get("sheets", [])[:8]:
                            spath = os.path.join(outdir, sp_)
                            if os.path.exists(spath):
                                sheet_parts.append(types.Part.from_bytes(data=open(spath, "rb").read(), mime_type="image/jpeg"))
                    cfg = types.GenerateContentConfig(response_mime_type="application/json", response_json_schema=DEEP_SCHEMA,
                                                      temperature=0.2, media_resolution=res, max_output_tokens=60000)
                    t0 = time.time()
                    log(f"CALL {model} {R['video']} ({len(D['shots'])} shots, fps {fps_s})")
                    resp = client.models.generate_content(model=model, contents=[part] + sheet_parts + [prompt], config=cfg)
                    um = resp.usage_metadata
                    pt = getattr(um, "prompt_token_count", 0) or 0
                    ot = (getattr(um, "candidates_token_count", 0) or 0) + (getattr(um, "thoughts_token_count", 0) or 0)
                    mods = {str(getattr(d.modality, "name", d.modality)): d.token_count for d in (getattr(um, "prompt_tokens_details", None) or [])}
                    rin, rau, rout = RATES["lite" if "lite" in model else "flash"]
                    est = ((pt - mods.get("AUDIO", 0)) * rin + mods.get("AUDIO", 0) * rau + ot * rout) / 1e6
                    with open(COSTS, "a", encoding="utf-8") as fc:
                        fc.write(json.dumps({"t": datetime.datetime.now().isoformat(timespec="seconds"), "layer": "deep",
                                             "video": R["video"], "model": model, "tier": "free", "prompt_tokens": pt,
                                             "output_tokens": ot, "by_modality": mods, "video_s": dur, "fps": fps_s,
                                             "media_resolution": "medium", "latency_s": round(time.time() - t0, 1),
                                             "est_paid_usd": round(est, 5), "actual_usd": 0.0}) + "\n")
                    try:
                        S = json.loads(resp.text)
                        errs = validate_deep(S, D, dur)
                    except Exception as e:
                        S, errs = None, [f"bad JSON: {e!s:.120}"]
                    if errs:
                        if json_retry == 0:
                            json_retry = 1
                            log(f"INVALID {model} {R['video']}: {errs[:3]} -> one retry")
                            prompt = base_prompt + "\n\nYOUR PREVIOUS ANSWER WAS REJECTED: " + "; ".join(errs[:6]) + \
                                ". Return the complete JSON again, fixing exactly these problems."
                            continue
                        if S and S.get("cuts") and len({c.get('i') for c in S['cuts']} & {s['i'] for s in D['shots']}) >= 0.8 * len(D["shots"]):
                            S["_validation"] = {"accepted_with_gaps": errs}
                            log(f"ACCEPTED-WITH-GAPS {model} {R['video']}: {errs[:2]}")
                        else:
                            raise ValueError("invalid twice: " + "; ".join(errs[:3]))
                    S["_candidates_t"] = [x["t"] for x in (D.get("audio") or {}).get("sfx", [])[:120]]
                    S["prompt_version"] = PROMPT_VERSION
                    S.update({"provider": "gemini", "model": model, "created": datetime.datetime.now().isoformat(timespec="seconds"),
                              "fps_sampled": fps_s, "media_resolution": "medium", "prompt_tokens": pt, "output_tokens": ot,
                              "est_paid_usd": round(est, 5)})
                    ra.jdump(S, jp)
                    log(f"OK {R['video']} model={model} in={pt} out={ot} est_paid=${est:.4f}")
                    return "ok"
                except Exception as e:
                    msg = f"{e!s}"
                    last = msg
                    if "429" in msg or "RESOURCE_EXHAUSTED" in msg:
                        if re.search(r"per ?day|PerDay|daily", msg, re.I):
                            _exh[model] = next_pt_midnight()
                            log(f"QUOTA-DAY {model} until {datetime.datetime.fromtimestamp(_exh[model]).isoformat(timespec='minutes')}")
                            break
                        m = re.search(r"retry in ([0-9.]+)s|retryDelay['\": ]+([0-9.]+)s", msg)
                        wait = float(next(g for g in m.groups() if g)) + 2 if m else min(600, 30 * 2 ** attempt)
                        log(f"429 {model}, waiting {wait:.0f}s")
                        time.sleep(wait)
                        continue
                    if re.search(r"404|NOT_FOUND|no longer available|not supported", msg, re.I):
                        _dead.add(model)
                        log(f"MODEL-GONE {model}: {msg[:120]}")
                        break
                    if ("503" in msg or "UNAVAILABLE" in msg or "500" in msg) and attempt >= 1:
                        _busy[model] = time.time() + 1800
                        log(f"BUSY {model}: next model")
                        break
                    if "invalid twice" in msg:
                        log(f"INVALID-TWICE {model} {R['video']}: {msg[:200]}")
                        break
                    log(f"ERR {model} attempt {attempt + 1}: {msg[:200]}")
                    time.sleep(min(300, 20 * 2 ** attempt))
                finally:
                    if up is not None:
                        try:
                            client.files.delete(name=up.name)
                        except Exception:
                            pass
        if all(_exh.get(m, 0) > time.time() or m in _dead for m in GEMINI_DEEP_MODELS):
            return "quota"
        log(f"FAIL {R['video']}: {str(last)[:200]}")
        return "failed"
    finally:
        shutil.rmtree(tmpd, ignore_errors=True)


def claude_request(video):
    outdir = out_dir_for(video)
    R = json.load(open(os.path.join(outdir, "local.json"), encoding="utf-8"))
    D = json.load(open(os.path.join(outdir, "deep-local.json"), encoding="utf-8"))
    p = os.path.join(outdir, "deep-request.md")
    v = R.get("visual", {})
    with open(p, "w", encoding="utf-8") as f:
        f.write("# Deep request (claude-sheets)\n\nAnswer in `deep.claude-sheets.json` with the JSON schema `DEEP_SCHEMA` in "
                "system/tools/ref-deep.py, then run `python tools/ref-deep.py --render " + ra.rel(outdir) + "`.\n"
                "You cannot hear the video: SFX/music fields must say 'measured only' where you rely on the numbers.\n"
                "Look at: keyframes/shotNNN.jpg (one per shot), " + ", ".join(v.get("sheets", []) + v.get("timeline_sheets", [])) +
                "\n\n" + DEEP_PROMPT.replace("DURATION", str(R["probe"]["duration_s"])) + "\n\n" + measured_digest(R, D) + "\n")
    return p


# ----------------------------------------------------------------------------- merge -> DEEP.json / DEEP.md
def nearest_component(kind, what):
    try:
        spec = importlib.util.spec_from_file_location("libsearch", os.path.join(ROOT, "system", "library", "search.py"))
        if not hasattr(nearest_component, "_m"):
            m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
            nearest_component._m = m
            nearest_component._lib = m.load()
        m, lib = nearest_component._m, nearest_component._lib
        k = kind.lower()
        lk = "map" if "map" in k else ("caption" if "caption" in k or "kinetic" in k else ("transition" if "zoom-frame" in k else "motion"))
        res = m.search(lib, f"{kind} {what}", kind=lk, n=1) or m.search(lib, f"{kind} {what}", n=1)
        if not res:
            return {"component": None, "verdict": "needs a new component"}
        sc, e = res[0]
        return {"component": e["id"], "score": round(sc, 1),
                "verdict": "use / adapt" if sc >= 8 else "needs a new component (closest shown)"}
    except Exception as ex:
        return {"component": None, "verdict": f"search failed: {ex!s:.60}"}


def merge(outdir):
    R = json.load(open(os.path.join(outdir, "local.json"), encoding="utf-8"))
    D = json.load(open(os.path.join(outdir, "deep-local.json"), encoding="utf-8"))
    sem, prov = None, None
    cands = [(p, os.path.getmtime(os.path.join(outdir, f"deep.{p}.json"))) for p in ("gemini", "claude-sheets")
             if os.path.exists(os.path.join(outdir, f"deep.{p}.json"))]
    if cands:
        prov = sorted(cands, key=lambda x: (x[0] != "gemini", -x[1]))[0][0]
        sem = json.load(open(os.path.join(outdir, f"deep.{prov}.json"), encoding="utf-8"))
    tag = f"{prov}:{sem.get('model', prov)}" if sem else None
    dur = R["probe"]["duration_s"]
    byi = {c["i"]: c for c in (sem or {}).get("cuts", [])}
    A = D.get("audio") or {}
    rows = []
    for s in D["shots"]:
        c = byi.get(s["i"], {})
        rows.append({
            "i": s["i"], "t_in": s["t_in"], "t_out": s["t_out"], "dur": s["dur"],
            "shot_type": c.get("shot_type") or s.get("shot_type_hint"), "shot_type_measured_hint": s.get("shot_type_hint"),
            "face_h": s.get("face_h"), "camera": s["camera"], "seen": c.get("seen"),
            "words": s.get("words", ""), "wps": s.get("wps"),
            "on_screen_text": c.get("on_screen_text"), "caption": c.get("caption"), "caption_style": c.get("caption_style"),
            "caption_measured": (s.get("text_boxes") or {}).get("caption_y"),
            "transition_in": "start (first frame)" if s is D["shots"][0] else (c.get("transition_in") or s.get("transition")),
            "transition_measured": s.get("transition"),
            "transition_evidence": s.get("transition_evidence"), "audio_edge": s.get("audio_edge"),
            "sfx": s.get("sfx_at_cut", []), "sfx_in_shot": s.get("sfx_in_shot", []), "sfx_heard": c.get("sfx_heard"),
            "music": s.get("music"), "why": c.get("why_cut"), "why_measured": s.get("why_evidence", []),
            "src": {"semantic": tag if c else "measured only"}})
    # SFX ledger: measured candidates + semantic typing
    sl = []
    # candidates are matched by TIME (the list the provider saw is stored with its answer), so re-measuring is safe
    seen_t = (sem or {}).get("_candidates_t")
    led_t = []
    for x in (sem or {}).get("sfx_ledger", []):
        k = x.get("candidate")
        if isinstance(k, int) and k >= 0:
            led_t.append((seen_t[k] if seen_t and k < len(seen_t) else (A.get("sfx", [])[k]["t"] if k < len(A.get("sfx", [])) else x.get("t")), x))
    news = [x for x in (sem or {}).get("sfx_ledger", []) if not (isinstance(x.get("candidate"), int) and x["candidate"] >= 0)]
    used_new = set()
    for k, s in enumerate(A.get("sfx", [])):
        x = next((y for tt_, y in led_t if tt_ is not None and abs(tt_ - s["t"]) <= 0.06), None)
        if x is None:     # a "new" (heard / noted) effect within 0.3 s of a measured candidate IS that candidate
            j = next((j for j, y in enumerate(news) if j not in used_new and isinstance(y.get("t"), (int, float)) and abs(y["t"] - s["t"]) <= 0.3), None)
            if j is not None:
                used_new.add(j); x = news[j]
        sl.append({"t": s["t"], "type_measured": s["type"], "type": (x or {}).get("type") or s["type"] + "?",
                   "vs_voice_db": s["vs_voice_db"], "jump_db": s["jump_db"], "centroid_hz": s["centroid_hz"],
                   "decay_s": s.get("decay_s"), "on_cut": s["on_cut"], "near_cut_s": s.get("near_cut_s"), "word": s.get("word"),
                   "punctuates": (x or {}).get("punctuates"), "src": tag if x else "measured heuristic"})
    for j, x in enumerate(news):
        if j not in used_new:
            sl.append({"t": x["t"], "type_measured": None, "type": x["type"], "vs_voice_db": None, "punctuates": x.get("punctuates"),
                       "on_cut": any(abs(x["t"] - r["t_in"]) <= 0.12 for r in rows[1:]), "src": f"{tag} (heard; instruments missed it)"})
    sl.sort(key=lambda z: z["t"])
    real_sfx = [z for z in sl if z["type"] not in ("not-an-sfx",) and not str(z["type"]).startswith(("diegetic", "music-loop", "music-hit", "music"))]
    anims = []
    for a in (sem or {}).get("animations", []):
        a = dict(a)
        a["duration"] = round(a["t_out"] - a["t_in"], 2) if isinstance(a.get("t_out"), (int, float)) else None
        a["nearest_component"] = nearest_component(a.get("kind", ""), a.get("what", ""))
        anims.append(a)
    mev = (A.get("music") or {}).get("events", [])
    mix = {}
    for r in rows[1:]:
        t = re.split(r"[ (;,]", str(r["transition_in"]).lower().strip())[0] or "?"
        t = {"jump": "jump cut", "hard": "hard cut", "zoom": "zoom", "match": "match cut", "light": "light leak"}.get(t, t)
        mix[t] = mix.get(t, 0) + 1
    sc = (sem or {}).get("script", {})
    nums = {"cuts": len(rows) - 1, "cuts_per_min": R["shots"]["cuts_per_min"], "duration_s": dur,
            "sfx_count": len(real_sfx), "sfx_per_min": round(len(real_sfx) / (dur / 60), 1),
            "sfx_count_measured_candidates": len(A.get("sfx", [])),
            "music_changes": len(mev),
            "animation_count": len(anims), "transition_mix": mix, "transition_mix_measured": D.get("transition_mix"),
            "hook_type": sc.get("hook_type"), "ending_type": sc.get("ending_type"),
            "emphasis_words": sum(len(s["emphasis"]) for s in (A.get("voice") or {}).get("sentences", []))}
    out = {"version": DEEP_VERSION, "video": R["video"], "ref": R["ref"], "created": datetime.datetime.now().isoformat(timespec="seconds"),
           "semantic_provider": prov, "semantic_model": (sem or {}).get("model"),
           "provenance": {
               "measured (local.json, deep-local.json)": ["t_in", "t_out", "dur", "camera", "words", "wps", "transition_measured",
                                                          "audio_edge", "sfx (times, dB, heuristic type)", "music state/events (dB)",
                                                          "voice sentences/emphasis", "face_h", "caption_measured", "why_measured"],
               (tag or "none yet"): ["shot_type", "seen", "on_screen_text", "caption", "caption_style", "transition_in", "sfx_heard",
                                     "why", "sfx type/punctuates", "music_notes", "voice who/delivery", "animations", "script", "decisions"],
               "library/search.py": ["animations[].nearest_component"]},
           "numbers": nums, "cuts": rows,
           "sound": {"sfx": sl, "music_events": mev, "music_notes": (sem or {}).get("music_notes", []),
                     "music_description": (sem or {}).get("music_description"),
                     "voice": {**((sem or {}).get("voice") or {}), "speaker": (A.get("voice") or {}).get("speaker"),
                               "sentences": (A.get("voice") or {}).get("sentences", [])},
                     "rules": {"sfx": A.get("sfx_rule"), "music": (A.get("music") or {}).get("rule")}},
           "animations": anims, "script": sc, "decisions": (sem or {}).get("decisions", []),
           "transcript_segments": (R.get("transcript") or {}).get("segments", []),
           "confidence_notes": (sem or {}).get("confidence_notes"), "validation": (sem or {}).get("_validation")}
    ra.jdump(out, os.path.join(outdir, "DEEP.json"))
    with open(os.path.join(outdir, "DEEP.md"), "w", encoding="utf-8") as f:
        f.write(deep_md(out, R))
    return out


def deep_md(X, R):
    e = lambda x, n=999: (str(x if x is not None else "").replace("|", "/").replace("\n", " ").strip())[:n]
    N = X["numbers"]
    L = [f"# DEEP: `{X['video']}`", "",
         f"{N['duration_s']} s | **{N['cuts']} cuts ({N['cuts_per_min']}/min)** | SFX {N['sfx_count']} ({N['sfx_per_min']}/min) | "
         f"music changes {N['music_changes']} | animations {N['animation_count']} | hook **{N['hook_type']}** | ending **{N['ending_type']}** | "
         f"emphasised words {N['emphasis_words']}", "",
         f"Transitions: {N['transition_mix']} (instrument guess: {N['transition_mix_measured']})", "",
         f"Semantic fill: **{X['semantic_provider'] or 'NONE (measured only)'}** {X['semantic_model'] or ''}. "
         "Columns marked * are measured; the rest come from the semantic provider (see provenance in DEEP.json).", ""]
    if X.get("validation"):
        L += [f"> Validation: accepted with gaps: {X['validation']}", ""]
    L += ["## Every cut", "",
          "| # | in-out* | dur* | type | camera* | into shot (audio edge*) | seen | words* | on-screen text / caption | caption style | sfx +-0.3s* / heard | music* | why (measured*) |",
          "|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for r in X["cuts"]:
        mu = r.get("music") or {}
        mus = f"{mu.get('state', '')}" + (f" {mu['vs_voice_db']:+.0f}dB" if mu.get("vs_voice_db") is not None else "") + \
              (f" ({mu['delta_db']:+.0f})" if mu.get("delta_db") not in (None, 0) and abs(mu.get("delta_db", 0)) >= 3 else "")
        sfx = ", ".join(f"{s['t']:.1f} {s['type']}" for s in r["sfx"])
        heard = r.get("sfx_heard") or ""
        txt = e(r.get("on_screen_text"), 60)
        cap = e(r.get("caption"), 50)
        tc = (txt + (" / cap: " + cap if cap else "")) if (txt or cap) else ""
        trans = e(r["transition_in"], 40) + (f" ({e(r.get('audio_edge'), 40)})" if r.get("audio_edge") else "")
        L.append(f"| {r['i']} | {ts(r['t_in'])}-{ts(r['t_out'])} | {r['dur']:.2f} | {e(r['shot_type'], 12)} | {r['camera']} | {trans} | "
                 f"{e(r.get('seen'), 80)} | {e(r['words'], 90)} | {tc} | {e(r.get('caption_style'), 70)} | "
                 f"{e(sfx, 40)}{' / ' + e(heard, 40) if heard else ''} | {e(mus, 24)} | {e(r.get('why'), 90)} ({e('; '.join(r['why_measured']), 70)}) |")
    S = X["sound"]
    L += ["", "## Sound ledger", "", "### SFX", "", "| t | type (measured guess) | vs voice | on cut | word | punctuates | source |", "|---|---|---|---|---|---|---|"]
    for s in S["sfx"]:
        if s["type"] == "not-an-sfx":
            continue
        L.append(f"| {ts(s['t'])} | {e(s['type'], 20)} ({s.get('type_measured') or '-'}) | "
                 f"{'' if s.get('vs_voice_db') is None else format(s['vs_voice_db'], '+.0f') + ' dB'} | {'yes' if s.get('on_cut') else ''} | "
                 f"{e(s.get('word'))} | {e(s.get('punctuates'), 60)} | {e(s['src'], 30)} |")
    rej = [s for s in S["sfx"] if s["type"] == "not-an-sfx"]
    if rej:
        L += ["", f"Rejected by listening (music hits / speech / ambience): {len(rej)} candidates at " + ", ".join(ts(s['t']) for s in rej[:40])]
    L += ["", "### Music", "", f"{e(S.get('music_description'))}", "", "| t | change* | dB* | line under it* |", "|---|---|---|---|"]
    for m in S["music_events"]:
        L.append(f"| {ts(m['t'])} | {m['kind']} | {m.get('db')} | {e(m.get('line'), 90)} |")
    if S.get("music_notes"):
        L += ["", "Heard: " + " | ".join(f"{ts(m['t'])} {e(m['change'])}: {e(m['note'], 100)}" for m in S["music_notes"])]
    v = S["voice"]
    L += ["", "### Voice", "", f"{e(v.get('who'))}; {e(v.get('human_or_synthetic'))}. {e(v.get('delivery'))}",
          f"Speaker median: {v.get('speaker')}", "", "| in-out* | words/s* | pauses >= 0.25 s* | emphasis (dB, semitones vs median)* | sentence* |", "|---|---|---|---|---|"]
    for s in v.get("sentences", []):
        pz = ", ".join(f"{p['len']}s after {e(p['after'])}" for p in s["pauses"][:3])
        em = ", ".join(f"{e(x['w'])} {x['db']:+.0f}/{x['st'] if x['st'] is not None else '?'}" for x in s["emphasis"])
        L.append(f"| {ts(s['t_in'])}-{ts(s['t_out'])} | {s['wps']} | {pz} | {em} | {e(s['text'], 140)} |")
    L += ["", "## Animation ledger", "", "| in-out | dur | kind | what | entry / exit | tied to | nearest component |", "|---|---|---|---|---|---|---|"]
    for a in X["animations"]:
        nc = a["nearest_component"]
        L.append(f"| {ts(a['t_in'])}-{ts(a['t_out'])} | {a.get('duration')} | {e(a['kind'])} | {e(a['what'], 80)} | {e(a['entry'], 30)} / {e(a['exit'], 30)} | "
                 f"{e(a['tied_to'], 60)} | {nc.get('component') or '-'} ({nc['verdict']}) |")
    if not X["animations"]:
        L.append("| - | | none reported | | | | |")
    sc = X.get("script") or {}
    L += ["", "## Script structure", "", f"**Hook ({e(sc.get('hook_type'))}):** {e(sc.get('hook_text'))}", ""]
    for b in sc.get("beats", []):
        L.append(f"- **{e(b['beat'])}** {ts(b['t_in'])}-{ts(b['t_out'])}: {e(b['summary'], 200)}")
    if sc.get("curiosity_gaps"):
        L += ["", "Curiosity gaps:"]
        for g in sc["curiosity_gaps"]:
            cl = ts(g["closed_t"]) if isinstance(g.get("closed_t"), (int, float)) and g["closed_t"] >= 0 else "never"
            L.append(f"- opened {ts(g['opened_t'])}: \"{e(g['question'])}\" -> closed {cl}: {e(g.get('how_closed'), 140)}")
    L += ["", f"**Ending ({e(sc.get('ending_type'))}):** {e(sc.get('ending_device'))}" + (f"  CTA: {e(sc.get('cta'))}" if sc.get("cta") else ""),
          "", "Transcript:", ""]
    L += [f"- {ts(s['s'])} {e(s['text'])}" for s in X.get("transcript_segments", [])]
    L += ["", "## Creative decisions", ""]
    for i, d in enumerate(X["decisions"]):
        L.append(f"{i + 1}. At {ts(d['t'])} they **{e(d['did'])}** because {e(d['because'])}. Evidence: {e(d['evidence'])}")
    L += ["", f"**Confidence notes:** {e(X.get('confidence_notes'))}", "",
          "## How measured", "",
          "- cuts/shot times: PySceneDetect ContentDetector T=35 (counts +-15%); camera: Farneback optical-flow rules (8/8 on synthetic tests).",
          "- transition guess: rules on 64 px full-fps luma, frame difference, blur, warmth and framing correlation around the cut frame. Candidates.",
          "- audio edge: word timings (faster-whisper small, on the Demucs vocal stem) vs the cut time. 'J-cut?'/'L-cut?' are inferred from a single mixed track.",
          f"- SFX: {e(S['rules'].get('sfx'))}",
          f"- music: {e(S['rules'].get('music'))}",
          f"- emphasis: {e((v.get('speaker') or {}).get('rule'))} (YIN F0 on the vocal stem).",
          "- shot-type hint: OpenCV Haar frontal face height / frame height on the middle keyframe (CU >= 0.22, MCU >= 0.12, MS >= 0.06).", ""]
    return "\n".join(L)


# ----------------------------------------------------------------------------- drivers
def ensure_local(v):
    od = out_dir_for(v)
    lj = os.path.join(od, "local.json")
    ok = False
    if os.path.exists(lj):
        try:
            ok = json.load(open(lj, encoding="utf-8")).get("status") in ("ok",)
        except Exception:
            ok = False
    if not ok:
        r = ra.analyse_local(v, False)
        log(f"local {r.get('status')} {r.get('secs')}s {ra.rel(v)} {r.get('errors') or ''}")
        if r.get("status") == "partial":      # usually out of memory (mkl_malloc) while another job ran: one retry
            import gc; gc.collect(); time.sleep(30)
            r = ra.analyse_local(v, False)
            log(f"local retry {r.get('status')} {ra.rel(v)} {r.get('errors') or ''}")
        return r.get("status") in ("ok", "cached", "duplicate", "partial")
    return True


def process(v, provider="auto", force=False, local_only=False):
    od = out_dir_for(v)
    if not ensure_local(v):
        return "local-failed"
    R = json.load(open(os.path.join(od, "local.json"), encoding="utf-8"))
    if R.get("duplicate_of"):
        return "duplicate"
    r = deep_local(v, force)
    if r["status"] not in ("ok", "cached", "partial"):
        return r["status"]
    if r["status"] != "cached":
        log(f"deep-local {r['status']} {r.get('secs')}s {ra.rel(v)} {r.get('errors') or ''}")
    st = "measured-only"
    if not local_only:
        if provider in ("auto", "gemini") and is_public(v):
            st = gemini_deep(v, force)
        elif provider == "claude-sheets" or not is_public(v):
            if not os.path.exists(os.path.join(od, "deep.claude-sheets.json")):
                claude_request(v)
                st = "awaiting-claude-sheets"
            else:
                st = "claude-sheets"
    merge(od)
    return st


QUEUE_FIRST = ["ig-DghtN6QtY6d-2026-12-05", "instagram-harvest/nasdaily/Dc04CV-pBp6.mp4", "instagram-harvest/mdmotivator/Dc3oiybiiNv.mp4",
               "sa-nissim-ig-DfXceQEiWTw-2026-12-05", "sa-fabian-avi-ig-DeDBrNIosDd-2026-12-05", "tal-nvidia-israel-2026-12-05",
               "sa-birhan-all-jews-white-2026-12-05", "tab-finished"]


def all_videos(first=QUEUE_FIRST):
    ext = load_externals()
    vids = []
    for t in first:
        p = os.path.join(REFS, t)
        if os.path.exists(p):
            vids += ra.videos_under(p)
        else:
            vids += [x for x in ext if EXT.get(_k(x)) == t]
        vids += [x for x in ext if EXT.get(_k(x)) == t and x not in vids]
    rest = ra.videos_under(REFS) + ext
    durs = {}
    for v in rest:
        try:
            durs[v] = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", v],
                                           capture_output=True, text=True).stdout.strip() or 0)
        except Exception:
            durs[v] = 0
    rest.sort(key=lambda v: durs[v])
    return list(dict.fromkeys(vids + rest))


def others_running():
    """Other ref-deep.py / ref-analyze.py jobs (not this process): two Demucs+Whisper jobs at once fit in 16 GB,
    three do not (mkl_malloc failures, 2026-12-09)."""
    try:
        out = subprocess.run(["powershell", "-NoProfile", "-c",
                              "Get-CimInstance Win32_Process -Filter \"Name='python.exe'\" | ? { $_.CommandLine -match 'ref-(deep|analyze)[.]py' -and $_.CommandLine -notmatch '--report' } | % { $_.ProcessId }"],
                             capture_output=True, text=True, timeout=60).stdout.split()
        return [int(x) for x in out if x.isdigit() and int(x) != os.getpid()]
    except Exception:
        return []


def queue(min_gap=12.0, wait_others=False):
    while wait_others and others_running():
        time.sleep(60)
    """Resumable: every layer is cached on disk. Gemini only while quota lasts; the local layers keep going
    meanwhile, and a second pass picks up the semantic fills once quota is back (sleeps until PT midnight)."""
    ra._init(False, 4, False, True)
    ra.WAIT_DISK = True
    REDO_OLD[0] = True
    vids = all_videos()
    log(f"QUEUE START {len(vids)} videos")
    last = 0.0
    fails = {}
    while True:
        waiting = 0
        for n, v in enumerate(vids):
            if fails.get(v, 0) >= 2:
                continue
            od = out_dir_for(v)
            dlj = os.path.join(od, "deep-local.json")
            if os.path.exists(dlj):
                try:
                    if json.load(open(dlj, encoding="utf-8")).get("transition_rules") != TRANS_RULES:
                        log(f"retransition {ra.rel(v)}: {retransition(v)}")
                except Exception as e:
                    log(f"retransition failed {ra.rel(v)}: {e!s:.120}")
            gj = os.path.join(od, "deep.gemini.json")
            fresh = False
            if os.path.exists(gj):
                try:
                    fresh = json.load(open(gj, encoding="utf-8")).get("prompt_version", 1) >= PROMPT_VERSION
                except Exception:
                    fresh = False
            if os.path.exists(os.path.join(od, "DEEP.json")) and (fresh or os.path.exists(os.path.join(od, "deep.claude-sheets.json"))):
                continue
            while ra.free_gb() < ra.MIN_FREE_GB:
                log(f"PAUSE disk {ra.free_gb():.1f} GB"); time.sleep(300)
            gem_ok = any(_exh.get(m, 0) < time.time() and m not in _dead for m in GEMINI_DEEP_MODELS)
            try:
                if gem_ok and is_public(v):
                    w = min_gap - (time.time() - last)
                    if w > 0:
                        time.sleep(w)
                    last = time.time()
                    st = process(v, "auto")
                else:
                    st = process(v, "auto", local_only=is_public(v))
                    if is_public(v):
                        st = "measured-only (gemini quota out)"
            except Exception as e:
                st = f"error {type(e).__name__}: {e!s:.160}"
            if st == "failed" or st.startswith("error"):
                fails[v] = fails.get(v, 0) + 1
            if st in ("quota", "measured-only (gemini quota out)") or (st == "failed" and fails[v] < 2):
                waiting += 1
            log(f"[{n + 1}/{len(vids)}] {st} {ra.rel(v)}")
        if not waiting:
            break
        until = min([_exh[m] for m in _exh if _exh[m] > time.time()] or [time.time() + 3600])
        log(f"QUEUE PASS DONE: {waiting} still need a semantic fill; sleeping until "
            f"{datetime.datetime.fromtimestamp(until).isoformat(timespec='minutes')}")
        time.sleep(max(300, until - time.time() + 60))
        _dead.clear()
    log("QUEUE END")
    subprocess.run([sys.executable, os.path.join(HERE, "ref-analyze.py"), "--report"])


def status():
    vids = all_videos()
    c = {"DEEP (gemini)": 0, "DEEP (claude-sheets)": 0, "measured-only": 0, "deep-local missing": 0, "local missing": 0}
    for v in vids:
        od = out_dir_for(v)
        if os.path.exists(os.path.join(od, "deep.gemini.json")):
            c["DEEP (gemini)"] += 1
        elif os.path.exists(os.path.join(od, "deep.claude-sheets.json")):
            c["DEEP (claude-sheets)"] += 1
        elif os.path.exists(os.path.join(od, "deep-local.json")):
            c["measured-only"] += 1
        elif os.path.exists(os.path.join(od, "local.json")):
            c["deep-local missing"] += 1
        else:
            c["local missing"] += 1
    print(json.dumps({"videos": len(vids), **c}, indent=1))


def main():
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass
    ap = argparse.ArgumentParser()
    ap.add_argument("target", nargs="*")
    ap.add_argument("--external", action="append", default=[], help="<ref>=<video path> (video kept where it is)")
    ap.add_argument("--public", action="store_true", help="the --external video is a public post (Gemini allowed)")
    ap.add_argument("--provider", choices=["auto", "gemini", "claude-sheets"], default="auto")
    ap.add_argument("--local-only", action="store_true")
    ap.add_argument("--force", action="store_true")
    ap.add_argument("--render", action="append", default=[])
    ap.add_argument("--queue", action="store_true")
    ap.add_argument("--wait-others", action="store_true", help="--queue: start only when no other ref-deep/ref-analyze job runs")
    ap.add_argument("--status", action="store_true")
    ap.add_argument("--min-gap", type=float, default=12.0)
    ap.add_argument("--retransition", action="store_true", help="re-run only the transition rules on the targets")
    ap.add_argument("--request", action="store_true", help="(re)write deep-request.md for a claude-sheets answer")
    a = ap.parse_args()
    ra.low_priority()
    load_externals()
    if a.status:
        status(); return
    if a.render:
        for d in a.render:
            d = os.path.abspath(d) if os.path.isdir(d) else os.path.join(ROOT, d)
            merge(d); print("rendered", ra.rel(os.path.join(d, "DEEP.md")))
        return
    if a.queue:
        queue(a.min_gap, a.wait_others); return
    vids = []
    for e in a.external:
        ref, path = e.split("=", 1)
        register_external(ref, path, a.public)
        vids.append(os.path.abspath(path))
    for t in a.target:
        p = os.path.join(REFS, t) if not os.path.exists(t) else t
        if os.path.isdir(p) and not ra.videos_under(p):
            vids += [EXT_PATH[x] for x in EXT if EXT[x] == os.path.basename(os.path.normpath(p))]
        else:
            vids += ra.videos_under(p)
    if a.request:
        for v in dict.fromkeys(vids):
            print(ra.rel(claude_request(v)))
        return
    if a.retransition:
        for v in dict.fromkeys(vids):
            print(ra.rel(v), retransition(v))
        return
    ra._init(a.force, 4, False, True)
    for v in dict.fromkeys(vids):
        t0 = time.time()
        st = process(v, a.provider, a.force, a.local_only)
        log(f"DONE {st} {time.time() - t0:.0f}s {ra.rel(v)}")


if __name__ == "__main__":
    main()
