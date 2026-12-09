# MUSIC SHAPE for the AI story / AI explainer reels (2026-12-05). Gives the flat music bed a SHAPE, as measured in 13 reference reels
# (skills/tal-video-editor/formats/ai-explainer.md 0.7 and 4b.5): the bed drops out for 0.3-0.5 s before the turn or for a whole
# section, stops dead before a key line, comes back +3 dB on the climax, thins for a section, and a 40-80 Hz sub-drop sits under every
# number/card and the name reveal.
#
# RUN inside a version folder AFTER engine.py and BEFORE the render (build1.sh and queue.sh call it for you when story.py has cues):
#     python ../../ai-story-kit/musicshape.py            # shape (or restore) the bed
#     python ../../ai-story-kit/musicshape.py --dry      # print the resolved cue times, write nothing
# It rewrites the file the composition plays (<audio id="music"> in index.html; engine.py points it at sfx/music_lo.wav). The first
# run keeps the original as sfx/music_lo_flat.wav and every later run starts again from that copy, so it is reversible and re-running
# never stacks. No cues -> the flat bed is put back byte-identical (or, if never shaped, the file is not touched at all). If the bed is
# replaced (pickmusic.py / music.py run again), the new file becomes the new flat copy. sfx/music_shape.json records what was done.
#
# CUES, in story.py (all optional):
#     MUSIC_CUES = [
#         ("gap",    "t4"),                 # 0.4 s of silence right BEFORE t4 starts (the breath before the turn); ("gap", "t4", 0.3)
#         ("drop",   "n4", "n5.end"),       # music out for a whole section, back at the second point; ("drop", A, B, 3) = back +3 dB
#         ("cut",    "n6@why+0.3"),         # music stops dead and stays off (the key line plays in silence) ...
#         ("return", "t4.end", 3),          # ... until here, back +3 dB from here on (default +3)
#         ("level",  "n2", -4),             # bed level from here on, dB against the flat file (0 = as picked)
#         ("thin",   "n2", "n3.end"),       # drums/bed out for a section: the bed low-passed at 450 Hz, -5 dB, cross-faded in and out
#         ("sub",    "n5@2019"),            # a 2.6 s 80 -> 40 Hz sub-drop, peak -18 dBFS (numbers, cards)
#         ("boom",   "n2@Thaha"),           # a kick + sub boom, peak -14 dBFS (the name reveal)
#         ("ding",   "n5@2019"),            # a notification ding (sfx/mg_chime.wav) on a count
#         ("riser",  "t4", 1.5),            # a 1.5 s noise+tone riser that ENDS on the anchor (or where a silence starts inside it), peak -15 dBFS (2026-12-05 audit,
#                                           # DgGWaDZRkwD 47-48.5 s before the wall); pair it with ("gap", "t4") or ("cut", ...)
#     ]
#     MUSIC_AUTO = True                     # also a sub-drop under every shot flagged num: / card: / count: (on the moment the number or
#                                           # card lands) and under the big gold key words; at most one per 2 s, none inside a silence
# WHERE a cue lands (an anchor): "n5" = start of n5's speech, "n5.end" = its last word ends, "n5.slot" = its slot ends (speech + gap),
# "n5@why" = the onset of the first word "why" in n5 (words.json), any of them + or - seconds ("t4-0.2", "n5@2019+0.1"),
# or a plain number of seconds (12.5). Segment names are the ones in SEQ, plus "end" (the end hold).
# Fades: silences go out over 50 ms (30 ms for "cut") and come back over 40 ms; levels ramp over 80 ms; every one-shot has a soft
# attack and a faded tail. Never a click.
import sys, os, re, json, wave, shutil, hashlib, subprocess
import numpy as np

DRY = "--dry" in sys.argv
sys.path.insert(0, os.getcwd())
import story as S

CUES = list(getattr(S, "MUSIC_CUES", []) or [])
AUTO = bool(getattr(S, "MUSIC_AUTO", False))
LOOK, CAPLOOK = getattr(S, "LOOK", ""), getattr(S, "CAPLOOK", "")


def md5(p):
    return hashlib.md5(open(p, "rb").read()).hexdigest()


MUSIC = "sfx/music_lo.wav"
if os.path.exists("index.html"):          # the file the composition really plays
    m_ = re.search(r'<audio id="music"[^>]*src="([^"]+)"', open("index.html", encoding="utf-8").read())
    if m_:
        MUSIC = m_.group(1)
FLAT = re.sub(r"\.wav$", "", MUSIC) + "_flat.wav"
STATE = os.path.join(os.path.dirname(MUSIC) or ".", "music_shape.json")
assert os.path.exists(MUSIC), f"musicshape: {MUSIC} not found"
state = json.load(open(STATE, encoding="utf-8")) if os.path.exists(STATE) else {}

# which file is the flat bed: the kept copy, unless the bed was replaced since the last shape
if os.path.exists(FLAT):
    cur = md5(MUSIC)
    if cur not in (state.get("out_md5"), md5(FLAT)) and state:
        if not DRY:
            shutil.copyfile(MUSIC, FLAT)          # a new bed was picked: it becomes the flat copy
        print("musicshape: the bed was replaced since the last shape; new flat copy kept")
elif not CUES and not AUTO:
    print("musicshape: no MUSIC_CUES / MUSIC_AUTO in story.py - music untouched")
    sys.exit(0)
elif not DRY:
    shutil.copyfile(MUSIC, FLAT)

if not CUES and not AUTO:          # cues were removed: put the flat bed back exactly
    if not DRY:
        shutil.copyfile(FLAT, MUSIC)
        json.dump({"flat_md5": md5(FLAT), "out_md5": md5(MUSIC), "cues": []}, open(STATE, "w", encoding="utf-8"), indent=1)
    print("musicshape: no cues - flat bed restored")
    sys.exit(0)

TL = json.load(open("timeline.json", encoding="utf-8"))
T, SHOTS, CAPS = TL["T"], TL["shots"], TL["caps"]
WORDS = {s["seg"]: s["words"] for s in json.load(open("words.json", encoding="utf-8"))} if os.path.exists("words.json") else {}
norm = lambda w: re.sub(r"[^0-9a-z]", "", w.lower())


def at(a):
    """an anchor -> seconds on the film's timeline"""
    if isinstance(a, (int, float)):
        return float(a)
    s, off = a.strip(), 0.0
    m = re.match(r"^(.*?)([+-]\d+(?:\.\d+)?)$", s)
    if m and m.group(1) and not m.group(1).endswith("@"):
        s, off = m.group(1), float(m.group(2))
    if "@" in s:
        seg, w = s.split("@", 1)
        assert seg in T, f"musicshape: no segment '{seg}' (anchor '{a}'); segments: {', '.join(T)}"
        hit = next((x["start"] for x in WORDS.get(seg, []) if norm(x["word"]) == norm(w)), None)
        assert hit is not None, f"musicshape: no word '{w}' in {seg} (anchor '{a}'); words: {' '.join(x['word'] for x in WORDS.get(seg, []))}"
        return T[seg][0] + hit + off
    seg, part = (s.rsplit(".", 1) + [""])[:2] if re.search(r"\.(end|slot)$", s) else (s, "")
    assert seg in T, f"musicshape: no segment '{seg}' (anchor '{a}'); segments: {', '.join(T)}"
    return T[seg][{"": 0, "end": 1, "slot": 2}[part]] + off


# ---- read the flat bed
w = wave.open(FLAT if os.path.exists(FLAT) else MUSIC, "rb")
SR, CH, SW, N = w.getframerate(), w.getnchannels(), w.getsampwidth(), w.getnframes()
assert SW == 2, "musicshape: the bed must be 16-bit PCM (pickmusic.py writes it that way)"
bed = np.frombuffer(w.readframes(N), dtype="<i2").astype(np.float64).reshape(-1, CH) / 32768.0
w.close()
t = np.arange(N) / SR


def s2(r):          # raised-cosine 0..1
    return np.sin(np.clip(r, 0, 1) * np.pi / 2) ** 2


def hole(A, B, fo, fi):          # 1 outside [A, B], 0 inside, fade out BEFORE A and in AFTER B, so the window itself is silent
    return 1 - (1 - s2((A - t) / fo)) * (1 - s2((t - B) / fi))


# ---- resolve the cues
mute = np.ones(N)
levels, thins, shots_, log, holes = [], [], [], [], []
open_cut = None
for c in CUES:
    v, args = c[0], c[1:]
    if v == "gap":
        B = at(args[0]); A = B - (float(args[1]) if len(args) > 1 else 0.4)
        holes.append((A, B, 0.05, 0.04)); log.append(f"gap     {A:6.2f}-{B:6.2f}  silent")
    elif v == "drop":
        A, B = at(args[0]), at(args[1])
        holes.append((A, B, 0.05, 0.04)); log.append(f"drop    {A:6.2f}-{B:6.2f}  silent")
        if len(args) > 2:
            levels.append((B, float(args[2]))); log.append(f"level   {B:6.2f}-        {float(args[2]):+.1f} dB (on the return)")
    elif v == "cut":
        open_cut = at(args[0]); log.append(f"cut     {open_cut:6.2f}  stops dead")
    elif v == "return":
        B, db = at(args[0]), float(args[1]) if len(args) > 1 else 3.0
        if open_cut is not None:
            holes.append((open_cut, B, 0.03, 0.04)); log.append(f"        {open_cut:6.2f}-{B:6.2f}  silent")
            open_cut = None
        levels.append((B, db)); log.append(f"return  {B:6.2f}-        {db:+.1f} dB")
    elif v == "level":
        A, db = at(args[0]), float(args[1])
        levels.append((A, db)); log.append(f"level   {A:6.2f}-        {db:+.1f} dB")
    elif v == "thin":
        A, B = at(args[0]), at(args[1])
        thins.append((A, B)); log.append(f"thin    {A:6.2f}-{B:6.2f}  low-passed")
    elif v in ("sub", "boom", "ding"):
        shots_.append((at(args[0]), v, True))
    elif v == "riser":          # 2026-12-05 audit: ends ON the anchor
        L_ = float(args[1]) if len(args) > 1 else 1.5
        shots_.append((at(args[0]) - L_, f"riser{L_:.2f}", True)); log.append(f"riser   {at(args[0]) - L_:6.2f}-{at(args[0]):6.2f}  rising into the anchor")
    else:
        raise SystemExit(f"musicshape: unknown cue '{v}' in {c} (gap drop cut return level thin sub boom ding riser)")
if open_cut is not None:          # a cut with no return: off to the end
    holes.append((open_cut, t[-1] + 1, 0.03, 0.04)); log.append(f"        {open_cut:6.2f}-end     silent")
for A, B, fo, fi in holes:
    mute *= hole(A, B, fo, fi)


def silent(x):
    return any(A - 0.05 <= x <= B + 0.04 for A, B, _, _ in holes)


if AUTO:          # a sub-drop on the moment each number / card lands, and under the big gold key words
    auto = []
    for st, en, k, ref, x, flags, seg in SHOTS:
        d = en - st
        if "num:" in flags: auto.append((st + 0.10, "num"))
        elif "count:" in flags: auto.append((st + 0.12, "count"))
        elif "card:" in flags: auto.append((st + min(0.45, d * 0.35), "card"))
    last = -9.0
    for a, txt, seg, key, *_ in CAPS:          # engine.py's rule for which key words become the big word
        if key is None or 'class="k"' not in txt:
            continue
        gap_ = 0.8 if (LOOK == "deploy" and CAPLOOK == "arno") else 3.5
        if txt.startswith("⁣") or key - last >= gap_:
            last = key
            auto.append((max(a, key), "key"))
    taken = [x for x, v_, _ in shots_ if not v_.startswith("riser")]          # a riser never pushes an auto sub-drop away
    for x, why in sorted(auto, key=lambda e: (e[1] == "key", e[0])):          # numbers and cards first, then key words
        if silent(x) or any(abs(x - y) < (4.0 if why == "key" else 1.5) for y in taken):
            continue
        taken.append(x); shots_.append((x, "sub", False)); log.append(f"sub     {x:6.2f}  auto ({why})")
for x, v, manual in shots_:
    if manual and not v.startswith("riser"): log.append(f"{v:7s} {x:6.2f}")

# ---- level curve (dB keyframes, 80 ms ramps), thin cross-fades
lv_t, lv_db, cur = [0.0], [0.0], 0.0
for x, db in sorted(levels):
    lv_t += [x, x + 0.08]; lv_db += [cur, db]; cur = db
gain = 10 ** (np.interp(t, lv_t, lv_db) / 20)
out = bed.copy()
if thins:
    raw = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", FLAT if os.path.exists(FLAT) else MUSIC, "-af", "lowpass=f=450:p=2,lowpass=f=450:p=2,volume=-5dB",
                          "-f", "s16le", "-ac", str(CH), "-ar", str(SR), "-"], capture_output=True, check=True).stdout
    thin = np.frombuffer(raw, dtype="<i2").astype(np.float64).reshape(-1, CH)[:N] / 32768.0
    thin = np.vstack([thin, np.zeros((N - len(thin), CH))]) if len(thin) < N else thin
    wt = np.zeros(N)
    for A, B in thins:
        wt = np.maximum(wt, 1 - hole(A, B, 0.08, 0.08))          # 0 outside, 1 inside, 80 ms cross-fades
    out = out * (1 - wt)[:, None] + thin * wt[:, None]
out *= (gain * mute)[:, None]


# ---- one-shots (synthetic, deterministic), added after the envelope so a sub plays even on the first frame of a return
def sub_drop():
    n = int(2.6 * SR); u = np.arange(n) / SR
    f = 40 + 40 * np.exp(-u / 0.55)                         # 80 Hz gliding down to 40 Hz
    y = np.sin(2 * np.pi * np.cumsum(f) / SR)
    env = s2(u / 0.015) * np.exp(-u / 1.1) * s2((2.6 - u) / 0.25)
    y = np.tanh(1.6 * y * env) / np.tanh(1.6)                # a touch of warmth so phones hear the 2nd harmonic
    return y / np.abs(y).max() * 10 ** (-18 / 20)


def boom():
    n = int(2.0 * SR); u = np.arange(n) / SR
    f = 45 + 115 * np.exp(-u / 0.045)                        # kick: 160 Hz falling fast to a 45 Hz tail
    y = np.sin(2 * np.pi * np.cumsum(f) / SR) * s2(u / 0.003) * np.exp(-u / 0.75) * s2((2.0 - u) / 0.2)
    return y / np.abs(y).max() * 10 ** (-14 / 20)


def ding():
    p = os.path.join(os.path.dirname(MUSIC) or ".", "mg_chime.wav")
    if os.path.exists(p):
        r = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", p, "-f", "s16le", "-ac", "1", "-ar", str(SR), "-"], capture_output=True, check=True).stdout
        y = np.frombuffer(r, dtype="<i2").astype(np.float64) / 32768.0
    else:
        u = np.arange(int(0.9 * SR)) / SR
        y = (np.sin(2 * np.pi * 1568 * u) + 0.5 * np.sin(2 * np.pi * 2093 * u)) * s2(u / 0.004) * np.exp(-u / 0.28) * 0.15
    return y * s2((len(y) / SR - np.arange(len(y)) / SR) / 0.03)


def riser(L):          # deterministic: seeded noise high-passed by differencing + a tone gliding 220 -> 880 Hz, swelling exponentially, cut clean at the end
    n = int(L * SR); u = np.arange(n) / SR
    nz = np.random.default_rng(7).standard_normal(n)
    nz = np.diff(np.concatenate([[0.0], nz])) * 0.5
    f = 220 * 4 ** (u / L)
    y = 0.6 * nz + 0.5 * np.sin(2 * np.pi * np.cumsum(f) / SR)
    env = (np.exp(3.2 * u / L) - 1) / (np.exp(3.2) - 1) * s2((L - u) / 0.02)
    y = y * env
    return y / np.abs(y).max() * 10 ** (-15 / 20)


GEN = {"sub": sub_drop(), "boom": boom(), "ding": ding()}
for x, v, _ in shots_:
    if v not in GEN and v.startswith("riser"):
        GEN[v] = riser(float(v[5:]))
    if v.startswith("riser"):          # its loudest moment is its END: if a silence (gap/cut/drop) starts inside it, end the riser there instead
        e_ = x + float(v[5:])
        A_ = min([A for A, B, fo, fi in holes if x < A < e_ + 0.01] or [e_])
        x -= e_ - A_ + (0.05 if A_ < e_ else 0)
    i0 = int(round(x * SR))
    if i0 >= N or i0 < 0:
        continue
    y = GEN[v][: N - i0].copy()
    for A, B, fo, fi in holes:          # a tail never rings into a silence that starts after it (one asked for INSIDE a silence still plays)
        if A > x + 0.01:
            y *= hole(A, B, fo, fi)[i0:i0 + len(y)]
    out[i0:i0 + len(y)] += y[:, None]
log.sort(key=lambda s: float(re.search(r"-?\d+\.\d+", s[8:]).group()) if re.search(r"-?\d+\.\d+", s[8:]) else 0)

for line in log:
    print("  " + line)
peak = np.abs(out).max()
clipped = int((np.abs(out) >= 1.0).sum())
if DRY:
    print(f"musicshape --dry: {len(log)} events, peak would be {20 * np.log10(max(peak, 1e-9)):.1f} dBFS - nothing written")
    sys.exit(0)
pcm = (np.clip(np.round(out * 32768.0), -32768, 32767)).astype("<i2")
w = wave.open(MUSIC, "wb")
w.setnchannels(CH); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes()); w.close()
json.dump({"flat_md5": md5(FLAT), "out_md5": md5(MUSIC), "cues": [list(c) for c in CUES], "auto": AUTO},
          open(STATE, "w", encoding="utf-8"), indent=1)
print(f"musicshape: {MUSIC} shaped ({len(log)} events), peak {20 * np.log10(max(peak, 1e-9)):.1f} dBFS, {clipped} samples clipped; flat copy {FLAT}")


def speechband(p):          # 200 Hz - 5 kHz, mono, as numpy: where the bed can mask the voice (a sub-drop cannot)
    r = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", p, "-af", "highpass=f=200:p=2,highpass=f=200:p=2,lowpass=f=5000", "-f", "s16le", "-ac", "1", "-ar", "16000", "-"],
                       capture_output=True, check=True).stdout
    return np.frombuffer(r, dtype="<i2").astype(np.float64) / 32768.0


if os.path.exists("voice.wav"):          # the voice must stay on top: the bed >= 10 dB under it in every spoken segment
    vb, mb, rep = speechband("voice.wav"), speechband(MUSIC), []
    db = lambda x: 10 * np.log10(np.mean(x ** 2) + 1e-12)
    for seg, (a, b, _) in T.items():
        if seg != "end" and b - a > 0.3:
            i, j = int(a * 16000), int(b * 16000)
            rep.append((db(vb[i:j]) - db(mb[i:j]), seg))
    lo = min(rep)
    print(f"musicshape: voice over music (200 Hz-5 kHz) worst {lo[0]:.1f} dB in {lo[1]}" + ("" if lo[0] >= 10 else "  WARNING: under 10 dB - lower the bed (level cue) there"))
