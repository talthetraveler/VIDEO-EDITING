# Pakistan_Ex_Jihadist_V1 (same build as V1, colours + captions new).  python build.py            pictures + sound + music + captions -> Hava_Shabbat_Food_V1.mp4 (logo and gold outro added last)
#            python build.py --sound    sound, music and captions again, pictures kept      --full = full quality (only after Tal's yes)
import json, os, sys, subprocess, wave, hashlib, math
import numpy as np, cv2
from concurrent.futures import ThreadPoolExecutor
from shots import *
import fx
EP = os.path.dirname(os.path.abspath(__file__)).replace("\\", "/"); PRJ = os.path.dirname(EP); FULLQ = "--full" in sys.argv; MZ = EP + "/mezz"; os.makedirs(MZ, exist_ok=True)
SYS = "C:/Users/taldo/Downloads/videos to edit/system"; MUS = "A:/CLAUDE WORK/The_Social_Accords/_music/"
W, H_, FPS, SR, AH = 1080, 1920, 30, 48000, 1.5; NAME = "Pakistan_Ex_Jihadist_V2"; OUTRO = 1.0
fr = lambda s: int(round(s * FPS)); LEN = {x[0]: fr(x[3]) / FPS for x in X}
AT, t_ = {}, 0.0
for x in X: AT[x[0]] = round(t_, 4); t_ += LEN[x[0]]
T = round(t_, 4); JOIN = {x[0]: x[7]["join"] for x in X if "join" in x[7]}
def run(a):
    r = subprocess.run(a, capture_output=True, text=True, encoding="utf8", errors="replace")
    if r.returncode: raise SystemExit("FAILED " + " ".join(map(str, a))[-400:] + "\n" + r.stderr[-1500:])
def at(mv, t):
    for a, b in zip(mv, mv[1:]):
        if t <= b[0]: k = max(0, (t - a[0]) / (b[0] - a[0])); k = k * k * (3 - 2 * k) if len(mv) > 2 else k + .5 * (k * k * (3 - 2 * k) - k); return [a[j] + (b[j] - a[j]) * k for j in (1, 2, 3)]
    return mv[-1][1:]
GAM = {"": 1.0}
def picture(x):
    """one shot: HDR phone clips to normal colour, then the slow move drawn frame by frame at sub-pixel steps (no stepping, no jitter)"""
    i, pic, pin, dur, mv = x[0], x[1], x[2], x[3], x[6]; out = f"{MZ}/{i}.mp4"; key = json.dumps([pic, pin, dur, mv, HIDE.get(i), "zscale hable 120 s1.08 g.97", GAM.get(pic[:4], GAM[""]), FULLQ, (x[7].get("fx") or "") and [fx.T1, fx.TA, fx.TB, fx.T2, fx.YC, "v2"]]); kf = out + ".key"
    if os.path.exists(out) and os.path.exists(kf) and open(kf).read() == key: return f"{i} kept"
    f, off = src(pic); st = json.loads(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height,color_transfer:stream_side_data=rotation", "-of", "json", f], capture_output=True, text=True).stdout)["streams"][0]
    sw, sh = st["width"], st["height"]
    if any(abs(int(d.get("rotation", 0))) == 90 for d in st.get("side_data_list", [])): sw, sh = sh, sw
    zm = max(m[1] for m in mv); tw = min(sw, int(math.ceil(W * zm * (1 if FULLQ else .62) / 2) * 2)); lut = np.clip(255 * (np.arange(256) / 255) ** (1 / GAM.get(pic[:4], GAM[""])), 0, 255).astype(np.uint8); th = int(round(tw * sh / sw / 2) * 2); size = f"w={tw}:h={th}:"; hid = HIDE.get(i); sw, sh = tw, th; ref = None      # shrunk on the graphics card to what the shot needs
    # Tal's posted colours, measured on the same frames (Lab difference 4.1, was 7.5): the old card chain read the Dolby Vision data and turned orange to yellow
    hdr = "zscale=tin=arib-std-b67:min=bt2020nc:pin=bt2020:rin=tv:t=linear:npl=120,format=gbrpf32le,zscale=p=bt709,tonemap=tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p,eq=saturation=1.08:gamma=0.97,"
    vf = f"fps={FPS},scale={tw}:{th}:flags=area," + (hdr if "arib" in st.get("color_transfer", "") else "")
    vf = vf.rstrip(",")
    n = fr(dur); rd = subprocess.Popen(["ffmpeg", "-v", "error", "-ss", f"{pin - off:.3f}", "-t", f"{dur + .5:.3f}", "-i", f, "-map", "0:v:0", "-vf", vf, "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], stdout=subprocess.PIPE)
    wr = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H_}", "-r", str(FPS), "-i", "-", "-vf", "scale=out_color_matrix=bt709:out_range=tv", "-c:v", "libx264", "-preset", "veryfast", "-crf", "14", "-g", "15", "-threads", "4",
                           "-pix_fmt", "yuv420p", "-color_range", "tv", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", out], stdin=subprocess.PIPE)
    last = None
    for k in range(n + 2):
        b = rd.stdout.read(sw * sh * 3)
        if len(b) == sw * sh * 3: last = np.frombuffer(b, np.uint8).reshape(sh, sw, 3)
        elif k < n: raise SystemExit(f"{i}: source ran out at frame {k} of {n}")
        if hid and k < n:
            last = last.copy(); g = cv2.cvtColor(cv2.resize(last, (540, 960), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2GRAY)
            if ref is None: ref = [None] * len(hid)
            for q_, h_ in enumerate(hid):
                if ref[q_] is None: hx, hy = int(h_[0] * 540), int(h_[1] * 960); hw, hh = int((h_[2] - h_[0]) * 540), int((h_[3] - h_[1]) * 960); first = g[hy:hy + hh, hx:hx + hw].copy()
                else: hx, hy, hw, hh, first = ref[q_]
                x0, y0 = max(0, hx - 5), max(0, hy - 5); _, sc, _, p = cv2.minMaxLoc(cv2.matchTemplate(g[y0:min(960, hy + hh + 5), x0:min(540, hx + hw + 5)], first, cv2.TM_CCOEFF_NORMED))
                if sc > .75: hx, hy = x0 + p[0], y0 + p[1]
                ref[q_] = (hx, hy, hw, hh, first); f_ = sw / 540; pad = 3; a_, b_, c_, d_ = [int(v * f_) for v in (max(0, hx - pad), max(0, hy - pad), min(540, hx + hw + pad), min(960, hy + hh + pad))]; roi = last[b_:d_, a_:c_].astype(np.float32); w_, e2 = c_ - a_, d_ - b_
                bl = cv2.resize(cv2.resize(roi, (max(2, w_ // 24), max(2, e2 // 24)), interpolation=cv2.INTER_AREA), (w_, e2), interpolation=cv2.INTER_CUBIC); m_ = np.zeros((e2, w_), np.float32); e_ = max(2, int(2 * f_)); m_[e_:-e_, e_:-e_] = 1; m_ = cv2.GaussianBlur(m_, (0, 0), e_ / 2)
                if sc < .75 and k < 46:                       # somebody walks in front: the blur stays off them
                    df = cv2.GaussianBlur(cv2.absdiff(g[hy:hy + hh, hx:hx + hw], first).astype(np.float32), (0, 0), 5); m_ *= cv2.GaussianBlur((cv2.resize(df, (w_, e2)) < 38).astype(np.float32), (0, 0), 3)
                last[b_:d_, a_:c_] = np.clip(roi * (1 - m_[..., None]) + bl * m_[..., None], 0, 255).astype(np.uint8)
        z, cx, cy = at(mv, k / FPS); cw = min(sw, sh * 9 / 16) / z; ch = cw * 16 / 9; l = min(max(cx * sw - cw / 2, 0), sw - cw); u = min(max(cy * sh - ch / 2, 0), sh - ch); s = cw / W
        im = cv2.GaussianBlur(last, (0, 0), .38 * s) if s > 1.35 else last
        M = np.array([[s, 0, l + (s - 1) / 2], [0, s, u + (s - 1) / 2]], np.float64)
        fin = cv2.warpAffine(cv2.LUT(im, lut), M, (W, H_), flags=(cv2.INTER_LINEAR if s > 1.02 else cv2.INTER_CUBIC) | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE)
        wr.stdin.write((fx.flags(fin, k / FPS) if x[7].get("fx") else fin).tobytes())
    wr.stdin.close(); rd.stdout.close(); rd.kill()
    if wr.wait(): raise SystemExit(i + ": encode failed")
    open(kf, "w").write(key); return f"{i} {n} frames"
def wavw(p, x):
    q = wave.open(p, "wb"); q.setnchannels(2); q.setsampwidth(2); q.setframerate(SR); q.writeframes((np.clip(x, -1, 1) * 32767).astype(np.int16).tobytes()); q.close()
def pcm(f, a, d): return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{max(0, a):.3f}", "-t", f"{d:.3f}", "-i", f, "-map", "0:a:0", "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True).stdout, np.float32).reshape(-1, 2).copy()
FULL = {}
def clip(f, a, d):                                # seconds a..a+d of a clip, ALWAYS read from its start: jumping into these cut .mov pieces moved the sound by up to 0.5 s
    if f not in FULL: FULL[f] = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-map", "0:a:0", "-ac", "2", "-af", f"aresample={SR}:async=1:first_pts=0", "-f", "f32le", "-"], capture_output=True).stdout, np.float32).reshape(-1, 2)
    y = FULL[f]; i = int(round(a * SR)); n = int(round(d * SR)); o = np.zeros((n, 2), np.float32); s = y[max(0, i):max(0, i + n)]; o[max(0, -i):max(0, -i) + len(s)] = s; return o
group = lambda i: [x for x in X if x[0] == i or JOIN.get(x[0]) == i]
def sound(x):
    f, off = src(x[4]); d = sum(LEN[g[0]] for g in group(x[0])); wavw(f"{MZ}/{x[0]}.wav", clip(f, x[5] - off - AH, d + 2 * AH))
def lines(x):
    o, out = 0.0, []
    for g in group(x[0]): out += [[o + max(0, a - g[5]), o + min(LEN[g[0]], b - g[5])] for a, b, _ in CAPS[g[0]]]; o += LEN[g[0]]
    return [[round(max(out[k - 1][1] if k else 0, l[0] - .1), 3), round(min(out[k + 1][0] - .02 if k + 1 < len(out) else o, l[1] + .35), 3)] for k, l in enumerate(out)]
def ambience():                                   # the promenade's own hum, looped softly under the whole film
    f, off = src("a"); x = clip(f, 0.1, 1.4); h = SR // 2; r = np.linspace(0, 1, h)[:, None]; n = int((T + 2) * SR); o = np.zeros((n + len(x), 2), np.float32); y = x.copy()
    e = np.sqrt((x[:len(x) // 2400 * 2400].reshape(-1, 4800) ** 2).mean(1)); lim = np.median(e) * 1.6       # a clatter is pulled down to the hum
    y *= np.convolve(np.pad(np.repeat(np.minimum(1, lim / np.maximum(e, 1e-6)), 2400), (0, len(x) - len(e) * 2400), "edge"), np.ones(2400) / 2400, "same")[:, None]; y[:h] *= np.sqrt(r); y[-h:] *= np.sqrt(1 - r); k = 0
    while k < n: o[k:k + len(y)] += y; k += len(y) - h
    wavw(EP + "/ambience.wav", o[:n] / np.abs(o).max() * .9)
def music():
    bed = np.zeros((int((T + 3) * SR), 2), np.float32); go = AT["R0"]; ride = AT["V2"]; last = AT["L3"] + .5; E_ = T + OUTRO
    # 103.6 s = the big chorus of Mile Marker: once on the ride, once on the last hug
    cues = [("to_build_a_home", 0, AT["Y1"] + 1.2, 2.8, 0, .05, 1.6), ("purity", AT["Y1"], AT["Y4"] + .8, 35, -2, .8, 1.0), ("the_wisp_sings", AT["Y4"], AT["M1"] + 1.0, 77.6, 3, .9, 1.2),
            ("see_you_again_instrumental", AT["M1"], go + .8, 0, 4, .8, 1.2), ("mile_marker", go, AT["G1"] + 2.2, 103.6 - (ride - go), 3, .5, 2.0), ("purity", AT["G1"] + .8, AT["F1"] + 1.0, 35, -2, .8, 1.2),
            ("the_wisp_sings", AT["F1"], last - .3, 98, 4, .8, .8), ("mile_marker", last - 1.6, E_, 103.6 - 1.6, 3, .6, 1.2)]
    for f, a, z, ip, db, fi, fo in cues:
        d = z - a; p = MUS + f + ".wav"
        if f == "to_build_a_home":                # the piano phrase, looped
            one = pcm(p, 2.8, 20.85); x = np.zeros((int((d + 22) * SR), 2), np.float32); o = 0; h = int(.5 * SR); r = np.linspace(0, 1, h)[:, None]; y = one.copy(); y[-h:] *= 1 - r
            while o < d * SR: w = y.copy(); w[:h] *= r if o else 1; x[o:o + len(w)] += w; o += len(one) - h
            x = x[:int(d * SR)]
        else: x = pcm(p, ip, d)
        x *= (.12 / max(np.sqrt((x ** 2).mean()), 1e-4)) * 10 ** (db / 20); k = int(fi * SR); x[:k] *= np.linspace(0, 1, k)[:, None]; k = int(fo * SR); x[-k:] *= np.linspace(1, 0, k)[:, None]
        s = int(a * SR); x = x[:len(bed) - s]; bed[s:s + len(x)] += x; print(f"  music {f:28s}{a:7.2f} -{z:7.2f}")
    e = np.sqrt(np.convolve((bed ** 2).mean(1)[::480], np.ones(120) / 120, "same") + 1e-12); g = np.clip((.085 / e) ** .7, 1, 2.8); g = np.convolve(np.pad(g, 60, "edge"), np.ones(121) / 121, "valid")
    n = int(E_ * SR); g[int(E_ * 100) - 120:] = np.minimum(g[int(E_ * 100) - 120:], 1)
    bed *= np.interp(np.arange(len(bed)), np.arange(len(g)) * 480, g)[:, None].astype(np.float32); wavw(EP + "/music_bed.wav", bed / max(1, np.abs(bed).max()))
UNDER = lambda a: [[0, 999, .70], [a("H1"), a("H4"), 1.3], [a("W2"), a("W3"), .55], [a("Y1"), a("P1"), 1.35], [a("P1"), a("M1"), 1.1], [a("M1"), a("J1"), 1.2], [a("J2"), a("R0"), 1.2], [a("R1", 1.6), a("R2"), .5], [a("G1", 1.2), a("G3"), .6], [a("G3", 1.4), a("G3", 2.25), .6], [a("G7", 4.2), a("F1"), .6]]
DIPS = lambda a: [[a("H4"), a("W1", .9), 1.8], [a("Y4", .9), a("Y4", 3.3), 1.6], [a("R0"), a("R1"), 1.7], [a("V2"), a("G1"), 2.0]]      # up while nobody talks
def timeline():
    beats = []
    for x in X:
        i, n = x[0], LEN[x[0]]; q = {"id": i, "src": f"{MZ}/{i}.mp4", "in": 0, "out": n, "note": x[8], "nocap": True, "capY": CAPY[i], "sid": hashlib.md5(open(f"{MZ}/{i}.mp4.key").read().encode()).hexdigest()[:8]}
        q["_l"] = x[7].get("abs") or [[round(max(0, a - x[5]), 3), round(min(n, b - x[5]), 3), c] for a, b, c in CAPS[i]] + [list(v) for v in NOTE.get(i, [])]; q.pop("_l")
        if i in SNAP: q["snap"] = SNAP[i]
        if i in NOTE: q["yellow"] = [[a_ + .01, b_] for a_, b_, _ in NOTE[i]]
        if x[4]:
            tot = sum(LEN[g[0]] for g in group(i)); q["audio"] = {"src": f"{MZ}/{i}.wav", "in": AH, "dur": n if i in JOIN else round(tot, 4), "gain": x[7].get("gain", 1.0), "ctx": 1.2, "fout": .04, "ver": hashlib.md5(json.dumps([x[4], x[5], tot, "fromstart"]).encode()).hexdigest()[:8], **({"mute": True} if i in JOIN else {"lines": lines(x)})}
        else: q["audio"] = "none"
        beats.append(q)
    a = lambda i, o=0: round(AT[i] + o, 2)
    tl = {"name": NAME, **({} if FULLQ else {"preset": "superfast", "crf": 23}), "denoise": 12, "fadeOut": 0, "zoomFix": True, "capStyle": "editor", "capLook": "clean", "capSize": 74, "capY": .62, "capRow": 40, "capHold": .15, "capClamp": True, "capStatic": True, "phraseFix": {"'": "’"},
          "overlays": [],
          "sfx": [{"file": EP + "/ambience.wav", "gain": .03, "at": X[0][0], "offset": 0, "dur": round(T + 1, 2)}] + [{"file": f"{EP}/fx/{f_}.wav", "gain": g_, "at": b_, "offset": o_, "dur": 1} for b_, o_, f_, g_ in SFX],
          "music": {"file": EP + "/music_bed.wav", "start": 0, "level": .66, "under_voice": .27, "sections": [{"at": X[0][0], "mood": "all"}], "under": globals().get("DUCK", []), "dips": globals().get("LIFT", [])}, "beats": beats}
    json.dump(tl, open(EP + "/timeline.json", "w", encoding="utf8"), ensure_ascii=False, indent=1)
if __name__ == "__main__":
    print("length", T, " ".join(f"{k}@{v:.1f}" for k, v in AT.items()), "| shots under 1.2s:", [k for k, v in LEN.items() if v < 1.2], flush=True)
    if "--plan" in sys.argv: raise SystemExit(0)
    if "--sound" not in sys.argv:
        with ThreadPoolExecutor(2) as ex: [print(" ", r, flush=True) for r in ex.map(picture, X)]
    with ThreadPoolExecutor(3) as ex: list(ex.map(sound, [x for x in X if x[4] and x[0] not in JOIN]))
    ambience(); sys.path.insert(0, "A:/CLAUDE WORK/The_Social_Accords/_tools"); import musiclib; musiclib.bed(EP + "/music_bed.wav", AT, T, OUTRO, MUSIC); timeline()
    r = subprocess.run([sys.executable, EP + "/assemble_v4.py", EP + "/timeline.json", "--clean"], capture_output=True, text=True, encoding="utf8", errors="replace", env={**os.environ, "PYTHONUTF8": "1"}); print(r.stdout[-700:], r.stderr[-1500:], flush=True)
    if r.returncode: raise SystemExit(1)
    import caps; caps.main(f"{PRJ}/{NAME}.mp4", f"{PRJ}/{NAME}_CAP.mp4", AT, LEN, FULLQ)
    lg = f"{PRJ}/{NAME}_LOGO.mp4"; run([sys.executable, SYS + "/scripts/stamp-logo.py", f"{PRJ}/{NAME}_CAP.mp4", lg, "--width", "170", "--y", "190", "--shadow"])
    D = float(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=duration", "-of", "csv=p=0", lg], capture_output=True, text=True).stdout.strip().split(",")[0])
    # the music carries on over the gold ending instead of stopping dead: the whole mix is laid under picture + outro
    run(["ffmpeg", "-v", "error", "-y", "-i", lg, "-i", EP + "/build/mix.wav", "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-t", f"{D:.3f}", "-af", f"loudnorm=I=-14:TP=-1.8:LRA=11,alimiter=limit=0.80:level=false,afade=t=out:st={D - .7:.3f}:d=0.7", "-c:a", "aac", "-b:a", "256k", "-ar", "48000", "-movflags", "+faststart", f"{PRJ}/{NAME}_FINAL.mp4"])
    print(f"DONE film {T:.2f}s, with ending {D:.2f}s")
