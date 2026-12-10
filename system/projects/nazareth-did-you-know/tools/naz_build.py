#!/usr/bin/env python
"""NAZARETH 'Did you know?' - NAS-style build: Tal's TAL VOICE VO + his own takes over B-roll.

  python naz_build.py plan      # voice track + timeline + shot list (prints it), no video
  python naz_build.py fetch     # downloads the YouTube spans the shot list uses (720p, sections only)
  python naz_build.py render    # segments -> concat -> captions/titles/music/sfx -> NAZARETH_V1_RAW.mp4

Media lives on A: (studio-data/nazareth). Spec = SPEC below; everything is anchored to WORDS, not seconds.
"""
import json, math, os, re, subprocess, sys
import numpy as np

SYS = "C:/Users/taldo/Downloads/videos to edit/system"
P = f"{SYS}/projects/nazareth-did-you-know"
MEDIA = "A:/CLAUDE WORK/studio-data/nazareth"
SRC = f"{MEDIA}/src"
YT = f"{MEDIA}/yt720"
WORK = f"{MEDIA}/work"
FONTS = "C:/Users/taldo/Downloads/videos to edit/assets/brand/fonts"
SFX = f"{SYS}/projects/ai-story-rami-bassam/v4/sfx"
MUSIC = f"{SYS}/projects/_music/christians-v2-walking-on-a-dream.mp3"   # same bed as Christians V2 (NAS style)
LUT = f"{P}/lut/slog3cine-709.cube"
FPS, W, H, SR = 30, 1080, 1920, 48000
GOLD = "&H0027CCFA&"           # #FACC27 in ASS BGR
for d in (YT, WORK, WORK + "/fonts"): os.makedirs(d, exist_ok=True)
import shutil
shutil.copyfile(LUT, WORK + "/lut.cube")
for _f in ("Anton-Regular.ttf", "Oswald.ttf"): shutil.copyfile(f"{FONTS}/{_f}", f"{WORK}/fonts/{_f}")

# ---------------------------------------------------------------- the spec
# audio pieces in order: (id, kind, src, in, out, gap_after)
PIECES = [
    ("a01", "sony", "C0474", 8.56, 14.30, 0.10),
    ("v01", "vo", None, None, None, 0.22), ("v02", "vo", None, None, None, 0.25),
    ("v03", "vo", None, None, None, 0.25), ("v04", "vo", None, None, None, 0.25),
    ("v05", "vo", None, None, None, 0.45), ("v06", "vo", None, None, None, 0.55),
    ("p1", "sony", "C0345", 54.50, 58.55, 0.0), ("p2", "sony", "C0345", 61.22, 67.48, 0.20),
    ("a03", "sony", "C0476", 10.32, 14.00, 0.15),
    ("v07", "vo", None, None, None, 0.25), ("v08", "vo", None, None, None, 0.30),
    ("v09", "vo", None, None, None, 0.30), ("v10", "vo", None, None, None, 0.30),
    ("a04", "sony", "C0478", 11.86, 17.25, 0.10),
]
VO_MIN_GAP = {"v10": {"Muslims.": 0.72, "Jews.": 0.75, "In": 0.80}, "v05": {"Same": 0.62}}
END_CARD = 2.6

# shots: anchor = (piece, word text, occurrence) or (piece, "start"); fields: src, in, z (zoom start,end), fx/fy pan, crop
# sony "sync": source time follows the piece (lip sync). trans: leak | whip | flash
SHOTS = [
    dict(at=("a01", "start"), sony="C0474", sync=True, z=(1.0, 1.04)),
    dict(at=("a01", "most"), sony="C0474", sync=True, z=(1.22, 1.26), fy=0.32, trans="whip"),
    dict(at=("v01", "start"), yt="HdzTukd0V_Q", inp=114, z=(1.0, 1.10), trans="leak"),
    dict(at=("v01", "The"), yt="R3TMgkFubXw", inp=2, z=(1.0, 1.08)),
    dict(at=("v02", "start"), yt="kDQkeHE7Tqg", inp=49, z=(1.0, 1.06)),
    dict(at=("v02", "right"), yt="kDQkeHE7Tqg", inp=858, z=(1.0, 1.08)),
    dict(at=("v02", "Gabriel"), yt="kDQkeHE7Tqg", inp=184, z=(1.05, 1.0)),
    dict(at=("v02", "today,"), yt="R3TMgkFubXw", inp=32, z=(1.0, 1.10)),
    dict(at=("v02", "Middle"), yt="HdzTukd0V_Q", inp=627, z=(1.12, 1.0), trans="whip"),
    dict(at=("v03", "start"), yt="KCChT7jmOlI", inp=182, z=(1.0, 1.06), trans="whip"),
    dict(at=("v03", "Christians"), yt="KCChT7jmOlI", inp=692, z=(1.0, 1.08)),
    dict(at=("v03", "Muslims"), yt="4k0gp9QDZzQ", inp=178, z=(1.0, 1.08)),
    dict(at=("v03", "They"), yt="KCChT7jmOlI", inp=40, z=(1.08, 1.0)),
    dict(at=("v04", "start"), yt="kDQkeHE7Tqg", inp=240, z=(1.0, 1.08)),
    dict(at=("v04", "There's"), yt="kDQkeHE7Tqg", inp=264, z=(1.0, 1.06)),
    dict(at=("v05", "start"), yt="8KvGap2IXtg", inp=414, z=(1.0, 1.06), trans="flash"),
    dict(at=("v05", "30%"), yt="8KvGap2IXtg", inp=302, z=(1.06, 1.0)),
    dict(at=("v05", "Same"), yt="KCChT7jmOlI", inp=258, z=(1.0, 1.10), trans="whip"),
    dict(at=("v05", "Same", 2), yt="8KvGap2IXtg", inp=714, z=(1.0, 1.08), trans="whip"),
    dict(at=("v05", "Same", 3), yt="HdzTukd0V_Q", inp=302, z=(1.0, 1.12), trans="flash"),
    dict(at=("v06", "start"), yt="w-o_Ex0Y7kI", inp=11, z=(1.0, 1.08), trans="leak"),
    dict(at=("v06", "you"), sony="C0338", inp=1.0, z=(1.0, 1.05)),
    dict(at=("p1", "start"), sony="C0345", sync=True, z=(1.0, 1.04)),
    dict(at=("p1", "My"), sony="C0345", sync=True, z=(1.6, 1.68), fx=0.0, fy=0.12, trans="whip"),
    dict(at=("p2", "start"), sony="C0345", sync=True, z=(1.3, 1.48), fx=0.05, fy=0.10, trans="whip"),
    dict(at=("p2", "We're"), sony="C0345", sync=True, z=(1.85, 1.95), fx=0.0, fy=0.10, trans="whip"),
    dict(at=("a03", "start"), sony="C0476", sync=True, z=(1.0, 1.04)),
    dict(at=("v07", "start"), yt="TTcIV1PWk8Y", inp=1, z=(1.0, 1.08), trans="leak"),
    dict(at=("v07", "In"), yt="TTcIV1PWk8Y", inp=313, z=(1.0, 1.06)),
    dict(at=("v07", "Jerusalem,"), yt="sit-oUhiYVw", inp=17.0, z=(1.0, 1.06), fx=0.45),
    dict(at=("v07", "free"), yt="sit-oUhiYVw", inp=69, z=(1.0, 1.06), fx=0.45),
    dict(at=("v08", "start"), yt="R3TMgkFubXw", inp=336, z=(1.0, 1.10), trans="flash"),
    dict(at=("v08", "This"), yt="uh9lyjt60hI", inp=3.95, z=(1.30, 1.34), fy=1.0),
    dict(at=("v08", "35"), yt="uh9lyjt60hI", inp=0.05, z=(1.30, 1.34), fy=1.0),
    dict(at=("v08", "middle"), yt="1xIbUosZXY0", inp=88, z=(1.0, 1.08)),
    dict(at=("v09", "start"), yt="pa50P-cRVKI", inp=14.3, z=(1.0, 1.06), trans="whip"),
    dict(at=("v09", "and"), yt="R3TMgkFubXw", inp=458, z=(1.0, 1.10)),
    dict(at=("v09", "Tens"), yt="i8hhgMlAbJA", inp=80.3, z=(1.22, 1.26), fy=0.15),
    dict(at=("v09", "come"), yt="i8hhgMlAbJA", inp=82.3, z=(1.22, 1.26), fy=0.15),
    dict(at=("v10", "start"), sony="C0331", inp=0.2, z=(1.0, 1.05), trans="leak"),
    dict(at=("v10", "Muslims."), sony="C0366", inp=0.2, z=(1.0, 1.05), trans="flash"),
    dict(at=("v10", "Jews."), sony="C0348", inp=0.2, z=(1.0, 1.05), trans="flash"),
    dict(at=("v10", "In"), yt="HdzTukd0V_Q", inp=427, z=(1.0, 1.10)),
    dict(at=("v10", "everyone"), yt="uh9lyjt60hI", inp=10.05, z=(1.30, 1.34), fy=1.0),
    dict(at=("a04", "start"), sony="C0478", sync=True, z=(1.0, 1.04), trans="whip"),
    dict(at=("END", "start"), yt="R3TMgkFubXw", inp=305, z=(1.0, 1.08), trans="flash"),
]
# big title words (Anton) with a small lead line; captions hide while one is up
TITLES = [
    dict(at=("a01", "holiest"), lead="ONE OF THE", big="HOLIEST CITIES", color="white", dur=1.3),
    dict(at=("a01", "Muslims?"), lead="", big="MUSLIMS?", color="gold", dur=1.0, hit=True),
    dict(at=("v01", "Nazareth,"), lead="WELCOME TO", big="NAZARETH", color="gold", dur=1.5),
    dict(at=("v02", "Gabriel"), lead="THE ANGEL", big="GABRIEL", color="white", dur=1.1),
    dict(at=("v02", "Middle"), lead="BIGGEST CHURCHES IN THE", big="MIDDLE EAST", color="gold", dur=1.3),
    dict(at=("v03", "Jewish."), lead="JESUS WAS", big="JEWISH", color="white", dur=0.9),
    dict(at=("v03", "Isa."), lead="THEY CALL HIM", big="ISA", color="gold", dur=1.1, hit=True),
    dict(at=("v05", "70%"), lead="MUSLIM", big="70%", color="gold", dur=1.1, hit=True),
    dict(at=("v05", "30%"), lead="CHRISTIAN", big="30%", color="white", dur=1.1, hit=True),
    dict(at=("v06", "Nazareth."), lead="NOT JUST", big="NAZARETH", color="white", dur=0.8),
    dict(at=("p1", "start"), lead="PAUL", big="AKKO", color="gold", dur=1.4, small=True),
    dict(at=("p2", "really"), lead="REALLY", big="PEACE", color="gold", dur=1.1, hit=True),
    dict(at=("v07", "Haifa,"), lead="", big="HAIFA", color="gold", dur=0.9),
    dict(at=("v07", "Jerusalem,"), lead="", big="JERUSALEM", color="gold", dur=1.0),
    dict(at=("v07", "free"), lead="FREE", big="CHRISTMAS TREES", color="white", dur=1.2),
    dict(at=("v08", "35"), lead="", big="35 METERS", color="gold", dur=1.2, hit=True),
    dict(at=("v08", "Hanukkah."), lead="IN THE MIDDLE OF", big="HANUKKAH", color="gold", dur=1.2, hit=True),
    dict(at=("v09", "Tens"), lead="", big="TENS OF THOUSANDS", color="white", dur=1.3),
    dict(at=("v10", "Christians."), lead="", big="CHRISTIANS", color="gold", dur=0.9),
    dict(at=("v10", "Muslims."), lead="", big="MUSLIMS", color="gold", dur=0.9),
    dict(at=("v10", "Jews."), lead="", big="JEWS", color="gold", dur=0.9),
]
OVERLAYS = [dict(png="cards/quran1.png", at=("v04", "mentioned"), until=("v04", "There's")),
            dict(png="cards/quran2.png", at=("v04", "There's"), until=("v05", "start"))]
# NAS look (Tal 2026-12-10 "add color grade"): contrast S-curve, more colour, a touch warm, soft vignette
GRADE = ("curves=all='0/0 0.22/0.18 0.5/0.52 0.78/0.84 1/1',eq=saturation=1.22,"
         "colorbalance=rm=0.03:gm=0.0:bm=-0.03:rh=0.02:bh=-0.03,vignette=angle=PI/6")
CARD = "THAT'S ANOTHER STORY FROM ISRAEL\\NTHE HEADLINES DON'T SHOW YOU"


def run(cmd, **kw):
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf8", errors="replace", **kw)
    if r.returncode:
        raise SystemExit(f"FAILED: {' '.join(map(str, cmd))[:300]}\n{r.stderr[-1500:]}")
    return r


def decode(path, t0=None, t1=None):
    cmd = ["ffmpeg", "-v", "error"]
    if t0 is not None: cmd += ["-ss", f"{t0:.3f}", "-to", f"{t1:.3f}"]
    cmd += ["-i", path, "-vn", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"]
    return np.frombuffer(subprocess.run(cmd, capture_output=True).stdout, dtype=np.float32).copy()


def speech_rms_db(x):
    fr = x[: len(x) // 960 * 960].reshape(-1, 960)
    r = np.sqrt((fr ** 2).mean(1) + 1e-12)
    top = np.sort(r)[len(r) // 2:]
    return 20 * np.log10(top.mean() + 1e-12)


def words_sony(clip, t0, t1):
    d = json.load(open(f"{P}/transcripts/{clip}.json", encoding="utf8"))
    return [dict(word=w["word"].strip(), start=w["start"] - t0, end=w["end"] - t0) for w in d["words"]
            if w["start"] >= t0 - 0.05 and w["start"] < t1 - 0.05]


def build_voice():
    """Returns voice (np), pieces [{id, t0, t1, words:[{word,t,end}], src map}]"""
    out, pieces, t = [], [], 0.0
    fade = int(0.008 * SR)
    for pid, kind, clip, a, b, gap in PIECES:
        if kind == "sony":
            wav = f"{WORK}/{pid}.wav"
            if not os.path.exists(wav):
                raw = f"{WORK}/{pid}_raw.wav"
                run(["ffmpeg", "-v", "error", "-y", "-ss", f"{a:.3f}", "-to", f"{b:.3f}", "-i", f"{SRC}/{clip}.MP4",
                     "-vn", "-ac", "1", "-ar", str(SR), raw])
                dp = f"{SYS}/tools/venv-dpdfnet/Scripts/python.exe"
                try:
                    run([dp, f"{SYS}/scripts/dpdfnet-clean.py", raw, wav, "12"])
                except SystemExit as e:
                    print("  DPDFNet failed, raw audio kept:", str(e)[-200:]); os.replace(raw, wav)
            x = decode(wav)
            words = [dict(word=w["word"], t=w["start"], end=w["end"]) for w in words_sony(clip, a, b)]
            segs = [(0.0, len(x) / SR)]
        else:
            meta = json.load(open(f"{P}/vo/tal-voice/{pid}.json", encoding="utf8"))
            full = decode(meta["audio"] if os.path.isabs(meta["audio"]) else f"{SYS}/{meta['audio']}")
            ws = meta["words"]
            mg = VO_MIN_GAP.get(pid, {})
            segs, words, cur = [], [], 0.0
            s0 = max(0.0, ws[0]["start"] - 0.03)
            # walk the gaps: cap long ones, stretch the ones marked as breaths
            pieces_audio = []
            seg_start = s0
            shift = -s0   # output time = src time + shift
            for i, w in enumerate(ws):
                words.append(dict(word=w["word"], t=w["start"] + shift, end=w["end"] + shift))
                if i + 1 < len(ws):
                    nxt = ws[i + 1]
                    g = nxt["start"] - w["end"]
                    want = mg.get(nxt["word"])
                    if want and g < want:
                        pieces_audio.append(("src", seg_start, nxt["start"] - 0.01))
                        pieces_audio.append(("sil", want - g))
                        shift += want - g
                        seg_start = nxt["start"] - 0.01
                    elif want and g > want:
                        cut_a = w["end"] + want / 2; cut_b = nxt["start"] - want / 2
                        pieces_audio.append(("src", seg_start, cut_a))
                        shift -= (cut_b - cut_a)
                        seg_start = cut_b
                    elif g > 0.42:
                        cut_a, cut_b = w["end"] + 0.12, nxt["start"] - 0.12
                        pieces_audio.append(("src", seg_start, cut_a))
                        shift -= (cut_b - cut_a)
                        seg_start = cut_b
            pieces_audio.append(("src", seg_start, min(len(full) / SR, ws[-1]["end"] + 0.25)))
            parts = []
            for pa in pieces_audio:
                if pa[0] == "sil":
                    parts.append(np.zeros(int(pa[1] * SR), np.float32))
                else:
                    seg = full[int(pa[1] * SR): int(pa[2] * SR)].copy()
                    if len(seg) > 2 * fade:
                        seg[:fade] *= np.linspace(0, 1, fade); seg[-fade:] *= np.linspace(1, 0, fade)
                    parts.append(seg)
            x = np.concatenate(parts)
        # every piece fades in/out (Tal 2026-12-10 "glitches"): an unfaded join is a click / hard drop-out
        ef = int(0.012 * SR)
        if len(x) > 4 * ef:
            x = x.copy(); x[:ef] *= np.linspace(0, 1, ef); x[-ef:] *= np.linspace(1, 0, ef)
        # level: speech RMS to -20 dBFS
        x = x * (10 ** ((-20 - speech_rms_db(x)) / 20))
        pieces.append(dict(id=pid, kind=kind, clip=clip, a=a, t0=t, t1=t + len(x) / SR,
                           words=[dict(word=w["word"], t=t + w["t"], end=t + w["end"]) for w in words]))
        out.append(x)
        t += len(x) / SR
        if gap:
            out.append(np.zeros(int(gap * SR), np.float32)); t += gap
    pieces.append(dict(id="END", kind="card", t0=t, t1=t + END_CARD, words=[]))
    out.append(np.zeros(int(END_CARD * SR), np.float32))
    return np.concatenate(out), pieces


def anchor(pieces, at):
    pid, key = at[0], at[1]
    occ = at[2] if len(at) > 2 else 1
    p = next(p for p in pieces if p["id"] == pid)
    if key == "start":
        return p["t0"], p
    n = 0
    for w in p["words"]:
        if w["word"].strip(".,?!") == key.strip(".,?!") or w["word"] == key:
            n += 1
            if n == occ:
                return w["t"], p
    raise SystemExit(f"anchor not found: {at} in {[w['word'] for w in p['words']]}")


def timeline():
    voice, pieces = build_voice()
    total = len(voice) / SR
    shots = []
    for s in SHOTS:
        t, p = anchor(pieces, s["at"])
        t = t if s["at"][1] == "start" else max(p["t0"], t - 2 / FPS)
        shots.append(dict(s, t=round(t * FPS) / FPS, piece=p["id"]))
    shots.sort(key=lambda s: s["t"])
    for i, s in enumerate(shots):
        s["end"] = shots[i + 1]["t"] if i + 1 < len(shots) else round(total * FPS) / FPS
        s["dur"] = round(s["end"] - s["t"], 4)
        if s.get("sync"):
            p = next(p for p in pieces if p["id"] == s["piece"])
            s["inp"] = p["a"] + (s["t"] - p["t0"])
    titles = []
    for tt in TITLES:
        t, p = anchor(pieces, tt["at"])
        titles.append(dict(tt, t=t - 0.03))
    overlays = []
    for o in OVERLAYS:
        a, _ = anchor(pieces, o["at"]); b, _ = anchor(pieces, o["until"])
        overlays.append(dict(o, t=a - 2 / FPS, end=b - 2 / FPS))
    return voice, pieces, shots, titles, total, overlays


def cmd_plan():
    voice, pieces, shots, titles, total, overlays = timeline()
    np.save(f"{WORK}/voice.npy", voice)
    json.dump(dict(pieces=pieces, shots=shots, titles=titles, total=total, overlays=overlays), open(f"{P}/timeline.json", "w"), indent=1)
    short = [s for s in shots if s["dur"] < 1.2]
    for s in shots:
        src = s.get("yt") or s.get("sony")
        print(f"{s['t']:7.2f} {s['dur']:5.2f}  {src:12s} @{s['inp']:8.2f}  {s.get('trans','')}{'  <1.2s!' if s['dur'] < 1.2 else ''}")
    print(f"total {total:.2f}s, {len(shots)} shots = {len(shots) / total * 60:.1f} cuts/min, median "
          f"{sorted(s['dur'] for s in shots)[len(shots) // 2]:.2f}s, under 1.2s: {len(short)}")


def yt_file(s):
    return f"{YT}/{s['yt']}_{int(s['inp'] * 10)}.mp4"


def cmd_fetch():
    tl = json.load(open(f"{P}/timeline.json"))
    for s in tl["shots"]:
        if "yt" not in s: continue
        f = yt_file(s)
        if os.path.exists(f): continue
        a, b = s["inp"], s["inp"] + s["dur"] + 0.6
        r = subprocess.run([f"{SYS}/bin/yt-dlp.exe", "-q", "--no-warnings", "-f", "bv*[height<=1080][ext=mp4]/bv*[height<=1080]/136/134",
                            "--download-sections", f"*{a:.2f}-{b:.2f}", "-o", f, "--", f"https://www.youtube.com/watch?v={s['yt']}"],
                           capture_output=True, text=True)
        ok = os.path.exists(f)
        print(s["yt"], a, "ok" if ok else "FAILED " + r.stderr[-200:])


def render_shot(i, s, out):
    n = max(1, round(s["dur"] * FPS))
    z0, z1 = s.get("z", (1.0, 1.0))
    fx, fy = s.get("fx", 0.5), s.get("fy", 0.5)
    pre = []
    if "sony" in s:
        inp = ["-ss", f"{s['inp']:.3f}", "-i", f"{SRC}/{s['sony']}.MP4"]
        sw, sh = 2160, 3840
        pre = ["lut3d=file=lut.cube"]
    else:
        f = yt_file(s)
        if not os.path.exists(f):
            f = f"{MEDIA}/yt360/{s['yt']}.mp4"
            inp = ["-ss", f"{s['inp']:.3f}", "-i", f]
        else:
            inp = ["-i", f]
        pr = json.loads(run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height",
                             "-of", "json", f]).stdout)["streams"][0]
        sw, sh = pr["width"], pr["height"]
    zmin = min(z0, z1)
    # base cover at zmin, rendered 2x oversampled so the zoompan is smooth
    k = max(W / sw, H / sh) * zmin
    bw, bh = int(math.ceil(sw * k / 2) * 2), int(math.ceil(sh * k / 2) * 2)
    cx, cy = int((bw - W) * fx), int((bh - H) * fy)
    cw, ch = W, H
    fl = [f"fps={FPS}"]
    if "sony" in s:
        fl += [f"scale={bw}:{bh}:flags=bicubic"] + pre
    else:
        fl += [f"scale={bw}:{bh}:flags=lanczos"]
    fl += [f"crop={cw}:{ch}:{max(0, cx)}:{max(0, cy)}", f"scale={W * 2}:{H * 2}:flags=lanczos"]
    za, zb = z0 / zmin, z1 / zmin
    fl += [f"zoompan=z='{za}+({zb}-{za})*on/{max(1, n - 1)}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s={W}x{H}:fps={FPS}"]
    tr = s.get("trans")
    if tr == "whip":
        fl += ["avgblur=sizeX=70:sizeY=1:enable='lt(n,3)'"]
    fl += ["format=yuv420p"]
    vf = ",".join(fl)
    if tr in ("leak", "flash"):
        col = "0xFFB070" if tr == "leak" else "0xFFFFFF"
        d = 0.30 if tr == "leak" else 0.16
        vf = (f"[0:v]{vf},format=gbrp[b];color=c={col}:s={W}x{H}:r={FPS}:d={d},format=gbrp,fade=t=out:st=0:d={d}[l];"
              f"[b][l]blend=all_mode=screen:shortest=0:eof_action=pass,format=yuv420p")
        args = ["-filter_complex", vf]
    else:
        args = ["-vf", vf]
    run(["ffmpeg", "-v", "error", "-y"] + inp + args + ["-frames:v", str(n), "-an", "-c:v", "libx264", "-preset", "veryfast",
         "-crf", "17", "-pix_fmt", "yuv420p", "-color_range", "tv", "-r", str(FPS), out], cwd=WORK)
    return n


def ass_time(t):
    t = max(0, t); h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60
    return f"{h}:{m:02d}:{s:05.2f}"


def build_ass(pieces, titles, total, overlays=()):
    hdr = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}
WrapStyle: 2

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,Oswald,132,&H00FFFFFF,&H00FFFFFF,&H00000000,&H80000000,1,0,0,0,100,100,1,0,1,7,4,2,60,60,560,1
Style: Big,Anton,200,&H00FFFFFF,&H00FFFFFF,&H00141414,&H90000000,0,0,0,0,100,100,2,0,1,6,8,5,40,40,0,1
Style: Lead,Oswald,92,&H00FFFFFF,&H00FFFFFF,&H00000000,&H80000000,1,0,0,0,100,100,2,0,1,4,3,5,40,40,0,1
Style: Card,Anton,112,&H00FFFFFF,&H00FFFFFF,&H00000000,&H80000000,0,0,0,0,100,100,2,0,1,6,4,5,60,60,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    ev = []
    busy = [(o["t"], o["end"]) for o in overlays]
    for tt in titles:
        a, b = tt["t"], tt["t"] + tt["dur"]
        busy.append((a, b))
        y = 1010 if tt.get("small") else 800
        big = tt["big"]
        size = 290 if len(big) <= 8 else (215 if len(big) <= 12 else 165)
        if tt.get("small"): size = 170
        col = GOLD if tt["color"] == "gold" else "&H00FFFFFF&"
        pop = "{\\fad(50,90)\\fscx60\\fscy60\\t(0,140,\\fscx104\\fscy104)\\t(140,220,\\fscx100\\fscy100)}"
        ev.append(f"Dialogue: 2,{ass_time(a)},{ass_time(b)},Big,,0,0,0,,{{\\pos(540,{y})\\fs{size}\\c{col}}}{pop}{big}")
        if tt["lead"]:
            ev.append(f"Dialogue: 2,{ass_time(a)},{ass_time(b)},Lead,,0,0,0,,{{\\pos(540,{y - size // 2 - 62})\\fad(50,90)}}{tt['lead']}")
    # captions: 1-3 words, break on punctuation, hidden under titles
    words = [w for p in pieces for w in p["words"]]
    groups, cur = [], []
    for w in words:
        cur.append(w)
        if len(cur) == 3 or re.search(r"[.,?!]$", w["word"]) or (len(" ".join(x["word"] for x in cur)) > 13):
            groups.append(cur); cur = []
    if cur: groups.append(cur)
    for i, g in enumerate(groups):
        a = g[0]["t"]
        nxt = groups[i + 1][0]["t"] if i + 1 < len(groups) else total
        b = min(nxt, g[-1]["end"] + 0.35)
        if b - a < 0.25: b = a + 0.25
        ov = sum(max(0, min(b, y) - max(a, x)) for x, y in busy)
        if ov > 0.4 * (b - a): continue
        clean = lambda t: re.sub(r"[.,!]", "", t.upper()).replace("...", "")
        for k, w in enumerate(g):
            ka = max(a, w["t"]) if k else a
            kb = g[k + 1]["t"] if k + 1 < len(g) else b
            if kb - ka < 0.04: continue
            txt = clean(" ".join(x["word"] for x in g[: k + 1]))
            fx = r"{\fscx70\fscy70\t(0,70,\fscx108\fscy108)\t(70,130,\fscx100\fscy100)}" if k == 0 else ""
            ev.append(f"Dialogue: 1,{ass_time(ka)},{ass_time(kb)},Cap,,0,0,0,,{fx}{txt}")
    end = next(p for p in pieces if p["id"] == "END")
    ev.append(f"Dialogue: 2,{ass_time(end['t0'] + 0.15)},{ass_time(total)},Card,,0,0,0,,{{\\pos(540,900)\\fad(120,0)}}{CARD}")
    open(f"{WORK}/subs.ass", "w", encoding="utf8").write(hdr + "\n".join(ev) + "\n")


def movavg(x, k):
    c = np.concatenate([[0.0], np.cumsum(x, dtype=np.float64)])
    h = k // 2
    i = np.clip(np.arange(len(x)) + h + 1, 0, len(x)); j = np.clip(np.arange(len(x)) - (k - h) + 1, 0, len(x))
    return ((c[i] - c[j]) / k).astype(np.float32)


def mix_audio(voice, pieces, shots, titles, total, overlays=()):
    n = int(total * SR)
    v = np.zeros(n, np.float32); v[:min(n, len(voice))] = voice[:n]
    # music bed: ducked by the voice envelope (15-20 dB under the voice while he speaks)
    m = decode(MUSIC)
    if len(m) < n: m = np.tile(m, n // len(m) + 1)
    m = m[:n] * (10 ** ((-20 - speech_rms_db(m[:n])) / 20))
    env = np.abs(v)
    win = int(0.25 * SR)
    env = movavg(env, win)
    speaking = np.clip((20 * np.log10(env + 1e-9) + 50) / 12, 0, 1)
    # smooth attack/release
    k = int(0.3 * SR); speaking = movavg(speaking, k)
    gain_db = -17 + (-1 * speaking) * 0 - speaking * 3   # -17 dB gaps, -20 dB under speech
    m = m * (10 ** (gain_db / 20))
    fx = np.zeros(n, np.float32)

    def add(name, t, db):
        s = decode(f"{SFX}/{name}.wav")
        s = s * (10 ** ((db - speech_rms_db(s)) / 20))
        i = int(t * SR); j = min(n, i + len(s))
        if i < n: fx[i:j] += s[: j - i]
    sony_ids = {p["id"] for p in pieces if p["kind"] == "sony"}
    for s in shots:
        tr = s.get("trans")
        if tr == "leak": add("whoosh", s["t"] - 0.25, -27)
        elif tr == "whip": add("whoosh-short", s["t"] - 0.08, -27)
        elif tr == "flash": add("flashpop", s["t"] - 0.02, -29)
        elif s["piece"] not in sony_ids and "yt" in s: add("swish", s["t"] - 0.06, -33)
    for tt in titles:
        add("impact" if tt.get("hit") else "pop", tt["t"], -27 if tt.get("hit") else -31)
    for o in overlays: add("paper" if os.path.exists(f"{SFX}/paper.wav") else "pop", o["t"], -29)
    xm = next(p for p in pieces if p["id"] == "v07")
    add("riser", xm["t0"] - 1.6, -31)
    # music: low under the hook, out for 0.4 s, back in hard on "Welcome to Nazareth"
    w0 = next(p for p in pieces if p["id"] == "v01")["t0"]
    env_m = np.ones(n, np.float32)
    i0 = int((w0 - 0.45) * SR); i1 = int(w0 * SR)
    env_m[: i0] = 10 ** (-5 / 20); env_m[i0:i1] = 0.0
    m = m * env_m
    mix = v + m + fx
    for nm, arr in (("voice", v), ("music", m), ("sfx", fx)):   # stems, for click hunting
        np.stack([arr, arr], 1).astype(np.float32).tofile(f"{WORK}/stem_{nm}.f32")
    st = np.stack([mix, mix], 1).astype(np.float32)
    st.tofile(f"{WORK}/mix.f32")


def cmd_render():
    tl = json.load(open(f"{P}/timeline.json"))
    voice = np.load(f"{WORK}/voice.npy")
    pieces, shots, titles, total = tl["pieces"], tl["shots"], tl["titles"], tl["total"]
    overlays = tl.get("overlays", [])
    lst = []
    for i, s in enumerate(shots):
        out = f"{WORK}/seg_{i:03d}.mp4"
        key = json.dumps({k: s.get(k) for k in ("yt", "sony", "inp", "dur", "z", "fx", "fy", "trans")}, sort_keys=True)
        kf = out + ".key"
        if not (os.path.exists(out) and os.path.exists(kf) and open(kf).read() == key):
            render_shot(i, s, out); open(kf, "w").write(key)
            print(f"  seg {i:02d}/{len(shots)} {s.get('yt') or s.get('sony')} {s['dur']:.2f}s", flush=True)
        lst.append(f"file 'seg_{i:03d}.mp4'")
    open(f"{WORK}/concat.txt", "w").write("\n".join(lst) + "\n")
    run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", "concat.txt", "-c", "copy", "video.mp4"], cwd=WORK)
    build_ass(pieces, titles, total, overlays)
    mix_audio(voice, pieces, shots, titles, total, overlays)
    out = f"{P}/NAZARETH_V1_RAW.mp4"
    ins, fc, last = [], [f"[0:v]{GRADE}[g0]"], "g0"
    for k, o in enumerate(overlays):
        ins += ["-framerate", str(FPS), "-loop", "1", "-t", f"{total:.3f}", "-i", f"{P}/{o['png']}"]
        a, b = o["t"], o["end"]
        fc.append(f"[{k + 2}:v]format=rgba,fade=t=in:st={a:.3f}:d=0.15:alpha=1,fade=t=out:st={b - 0.1:.3f}:d=0.1:alpha=1[o{k}]")
        fc.append(f"[{last}][o{k}]overlay=0:0:enable='between(t,{a:.3f},{b:.3f})'[g{k + 1}]"); last = f"g{k + 1}"
    fc.append(f"[{last}]subtitles=subs.ass:fontsdir=fonts[v]")
    # video and audio in separate passes: one graph with looped image inputs dropped ~3 s of audio (V1 test, 2026-12-10)
    run(["ffmpeg", "-v", "error", "-y", "-i", "video.mp4", "-f", "lavfi", "-i", "anullsrc"] + ins +
        ["-filter_complex", ";".join(fc), "-map", "[v]", "-an", "-t", f"{total:.3f}", "-c:v", "libx264", "-preset", "medium",
         "-crf", "16", "-pix_fmt", "yuv420p", "-color_range", "tv", "-colorspace", "bt709", "-color_primaries", "bt709",
         "-color_trc", "bt709", "vfinal.mp4"], cwd=WORK)
    run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "mix.f32",
         "-af", "loudnorm=I=-14:TP=-1.5:LRA=9", "-ar", "48000", "-c:a", "pcm_s16le", "afinal.wav"], cwd=WORK)
    run(["ffmpeg", "-v", "error", "-y", "-i", "vfinal.mp4", "-i", "afinal.wav", "-map", "0:v", "-map", "1:a", "-c:v", "copy",
         "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-t", f"{total:.3f}", out], cwd=WORK)
    print("wrote", out)


if __name__ == "__main__":
    {"plan": cmd_plan, "fetch": cmd_fetch, "render": cmd_render}[sys.argv[1]]()
