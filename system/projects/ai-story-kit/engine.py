# Shared engine for the AI story reels (from ai-story-rami-bassam/v4/build.py). Run inside a version folder that holds story.py:
#   python ../../ai-story-kit/engine.py
# 2026-12-15 GLITCH GATE (engine.py; AUDIT-2026-12-15.md found glitches in 51 of 54 titles; ENGINE-FIX-2026-12-15.md):
# the engine now REFUSES to write index.html when a shot would freeze (overrun), flash another picture (a source cut in or
# within 3 frames of the played range), replay or jump inside the same clip, or sit near-black for 0.5 s; it auto-fixes what it
# safely can on B-roll (never a lip-synced b_* bite) and prints every fix. Also: card text from the card's first frame,
# counters never show 0, no white-flash transitions, no letterbox strips (full-frame, face-aware crop), captions moved off faces.
# Per-shot escape flags (a LOOKED-AT exception, never a habit): cutok, jumpok, darkok, capok.
import sys, os

def _no_dark(col, what):          # 2026-11-23: a dark card/count background reads as an EMPTY black screen (LESSONS 249); will.i.am's "the chorus" card reached a render that way
    c = col.strip().lstrip("#")
    if len(c) == 3: c = "".join(ch * 2 for ch in c)
    try: r, g, b = int(c[0:2], 16), int(c[2:4], 16), int(c[4:6], 16)
    except Exception: return
    if 0.2126 * r + 0.7152 * g + 0.0722 * b < 70 and max(r, g, b) < 150:          # 2026-12-05 audit: a saturated red (#DB080E, luminance 53) is a colour, not a black screen
        raise SystemExit(f"engine: {what} background {col} is dark - that is an empty black screen. Use title: over a photo instead (LESSONS 249).")
sys.path.insert(0, os.getcwd())
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../tools'))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import srccuts as _SC          # source cuts, video length, dark frames per src clip (cached in ai-story-kit/_cache)
import faces as _FC            # face boxes (CenterFace), cached
GATE_VERSION = "2026-12-15.1"
GATE_ERR, GATE_NOTE = [], []
from mapgen import route_map, MAP_CSS
from geomap import geo_zoom, GEO_CSS
import json, re, subprocess
import story as S
GOLD, CREAM = getattr(S, "GOLD", "#FACC27"), "#E9C98F"          # a story may set GOLD (Thaha & Sarah V2: #E0B056, the gold of Tal's Arno & Mubin titles, 2026-12-05)
LOOK = getattr(S, "LOOK", "")
CAPLOOK = getattr(S, "CAPLOOK", "")          # "arno" = Tal's Arno & Mubin title block (2026-12-05): white Source Serif caps line over a gold Anton word, both fitted to one width, at the TOP
CAPTOP = 290 if CAPLOOK == "arno" else 1150          # top of the small line (1080x1920)
def _arno_fs(t):          # the white serif line fills ~840 px like his ("AND THIS IS" measured 817 px wide, cap 95 px of 1877)
    n = len(re.sub(r"<[^>]+>|&[#a-z0-9]+;", "x", t).strip()) or 1
    return max(60, min(124, int(840 / (n * 0.56))))          # "deploy" = the 2026-11-23 re-study of DeployTLV: 1.7 s logo card, no moral card, small captions at 61%, sources at the bottom, no snap on key words
END_CARD = getattr(S, "END_HOLD", 1.8) if LOOK == "deploy" else 3.2          # a story that ENDS on someone's own voice sets END_HOLD small: the hold has no sound (Parastoo: she sang on screen in silence, 2026-11-26)          # Tal 2026-11-25 (Yossi): "it ends too abruptly" - the last picture held 0.4 s before the outro; now 1.8 s with the music          # deploy: no typed card any more; append-outro.sh adds Tal's gold SA outro after the render (Tal 2026-11-23, his Oasis video)
SEQ, TEXT, PLAN = S.SEQ, S.TEXT, S.PLAN
BITES = getattr(S, "BITES_AR", ())
WHO = getattr(S, "WHO", {})
VID = getattr(S, "VID", {})
END = getattr(S, "END", ("ENEMIES", "FAMILY."))
STORYFILE = os.path.abspath("story.py")

def dur(p):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p], capture_output=True, text=True).stdout)


T, t = {}, 0.0
for n, g in SEQ:
    d = dur(f"vo/{n}.wav")
    T[n] = (round(t, 3), round(t + d, 3), round(t + d + g, 3))      # start, end of speech, end of slot
    t += d + g
VOICE_END = t
DUR = round(VOICE_END + END_CARD, 2)
# 2026-12-15b VOICE STAMP (_voice.stamp): voice.wav and words.json are rebuilt from what they are MADE OF, never because story.py
# was saved. (Before: any story.py edit newer than voice.wav rebuilt the voice, deleted words.json and re-transcribed with Groq,
# wiping hand-fixed words: Hedy, Buffett fix_words.)
#   words  = the bytes of every vo/<seg>.wav + BITELANG/BITES_AR   -> changed: words.json is re-transcribed
#   mix    = words + SEQ order/gaps + the mix method               -> changed: voice.wav is re-mixed, words.json KEPT
#   script = narration lines L, VOICE, SPEED, ON bite ranges       -> changed while the audio did not: a WARNING, both kept (the
#            new text is not spoken until vo/<seg>.wav is re-made by voice.py / prep.py - which then changes "words")
# No stamp yet (or an older stamp format): the current words.json is adopted, unless a vo/*.wav is newer than voice.wav.
import hashlib as _hl0
def _fsha(p_):
    return _hl0.sha1(open(p_, "rb").read()).hexdigest() if os.path.exists(p_) else None
_WIN = {"bitelang": getattr(S, "BITELANG", {}), "bites_ar": list(BITES), "vo": {n: _fsha(f"vo/{n}.wav") for n, g in SEQ}}          # what words.json is made of: the audio + the language asked for
_SIN = {"lines": [list(x) for x in getattr(S, "L", [])], "voice": getattr(S, "VOICE", None), "speed": getattr(S, "SPEED", None),
        "on": {k_: [str(x) for x in v_] for k_, v_ in getattr(S, "ON", {}).items()}}          # what the vo/*.wav files SHOULD be made of
_SSTAMP = _hl0.sha1(json.dumps(_SIN, sort_keys=True, ensure_ascii=False).encode()).hexdigest()
# two stamps: WORDS (what was said: lines, voice, bites, the vo/<seg>.wav bytes - words.json is per segment, so the mix does not
# matter to it) and MIX (WORDS + the segment order/gaps + how voice.wav is mixed). A mix-only change (the 2026-12-15b round() fix,
# a new gap) rebuilds voice.wav and KEEPS words.json.
_WSTAMP = _hl0.sha1(json.dumps(_WIN, sort_keys=True, ensure_ascii=False).encode()).hexdigest()
_MSTAMP = _hl0.sha1(json.dumps([_WSTAMP, [[n, g] for n, g in SEQ], "mix=adelay-round-v2"], ensure_ascii=False).encode()).hexdigest()
_vst = json.load(open("_voice.stamp", encoding="utf-8")) if os.path.exists("_voice.stamp") else {}
if "words" not in _vst or "script" not in _vst:
    _vst = {}          # no stamp, or an older stamp format: adopt (never treat an unreadable stamp as "changed" - that would wipe hand-fixed words)
_wold, _mold = _vst.get("words"), _vst.get("mix")
if not _vst and os.path.exists("words.json") and os.path.exists("voice.wav") and os.path.getmtime("voice.wav") >= max(os.path.getmtime(f"vo/{n}.wav") for n, g in SEQ):
    _wold = _WSTAMP          # adopt the words (first run of this engine on an existing folder); the mix is redone once with round()
    print("voice stamp: adopted the existing words.json (no _voice.stamp yet)")
_VSTAMP, _vold = (_WSTAMP, _MSTAMP), (_wold, _mold)
if _vst and _vst.get("script") != _SSTAMP and _wold == _WSTAMP:
    print("voice stamp: WARNING the narration text / voice / bite ranges changed but no vo/*.wav did - words.json and voice.wav are KEPT (they match the audio). Delete the changed vo/<seg>.wav and run voice.py / prep.py to re-voice")
if not os.path.exists("voice.wav") or _mold != _MSTAMP:
    print("voice stamp: " + ("the voice audio (vo/*.wav) or a bite language changed" if _wold != _WSTAMP else "segment order / gaps / mix changed (words.json kept)") + " -> voice.wav rebuilt")
    ins, fc = [], []
    for i, (n, g) in enumerate(SEQ):
        ins += ["-i", f"vo/{n}.wav"]
        fc.append(f"[{i}]adelay={round(T[n][0] * 1000)}:all=1[a{i}]")          # 2026-12-15b: round, not int - float error truncated yb1 to 32604 ms (not 32605): a 1 ms hole at a 0-gap join = a click (Hayun)
    subprocess.run(["ffmpeg", "-v", "error", "-y"] + ins + ["-filter_complex", ";".join(fc) + ";" + "".join(f"[a{i}]" for i in range(len(SEQ))) + f"amix=inputs={len(SEQ)}:normalize=0[o]", "-map", "[o]", "-ar", "44100", "-ac", "1", "voice.wav"])
if _wold != _WSTAMP and os.path.exists("words.json"):
    print("voice stamp: the voice audio (vo/*.wav) or a bite language changed -> words.json re-transcribed")
    os.remove("words.json")
if not os.path.exists("words.json"):          # time the words one segment at a time (LESSONS 106)
    key, allw = os.environ["GROQ_API_KEY"], []
    for n, g in SEQ:
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"vo/{n}.wav", "-ac", "1", "-ar", "16000", "vo/_x.flac"])
        for try_ in range(6):          # 2026-12-05: Groq can answer with no words (rate limit while other agents transcribe); an empty list crashed later at ws[j]["start"]
            out = subprocess.run(["curl", "-s", "https://api.groq.com/openai/v1/audio/transcriptions", "-H", f"Authorization: Bearer {key}", "-F", "file=@vo/_x.flac", "-F", "model=whisper-large-v3-turbo", "-F", "response_format=verbose_json", "-F", "timestamp_granularities[]=word", "-F", "language=" + getattr(S, "BITELANG", {}).get(n, "ar" if n in BITES else "en")], capture_output=True, text=True).stdout
            try:
                js_ = json.loads(out)
            except Exception:
                js_ = {"error": {"message": "not JSON: " + out[:200]}}
            if js_.get("words"):
                break
            err_ = js_.get("error", {})
            print(f"engine: Groq gave no words for {n} (try {try_ + 1}/6): {(err_.get('message') if isinstance(err_, dict) else err_) or 'empty word list'}", flush=True)
            if try_ < 5:
                __import__("time").sleep(15)
        else:
            raise SystemExit(f"engine: no word timings for segment {n} after 6 tries - words.json NOT written")
        allw.append({"seg": n, "words": [{"word": x["word"].strip(), "start": round(x["start"], 3)} for x in js_["words"]]})
    os.remove("vo/_x.flac")
    json.dump(allw, open("words.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)
if _vold != _VSTAMP or not os.path.exists("_voice.stamp") or _vst.get("script") != _SSTAMP:
    json.dump({"words": _WSTAMP, "mix": _MSTAMP, "script": _SSTAMP, "note": "engine.py voice stamps. words: narration lines, voice settings, bites, vo/*.wav bytes. mix: + SEQ order/gaps + mix method. Delete to force a full rebuild."}, open("_voice.stamp", "w", encoding="utf-8"))
WORDS = {s["seg"]: s["words"] for s in json.load(open("words.json", encoding="utf-8"))}


class _M(dict):          # how much of a clip is left after the chosen start
    def __contains__(self, k):
        return k[0] in VID

    def __getitem__(self, k):
        f, a = (VID[k[0]], k[1]) if k[0] in VID else ("src/" + k[1].split("@")[0], float(k[1].split("@")[1]))
        return dur(f) - a - 0.03


MAXLEN = _M()
CREDIT = {"V": "", "X": "", "X2": "", "I": "", "A": ""}
CREDIT.update(getattr(S, "CREDIT", {}))
for _n in VID:
    CREDIT.setdefault(_n, "")
PC = getattr(S, "PC", {})          # credit per photo file
BITESRC = {}
# cut-out pops ("cuts:name1,name2"), centred on x + w/2, at most 470 px tall (a tall phone ran off the bottom, Mosab 2026-11-25): photos/<name>0.png..2.png (3 boil frames, alpha), placed clear of the captions (1150-1400).
# Tal 2026-11-25 on Abraham's Daughters: objects that pop onto the screen. (x, y, width) per count of cut-outs.
POS_BY_N = {1: [(290, 1380, 500)], 2: [(90, 1380, 440), (550, 1420, 440)], 3: [(40, 1400, 360), (370, 1360, 360), (690, 1420, 360)]}
POS = POS_BY_N[3]
T["end"] = (VOICE_END, DUR, DUR)

h, tl, sfx, shots = [], [], [], []
ARROWS, MAPS = [], []
# ---- 2026-12-05 explainer kit (ai-explainer.md 4b "Built"): all OPT-IN, nothing below changes a story that does not use it ----
CAPBLUR = bool(getattr(S, "CAPBLUR", False))
# Deploy two-tier knobs for CAPLOOK "obsession" (Tal 2026-12-05, MD V3: "not like Deploy ... like the captions"). Measured off
# DgaoGGrx6Z1: line 1 small mixed case (cap 3.4% of frame), key words CAPS ~1.8x (cap 6%), y 0.47 on B-roll / 0.69 on a talking
# face, near-black box #1A1514 ~90% behind. Defaults = the Obsession look unchanged.
OB_FS1 = getattr(S, "OB_FS1", 54)
OB_FS2 = getattr(S, "OB_FS2", 73)
OB_CAPS2 = bool(getattr(S, "OB_CAPS2", False))
OB_Y = getattr(S, "OB_Y", 960)
OB_Y_ON = getattr(S, "OB_Y_ON", OB_Y)
OB_BOX = bool(getattr(S, "OB_BOX", False))          # CAPLOOK "obsession" only: each word blurs in (6 px, 40% -> 100%) over 4 frames
HLCOL = getattr(S, "HLCOL", "#F8765E")          # wcard highlighter colour on a light card (Obsession's comment highlighter)
WCARD_FS = getattr(S, "WCARD_FS", 64 if CAPLOOK == "obsession" else 96)          # wcard text size; Obsession's card text IS the caption (54 px), a touch bigger reads better alone
WCARDS, CQSPAN, JSDEF, WCH, CQPOS, CAPREC = [], [], set(), [], [], []          # (st, en, colour, has_text) per word card; caption-slot counter spans (they hide the captions); JS helpers used
# ---- 2026-12-05 AUDIT build (formats/IMPLEMENTATION-AUDIT.md, ai-explainer.md 4b "Built"): all OPT-IN as well ----
#   strip shot mode (x = "strip" / "strip30"), punch:WORD[:1.6], flag:CODE@WORD[@x,y], wflash, leak, hbox:TAG|HEADLINE[@STAY],
#   wcard:STYLE+type, CAPLOOK = "twofont" (+ TWOFONT_GOLD, TWOFONT_FS), CUTTICK = True | dB, PACE = (lo, hi)
CUTTICK = getattr(S, "CUTTICK", False)          # a faint shutter tick on every picture change (Corteiz De9Mk8GphXi, Business Bulls); True = -8 dB under shutter.wav, or a dB number
TWOFONT_GOLD = bool(getattr(S, "TWOFONT_GOLD", False))          # CAPLOOK "twofont": the serif-italic numbers/names in the story's gold instead of cream
TWOFONT_FS = getattr(S, "TWOFONT_FS", 46)          # caps size (Corteiz measured 0.039 W = 42 px on 1080)
STRIPSH, HBSPAN, FLAGOUT = [], [], []          # strip shots (captions sit at y 0.50 over them); headline-box spans (hide the captions); flag clips (placed after the shade)
KIT = os.path.dirname(os.path.abspath(__file__))
TYPEFR = getattr(S, "TYPEFR", 6)          # wcard +type: frames per character (Business Bulls types a year one digit every 6-7 frames)
WTYPE = [False]
GRADE = getattr(S, "GRADE", False)          # 2026-12-05 audit (DgGWaDZRkwD): ONE warm grade over every picture - warm, +35 % saturation, highlights rolled off (p99 ~0.72)
IMPACTS = bool(getattr(S, "IMPACTS", False))          # 2026-12-05 audit (DgGWaDZRkwD): impact + sub on each person intro (WHO chip, shot flag "hit"), each spoken year, the last word
ROLEFONT_LOW = getattr(S, "ROLEFONT_LOW", 1480)          # rolefont low slot (0.77): under the chin of a close-up, above Instagram's caption UI (2026-12-06)
ROLEFONT_FS = getattr(S, "ROLEFONT_FS", 51)          # CAPLOOK "rolefont" size (measured 0.047 W = 51 px on 1080)
STOPW = set("a an the in on at of for to from by with into onto over under and or but so as if than then this that these those his her hers their its our your my is was were be been being it it's he she they we you i me him them us who which what when where there here has had have will would can could not no".split())
CAPBOX = bool(getattr(S, "CAPBOX", False))          # LOOK "deploy" captions (arno included): a dark box behind the small line and the big word on every caption
CBOXUSED = [False]


# Tal 2026-12-07 (Ruth Handler V1): rolefont captions are pinned to the MIDDLE (y 960), so a centred strip put every caption on the
# face. In that look the strip sits ABOVE the caption line (296..904) and the caption reads on the black under it - captions never move.
STRIPTOP = 296 if (getattr(S, "CAPLOOK", "") == "rolefont" and not getattr(S, "ROLEFONT_LOWSLOT", False)) else 656


def _stripdiv(i, st, d):          # the black bars above and below a 16:9 strip: on top of the picture, so its push-in never moves the strip's edges
    return (f'      <div id="sb{i}" class="clip" data-start="{st:.2f}" data-duration="{d:.2f}" data-track-index="31"><div class="stripbar" style="top:0;height:{STRIPTOP}px"></div>'
            f'<div class="stripbar" style="top:{STRIPTOP + 608}px;height:{1920 - STRIPTOP - 608}px"></div></div>')


def _nw(w):
    return re.sub(r"[^a-z0-9]", "", w.lower().replace("&rsquo;", "'"))


def _onsets(words, seg, st, en):          # each word of a card's text -> its spoken start inside [st, en] (sequential match in words.json), else the word before's
    ws_ = [(T[seg][0] + x["start"], _nw(x["word"])) for x in WORDS.get(seg, [])]
    out_, j_, last_ = [], 0, st
    for w_ in words:
        k_ = next((q for q in range(j_, len(ws_)) if st - 0.5 <= ws_[q][0] <= en + 0.2 and ws_[q][1] and ws_[q][1] == _nw(w_)), None)
        if k_ is not None:
            last_, j_ = max(st, ws_[k_][0]), k_ + 1
        out_.append(min(last_, en - 0.12))
    return out_


def _num_spec(s):          # "$12,000" -> ("$", 12000.0, decimals 0, commas True); "-$800,000" keeps "-$" as the printed prefix
    m_ = re.match(r"^([^\d]*)([\d,]*\.?\d*)$", s.strip())
    assert m_ and re.search(r"\d", m_.group(2)), f"count:cap - cannot read the number {s!r}"
    dg_ = m_.group(2)
    return m_.group(1), float(dg_.replace(",", "")), len(dg_.split(".")[1]) if "." in dg_ else 0, "," in dg_
for seg, parts in PLAN:
    s0, _, s1 = T[seg]
    acc = s0
    fixed = sum(-p[0] for p in parts if p[0] < 0)
    tot = sum(p[0] for p in parts if p[0] > 0)
    for share, k, ref, x, flags in parts:
        a, b = acc, acc + (-share if share < 0 else share / tot * (s1 - s0 - fixed))
        acc = b
        shots.append((round(a, 2), round(b, 2), k, ref, x, flags, seg))
SNAPOFF = {}
_VD = {}
def _vdur(f_):          # ffprobe duration of a src clip, cached
    if f_ not in _VD:
        try:
            _VD[f_] = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f_], capture_output=True, text=True).stdout.strip() or 0)
        except Exception:
            _VD[f_] = 0
    return _VD[f_]
if getattr(S, "SNAPCUTS", False):          # 2026-12-05 audit: SNAPCUTS = True moves each cut INSIDE a segment onto the nearest word onset (-0.04 s), if one is within 0.3 s
    for q in range(1, len(shots)):          # (Corteiz: 44 of 62 cuts within 0.1 s of a word, median 0.04 s before it; ours fell wherever the shares put them)
        p0, p1 = shots[q - 1], shots[q]
        if p1[6] != p0[6] or p1[6] == "end":
            continue
        ons_ = [round(T[p1[6]][0] + w["start"] - 0.04, 2) for w in WORDS.get(p1[6], [])]
        best_ = min(ons_, key=lambda o: abs(o - p1[0]), default=None)
        if best_ is not None and abs(best_ - p1[0]) <= 0.3 and best_ - p0[0] >= 0.3 and p1[1] - best_ >= 0.3:
            shots[q - 1] = (p0[0], best_) + p0[2:]
            shots[q] = (best_, p1[1]) + p1[2:]
            if getattr(S, "SNAPSYNC", True) and str(p1[3]).startswith("b_"):          # ONLY talking bites need lip sync; on B-roll the shift pulled in-points back across source cuts = 1-3 frame flashes (glitch hunt 2026-12-06, 4 of 5 bad first frames)          # SNAPSYNC = False on a story whose in-points were hand-synced already (Victor _syncfix.py: it double-counted)
                SNAPOFF[q] = SNAPOFF.get(q, 0.0) + (best_ - p1[0])          # the clip's in-point moves WITH the cut, or a talking bite slips out of lip sync (head-covering builder 2026-12-06: Fatima 5 frames ahead)
# ---- 2026-12-15 GLITCH GATE, media plan (AUDIT-2026-12-15.md "Top glitch types" 1-3) --------------------------------------
# Every video shot's FINAL in-point is decided here, before any HTML: SNAPOFF (bite lip sync), then
#   (a) same clip replayed / jumped inside itself in consecutive or near shots ("it like starts again", Tal 2026-12-06),
#   (b) a source cut inside the played range or within 3 frames of the in-point (1-3 frame flash of another picture),
#   (c) a range that runs past the end of the VIDEO stream (the picture freezes; Al Samawi 0.94 s, Hayun x6).
# B-roll is auto-fixed (continued / moved to the nearest clean span) and the fix is printed; a b_* bite is never moved (lip
# sync), it is REFUSED with what to change. Escape flags on a shot, only after LOOKING at the frames: cutok (the "cut" is real
# camera motion), jumpok (an intended jump/repeat of the same clip).
FR = 1 / 30
def _isbite(ref):
    return str(ref).startswith("b_")
def _vsrc(k, ref):
    if k == "V":
        return "src/" + str(ref).split("@")[0], (float(str(ref).split("@")[1]) if "@" in str(ref) else 0.0)
    return VID[k], float(ref)
def _zf(fl):
    return next((float(f[1:]) for f in fl if re.fullmatch(r"z[\d.]+", f)), 1.0)
MEDIA = {}
for i_, (st_, en_, k_, ref_, x_, fl_, seg_) in enumerate(shots):
    if not (k_ == "V" or k_ in VID):
        continue
    f_, ms_ = _vsrc(k_, ref_)
    if SNAPOFF.get(i_):
        ms_ = round(max(0.0, ms_ + SNAPOFF[i_]), 3)
    if not os.path.exists(f_):
        GATE_ERR.append(f"MISSING  shot {i_} {seg_} {ref_} at {st_:.2f}: {f_} does not exist")
        continue
    MEDIA[i_] = {"src": f_, "ms": ms_, "d": round(en_ - st_, 3), "info": _SC.measure(f_), "fl": fl_.split(), "ref": ref_, "seg": seg_}
_MI = sorted(MEDIA)
_ERRQ = set()          # shots already refused (the final proof does not repeat them)


def _same_src_problem(q_):          # -> (kind, p_) for the first same-clip replay/jump against an earlier near shot, else None
    m1, st1 = MEDIA[q_], shots[q_][0]
    for p_ in reversed([p for p in _MI if p < q_ and q_ - p <= 4 and st1 - shots[p][1] < 6.0]):
        m0, st0 = MEDIA[p_], shots[p_][0]
        if m0["src"] != m1["src"]:
            continue
        if abs((m1["ms"] - m0["ms"]) - (st1 - st0)) < 0.1:          # the clip carries on in real time (also across a cutaway): no jump
            continue
        ov_ = min(m0["ms"] + m0["d"], m1["ms"] + m1["d"]) - max(m0["ms"], m1["ms"])
        if ov_ > 2 * FR:
            return ("REPLAY", p_, ov_)
        if p_ == q_ - 1 and abs(_zf(m0["fl"]) / _zf(m1["fl"]) - 1) < 0.15:
            lo_, hi_ = (m0["ms"] + m0["d"], m1["ms"]) if m1["ms"] >= m0["ms"] else (m1["ms"] + m1["d"], m0["ms"])
            if any(lo_ - FR < c_ <= hi_ + FR for c_ in m1["info"]["cuts"]):
                continue          # a source cut lies between the two ranges: two different shots of the source, an ordinary cut
            return ("JUMP", p_, m1["ms"] - (m0["ms"] + m0["d"]))
    return None


def _span_problem(q_):          # -> text if the played range crosses a source cut or runs off the video stream, else None
    m = MEDIA[q_]
    info, ms_, d_ = m["info"], m["ms"], m["d"]
    out = []
    if ms_ + d_ > info["vlen"] + FR:
        out.append(f"plays {ms_:.2f}+{d_:.2f}={ms_ + d_:.2f}s of a {info['vlen']:.2f}s video stream -> {ms_ + d_ - info['vlen']:.2f}s FROZEN")
    if "cutok" not in m["fl"]:
        c_ = _SC.bad_cuts(info, ms_, d_)
        if c_:
            out.append(f"source cut(s) at file t {c_} inside/at the edge of the played range {ms_:.2f}-{ms_ + d_:.2f} -> a flash of another picture")
    return "; ".join(out) or None


def _avoid(q_):
    return [(MEDIA[p]["ms"], MEDIA[p]["ms"] + MEDIA[p]["d"]) for p in _MI if p != q_ and MEDIA[p]["src"] == MEDIA[q_]["src"] and abs(shots[p][0] - shots[q_][0]) < 8]


for q_ in _MI:          # (a) same clip into itself
    pr_ = _same_src_problem(q_)
    if not pr_:
        continue
    m1 = MEDIA[q_]
    kind_, p_, amt_ = pr_
    m0 = MEDIA[p_]
    what_ = f"shot {q_} {m1['seg']} {m1['ref']} at {shots[q_][0]:.2f} cuts back into {m0['ref']} (shot {p_}, file {m0['ms']:.2f}-{m0['ms'] + m0['d']:.2f}): " + (f"REPLAYS {amt_:.2f}s" if kind_ == "REPLAY" else f"JUMPS {amt_:+.2f}s inside the same clip")
    if "jumpok" in m1["fl"]:
        GATE_NOTE.append(f"jumpok    {what_} - allowed by the story")
        continue
    if _isbite(m1["ref"]):
        GATE_ERR.append(f"{kind_:8s} {what_}. A lip-synced bite cannot be moved: play it as one continuous range, or put B-roll over the repeat")
        _ERRQ.add(q_)
        continue
    tgt_ = round(m0["ms"] + (shots[q_][0] - shots[p_][0]), 3)          # carry on where the clip would be in real time
    old_ = m1["ms"]
    m1["ms"] = tgt_
    if m1["ms"] + m1["d"] > m1["info"]["vlen"] or _SC.bad_cuts(m1["info"], m1["ms"], m1["d"]):
        alt_ = _SC.clean_span(m1["info"], old_, m1["d"], avoid=_avoid(q_)) if kind_ == "REPLAY" else None          # a back-to-back jump is only fixed by carrying on
        m1["ms"] = alt_ if alt_ is not None else old_
        if alt_ is not None and _same_src_problem(q_):
            alt_ = None
        if alt_ is None:
            m1["ms"] = old_
            GATE_ERR.append(f"{kind_:8s} {what_}; carrying on from the shot before would cross a source cut or the file end, and no other clean {m1['d']:.2f}s span works: use another clip")
            _ERRQ.add(q_)
            continue
        m1["ms"] = alt_
    GATE_NOTE.append(f"FIXED {kind_.lower():6s} {what_} -> now @{m1['ms']:.2f}")
for q_ in _MI:          # (b) + (c) source cuts and overruns
    pb_ = _span_problem(q_)
    if not pb_:
        continue
    m = MEDIA[q_]
    what_ = f"shot {q_} {m['seg']} {m['ref']} at {shots[q_][0]:.2f}-{shots[q_][1]:.2f} ({m['src']} @{m['ms']:.2f})"
    if _isbite(m["ref"]):
        GATE_ERR.append(f"BITE     {what_}: {pb_}. A bite is lip-synced and is not moved: end the shot before the cut / file end, or split the bite there behind B-roll")
        _ERRQ.add(q_)
        continue
    alt_ = _SC.clean_span(m["info"], m["ms"], m["d"], avoid=_avoid(q_))
    if alt_ is None:
        GATE_ERR.append(f"CLIP     {what_}: {pb_}. No clean {m['d']:.2f}s span in this file: shorten the shot or use another clip")
        _ERRQ.add(q_)
        continue
    GATE_NOTE.append(f"FIXED in-point {what_}: {pb_} -> moved to @{alt_:.2f} ({alt_ - m['ms']:+.2f}s)")
    m["ms"] = alt_
for q_ in _MI:          # final proof: nothing left that was not explicitly allowed
    if q_ in _ERRQ:
        continue
    pb_, pr_ = _span_problem(q_), _same_src_problem(q_)
    if pb_:
        GATE_ERR.append(f"STILL    shot {q_} {MEDIA[q_]['ref']}: {pb_}")
    if pr_ and "jumpok" not in MEDIA[q_]["fl"]:
        GATE_ERR.append(f"STILL    shot {q_} {MEDIA[q_]['ref']}: {pr_[0]} against shot {pr_[1]}")
# (d) near-black picture >= 0.5 s (Hedy icon_alldark 3.75-6.03, Buffett black.jpg 34.0-35.4: an EMPTY screen, Tal 2026-11-23). A
# picture counts as near-black when 92 % of its pixels are under luma 30 (measured: icon_alldark 0.95, black.jpg 1.00; Hedy's
# noir silhouette cr_silh 0.86 is a real picture and passes). Allowed only with darkok AND text on it from its first
# frame (title:/num:/count:/check:/card:); a word card covers the picture.
_DIMF = {"dim": 0.45, "grey": 0.62, "cine": 0.8}
DARKDEFER, BIGREC, PUSHEND = [], [], {}          # darkok shots waiting for a big caption word; (clip start, time the big word is on, clip end)
for i_, (st_, en_, k_, ref_, x_, fl_, seg_) in enumerate(shots):
    if "wcard:" in fl_ or en_ - st_ < 0.5:
        continue
    if i_ in MEDIA:
        m = MEDIA[i_]
        fps_, dk_ = m["info"]["fps"], m["info"]["dark"]
        a_, b_ = int(m["ms"] * fps_), min(len(dk_), int((m["ms"] + m["d"]) * fps_) + 1)
        run_, best_ = 0, 0
        for v_ in dk_[a_:b_]:
            run_ = run_ + 1 if v_ >= 0.92 else 0
            best_ = max(best_, run_)
        dark_s = best_ / fps_
    elif k_ != "V" and os.path.exists(f"photos/{ref_}"):
        dark_s = (en_ - st_) if _SC.photo_dark(f"photos/{ref_}") >= 0.92 else 0
    else:
        continue
    if dark_s >= 0.5:
        txt_ = any(t_ in fl_ for t_ in ("title:", "num:", "count:", "check:", "card:"))
        if "darkok" in fl_.split() and txt_:
            GATE_NOTE.append(f"darkok    shot {i_} {seg_} {ref_} at {st_:.2f}: near-black for {dark_s:.2f}s, text on it from frame 1 - allowed")
        elif "darkok" in fl_.split():          # 2026-12-15b: the text may be a BIG caption word (deploy BIGTXT "$72 BILLION", Tal's Buffett card) - decided after the captions are laid out
            DARKDEFER.append((i_, st_, en_, seg_, ref_, dark_s))
        else:
            GATE_ERR.append(f"BLACK    shot {i_} {seg_} {ref_} at {st_:.2f}-{en_:.2f}: the picture is near-black for {dark_s:.2f}s (an empty screen). Use a full-frame picture, or text on it from the first frame + darkok")
if any(f_ in s_[5].split() for s_ in shots for f_ in ("flash", "bigflash", "wflash")) or any("whip" in s_[5].split() for s_ in shots):
    GATE_NOTE.append("white-flash transitions (flash/bigflash/wflash, and whip's white veil) are now HARD CUTS (Tal 2026-12-05: no white smear); their sounds stay")
# ---- 2026-12-15b: face-aware placement for EVERY caption look (deploy small line + big word, house capx, obsession). The block is
# measured from its own HTML (each line's top, font size, text length), moved as ONE piece to the nearest clear centre, and every
# top inside it shifts by the same amount. Before this only rolefont/twofont was checked: wasi v3 had 18 deploy captions on his mouth.
def _blockgeom(body):
    tops = []
    for m_ in re.finditer(r'<div class="(capx[^"]*|kwd|storyl|obw[^"]*)"[^>]*?style="([^"]*)"[^>]*>(.*?)</div>', body, re.S):
        cls_, sty_, txt_ = m_.groups()
        t_ = re.search(r"top:(-?\d+)px", sty_)
        if not t_:
            continue
        f_ = re.search(r"font-size:(\d+)px", sty_)
        n_ = len(re.sub(r"&[#a-z0-9]+;", "x", re.sub(r"<[^>]+>", "", txt_)).strip())
        if cls_.startswith("kwd"):
            fs_ = int(f_.group(1)) if f_ else 230
            nl_, w_ = txt_.count("<br") + 1, min(1080, n_ / (txt_.count("<br") + 1) * fs_ * 0.48)
            tops.append((int(t_.group(1)), int(t_.group(1)) + nl_ * fs_ * 0.92, w_, fs_))
        elif cls_.startswith("storyl"):
            fs_ = int(f_.group(1)) if f_ else 140
            tops.append((int(t_.group(1)), int(t_.group(1)) + fs_ * 1.05, min(1080, n_ * fs_ * 0.45), fs_))
        elif cls_.startswith("obw"):
            nl_ = txt_.count('class="obl') or 1
            tops.append((int(t_.group(1)) - nl_ * OB_FS2 * 0.6, int(t_.group(1)) + nl_ * OB_FS2 * 0.6, min(1000, n_ / nl_ * OB_FS2 * 0.55), OB_FS2))
        else:
            fs_ = int(f_.group(1)) if f_ else (80 if " dp" in " " + cls_ else 72)
            w0_ = n_ * fs_ * 0.52
            nl_ = 1 if "nowrap" in sty_ or CAPLOOK == "arno" else max(1, int(w0_ // 1000) + 1)
            tops.append((int(t_.group(1)), int(t_.group(1)) + nl_ * fs_ * 1.1, min(1000, w0_), fs_))
    if not tops:
        return None
    return min(t[0] for t in tops), max(t[1] for t in tops), max(t[2] for t in tops), max(t[3] for t in tops)
def _placeblock(body, a, b, what, low=False):          # -> body with its tops moved off faces / the name label (or unchanged)
    g_ = _blockgeom(body)
    if not g_:
        return body
    t0_, t1_, w_, fs_ = g_
    half_ = (t1_ - t0_) / 2 + 6
    c0_ = (t0_ + t1_) / 2
    if low:          # caplow honoured: the look's preferred place is under the chin (the block's bottom at ~1640)
        c0_ = max(c0_, 1640 - half_)
    c_ = _capslot(a, b, round(c0_), fs_, w_, what, half=half_)
    dy_ = round(c_ - (t0_ + t1_) / 2)
    if not dy_:
        return body
    return re.sub(r"top:(-?\d+)px", lambda m_: f"top:{int(m_.group(1)) + dy_}px", body)
# ---- 2026-12-15 counters never show "0" inside a sentence (Victor "0.0 million followers", Herat "about 0 families", Koum "more
# than 0 billion", Ruth "Over 0"): the roll starts at ~60 % of the value, and it has landed on the value by the time the number is
# SPOKEN (or the value is simply up from the first frame when there is no time to roll).
_NUMW = re.compile(r"\d|\b(one|two|three|four|five|six|seven|eight|nine|ten|hundred|thousand|million|billion|twenty|thirty|forty|fifty|sixty|seventy|eighty|ninety|eleven|twelve|thirteen|fourteen|fifteen|sixteen|seventeen|eighteen|nineteen)\b", re.I)
def _cstart(v1, dec):
    v = round(v1 * 0.6, dec) if dec else float(int(v1 * 0.6))
    return v if 0 < v < v1 else v1
def _croll(seg, st, stay, cd, target=None):          # -> (roll start, roll length); length 0 = show the final value from the first frame
    ws_ = [(T[seg][0] + w_["start"], re.sub(r"[^0-9]", "", w_["word"]), w_["word"]) for w_ in WORDS.get(seg, []) if _NUMW.search(w_["word"])]
    ws_ = [w_ for w_ in ws_ if st - 0.3 <= w_[0] <= st + stay]
    tg_ = re.sub(r"[^0-9]", "", f"{target:.10g}") if target is not None else ""
    # the word that IS this number ("120,000" for 120000; "3.5" for 3.5), else the first number word that is not a year
    on_ = next((w_[0] for w_ in ws_ if tg_ and w_[1] and (w_[1] == tg_ or w_[1].startswith(tg_) or tg_.startswith(w_[1]))), None)
    if on_ is None:
        on_ = next((w_[0] for w_ in ws_ if not re.fullmatch(r"1[5-9]\d\d|20\d\d", w_[1] or "")), None)
    if on_ is None:
        return st + 0.05, cd
    if on_ - cd >= st + 0.05:
        return on_ - cd, cd
    cd = on_ - (st + 0.05)
    return (st + 0.05, cd) if cd >= 0.1 else (st, 0.0)
# ---- 2026-12-15 faces: where each shot puts a face ON SCREEN (for strip->full crops and for keeping captions off faces) ----
SHOTGEO, _SFC, CAPDBG = {}, {}, []
_BOX = {"": (0, 0, 1080, 1920), "tall": (0, 330, 1080, 1590), "band": (0, 420, 1080, 810), "wide": (0, 600, 1080, 608), "inset": (130, 600, 820, 615), "win": (40, 400, 1000, 1040)}


def _faces_safe(path, t):
    try:
        return [f for f in _FC.faces(path, t) if f[4] >= 0.5]
    except Exception as e:
        GATE_NOTE.append(f"face detection failed on {path} @{t}: {e} (caption placement unchecked there)")
        return []


def _cover_x(path, t, x0):          # object-position x% that centres the biggest face of a landscape picture in a 1080x1920 cover crop
    fs_ = _faces_safe(path, t)
    if not fs_:
        return x0
    w_, h_ = _FC.size(path)
    f_ = max(fs_, key=lambda b: (b[2] - b[0]) * (b[3] - b[1]))
    s_ = max(1080 / w_, 1920 / h_)
    W_ = w_ * s_
    if W_ - 1080 < 2:
        return x0
    return int(round(min(1.0, max(0.0, ((f_[0] + f_[2]) / 2 * W_ - 540) / (W_ - 1080))) * 100))


def _screen_faces(q):          # -> [(X1, Y1, X2, Y2)] face boxes in 1080x1920 frame pixels over the whole shot (every sample, every zoom)
    if q in _SFC:
        return _SFC[q]
    g = SHOTGEO.get(q)
    out = []
    if g and os.path.exists(g["path"]):
        ex, ey, ew, eh = _BOX.get(g["mode"], _BOX[""])
        if g["mode"] in ("band", "win", "wide", "inset"):
            px, py, ox, oy = .5, .5, .5, .5
        elif g["mode"] == "tall":
            px, py, ox, oy = g["x"] / 100, .5, .5, .38
        else:
            px, py, ox, oy = g["x"] / 100, .30, g["x"] / 100, .34
        w_, h_ = _FC.size(g["path"])
        s_ = max(ew / w_, eh / h_)
        W_, H_ = w_ * s_, h_ * s_
        offx, offy = (W_ - ew) * px, (H_ - eh) * py
        Ox, Oy = ex + ew * ox, ey + eh * oy
        for t_ in g["ts"]:
            for x1, y1, x2, y2, sc, my in _faces_safe(g["path"], t_):
                bx = []
                for k_ in g["k"]:
                    X1, Y1 = Ox + (ex + x1 * W_ - offx - Ox) * k_, Oy + (ey + y1 * H_ - offy - Oy) * k_
                    X2, Y2 = Ox + (ex + x2 * W_ - offx - Ox) * k_, Oy + (ey + y2 * H_ - offy - Oy) * k_
                    vx1, vy1 = Ox + (ex - Ox) * k_, Oy + (ey - Oy) * k_          # the element's own (scaled) box clips the picture
                    vx2, vy2 = Ox + (ex + ew - Ox) * k_, Oy + (ey + eh - Oy) * k_
                    X1, Y1, X2, Y2 = max(X1, vx1, 0), max(Y1, vy1, 0), min(X2, vx2, 1080), min(Y2, vy2, 1920)
                    if X2 - X1 > 20 and Y2 - Y1 > 20:
                        bx.append((X1, Y1, X2, Y2))
                if bx and max(b[3] - b[1] for b in bx) >= 110:          # a face under 110 px (~6 % of the height) is a crowd / a false hit (Hanukkah lamps), not a person to keep clear
                    out.append((min(b[0] for b in bx), min(b[1] for b in bx), max(b[2] for b in bx), max(b[3] for b in bx)))
    _SFC[q] = out
    return out


def _whospan(sg):          # 2026-12-15b: the name label lives while its SPEAKER is on screen - from the segment start to the end of the last
    # in-sync (b_* bite / VID) shot of the first run of them in the segment - never on into the next B-roll (Hayun). A segment with no
    # in-sync shot (a narrator naming someone over a picture of them) keeps the segment's speech span.
    t0_, t1_ = T[sg][0], T[sg][1]
    run_ = []
    for s_ in shots:
        if s_[6] != sg or s_[1] <= t0_ + 0.03:
            continue
        sync_ = (s_[2] == "V" and str(s_[3]).startswith("b_")) or (s_[2] in VID and s_[2] != "V")
        if sync_:
            run_.append(s_)
        elif run_:
            break
    if run_:
        t1_ = run_[-1][1]
    return t0_, max(t0_ + 0.5, t1_)
def _capslot(a, b, y0, fs, wpx, what, half=None):          # caption centre y that clears every face under [a, b]; y0 (the look's own slot) first. half = the block's half height (default: one line of fs)
    if any(w_[0] <= a + 0.05 and b - 0.05 <= w_[1] for w_ in WCARDS):
        return y0          # on a word card: no picture under it
    sh_ = [q for q, s_ in enumerate(shots) if s_[0] < b - 0.03 and s_[1] > a + 0.03 and "wcard:" not in s_[5] and "capok" not in s_[5].split()]
    boxes = [bx for q in sh_ for bx in _screen_faces(q)]
    chips = []          # the name label (WHO) is text too: a caption never sits on it (Mashaly V1, 2026-12-15)
    for sg_, nm_ in WHO.items():
        if sg_ in T and _whospan(sg_)[0] < b and _whospan(sg_)[1] > a:
            w_ = min(1080, len(re.sub(r"&[#a-z0-9]+;", "x", nm_)) * 24 + 32)
            ty_ = 1600 if tall_at(T[sg_][0] + 0.3) else 1580
            chips.append((540 - w_ / 2, ty_ - 10 - 8, 540 + w_ / 2, ty_ + 36 + 8))
    if os.environ.get("GATE_TEST_NOFACE"):          # control test only: skip the face placement (to inspect other fixes on a story that has face refusals)
        return y0
    if os.environ.get("GATE_TEST_NOAVOID"):          # control test only: place captions the old way, so the TEXT-ON-TEXT guard below must catch it
        boxes, chips = [], []
    if not boxes and not chips:
        return y0
    half, xa, xb = (half if half is not None else 0.62 * fs * 1.14 + 10), 540 - wpx / 2 - 10, 540 + wpx / 2 + 10

    def hit(yc, mouth=False):
        for X1, Y1, X2, Y2 in chips:
            if not (X2 < xa or X1 > xb) and yc + half > Y1 and yc - half < Y2:
                return True
        for X1, Y1, X2, Y2 in boxes:
            if X2 < xa or X1 > xb:
                continue
            hh = Y2 - Y1
            top, bot = (Y1, Y2 + 40) if mouth else (Y1 - 0.2 * hh, Y2 + 40)          # 2026-12-15c: the fallback relaxes only the HAIR margin; 40 px under the (safe) chin always holds          # hair above the box; 40 px under the chin (Tal 2026-12-13); fallback: on the hair above the face box, never on the face
            if yc + half > top and yc - half < bot:
                return True
        return False
    # the look's own slot first, then the house slots, then every 20 px from 380 (under the logo) to 1640 (the lowest line above
    # Instagram's caption UI), nearest first: the caption goes just under the chin (or just above the hair), not to a fixed place
    order = [y0] + [c for c in (960, ROLEFONT_LOW) if c != y0] + sorted((c for c in range(380, 1641, 20) if c not in (y0, 960, ROLEFONT_LOW)), key=lambda c: abs(c - y0))
    order = [c for c in order if c == y0 or (c - half >= 300 and c + half <= 1700)]          # a tall block (deploy small line + big word) stays between the logo and Instagram's caption UI
    CAPDBG.append({"what": what, "a": round(a, 2), "b": round(b, 2), "y0": y0, "half": round(half), "x": [round(xa), round(xb)], "shots": sh_, "faces": [[round(v) for v in bx] for bx in boxes], "chips": [[round(v) for v in c] for c in chips]})
    for c in order:
        if not hit(c):
            if c != y0:
                GATE_NOTE.append(f"face      {what} at {a:.2f}: moved y {y0} -> {c} (a face or the name label sits under {y0})")
            CAPDBG[-1]["y"] = c
            return c
    for c in order:
        if not hit(c, mouth=True):
            GATE_NOTE.append(f"face      {what} at {a:.2f}: no slot clear of the hair margin; y {c} sits on the hair above the face, 40 px+ under no chin - LOOK at it")
            CAPDBG[-1]["y"] = c
            return c
    GATE_ERR.append(f"FACE     {what} at {a:.2f}-{b:.2f}: no caption slot clears the face (with 40 px under its chin) and the name label - the face is too big or too low for this block. Frame it smaller (tall50 window, z<1, another take), shorten the block (no big word), move the WHO label, or capok after looking")
    return y0
for i, (st, en, k, ref, x, flags, seg) in enumerate(shots):
    d = en - st
    mode = x if isinstance(x, str) else ""
    if mode.startswith("tall"):
        x, mode = int(mode[4:]), "tall"
    strip_ = mode.startswith("strip")          # 2026-12-05 audit: 16:9 letterbox strip on black (Business Bulls x2, Corteiz, FOUNDED); "strip30" = framing 30% across
    isvid = k in VID or k == "V"
    if strip_:          # 2026-12-15: NO letterbox strips (Tal 2026-12-13 "they weren't vertical"; LESSONS: an explainer is full-frame
        # vertical). The shot is a FULL-FRAME cover crop, placed on the biggest face in it (CenterFace), else at the strip's own x.
        xs_ = int(mode[5:] or 50)
        fx_ = _cover_x(MEDIA[i]["src"] if i in MEDIA else f"photos/{ref}", (MEDIA[i]["ms"] + d / 2) if i in MEDIA else None, xs_)
        GATE_NOTE.append(f"strip->full shot {i} {seg} {ref} at {st:.2f}: full-frame crop at x {fx_}%" + (" (face)" if fx_ != xs_ else " (no face found: the strip's x)"))
        x, mode, strip_ = fx_, "", False
    style = "" if mode in ("band", "win", "wide") else (f"object-position:{x}% 50%;transform-origin:50% 38%;" if mode == "tall" else f"object-position:{x}% 30%;transform-origin:{x}% 34%;")
    if "grey" in flags.split():
        style += "filter:grayscale(1) brightness(.62) contrast(1.1);"
    if "dim" in flags.split():          # a bright busy picture under a title: darken it so the title reads (Inventions hook, 2026-11-24)
        style += "filter:brightness(.45) saturate(.85);"
    if "cine" in flags:
        style += "filter:grayscale(.9) contrast(1.15) brightness(.8);"
        h.append(f'      <div id="cine{i}" class="clip" data-start="{st:.2f}" data-duration="{d:.2f}" data-track-index="3"><div class="solid" id="cdim{i}" style="background:rgba(0,0,0,.15)"></div><div class="cinev" id="cv{i}" style="left:0;top:330px;width:1080px;height:1216px;border-radius:0"></div></div>')
        tl.append(f'tl.fromTo("#cdim{i}", {{opacity:0}}, {{opacity:1, duration:0.35}}, {st:.2f}); tl.fromTo("#cv{i}", {{opacity:0}}, {{opacity:1, duration:0.5}}, {st:.2f});')
        tl.append(f'tl.fromTo("#v{i}", {{scale:1.0}}, {{scale:1.16, duration:{d:.2f}, ease:"power1.in"}}, {st:.2f});')
        sfx += []
    if "door" in flags:
        sfx.append((st + 0.9, "door", 1.0))
    if "boots" in flags:
        sfx.append((st + 0.05, "boots", 2.0))
    if "run" in flags:
        sfx.append((st, "run", 2.2))
    if "thud" in flags:
        sfx.append((st + 0.95, "thud", 0.8))
    if "glass" in flags:
        sfx.append((st + 0.25, "glass", 0.8))
    if not isvid and "whip" not in flags and "tint" not in flags and "article" not in flags and seg != "end":
        pass
    if "pan" in flags.split():
        style += f"filter:url(#hb{i});"
        h.append(f'      <svg width="0" height="0" style="position:absolute"><filter id="hb{i}" x="-30%" y="0" width="160%" height="100%" color-interpolation-filters="sRGB"><feGaussianBlur id="hbg{i}" stdDeviation="0 0"/></filter></svg>')
    if GRADE:          # 2026-12-05 audit: every picture through the one grade (#hgrade, defined once below); stacks with grey/dim/cine/pan
        style = style.replace("filter:", "filter:url(#hgrade) ") if "filter:" in style else style + "filter:url(#hgrade);"
    cls = f" {mode}" if mode else ""
    if isvid:
        if i not in MEDIA:          # missing file: already in GATE_ERR, nothing is written
            continue
        src, ms = MEDIA[i]["src"], MEDIA[i]["ms"]          # the in-point the glitch gate settled (SNAPOFF, joins, clean spans)
        if mode == "inset":
            h.append(f'      <div id="pg{i}" class="clip" data-start="{st:.2f}" data-duration="{d:.2f}" data-track-index="30"><div class="solid" style="background:#f6f4ef"></div></div>')
        if mode in ("band", "tall", "wide"):
            h.append(f'      <video id="bg{i}" class="clip footage bandbg" src="{src}" data-start="{st:.2f}" data-duration="{d:.2f}" data-media-start="{ms}" data-track-index="30" muted playsinline></video>')
        h.append(f'      <video id="v{i}" class="clip footage{cls}" src="{src}" data-start="{st:.2f}" data-duration="{d:.2f}" data-media-start="{ms}" data-track-index="0" muted playsinline style="{style}"></video>')
    else:
        assert os.path.exists(f"photos/{ref}"), f"photos/{ref} is missing: it would render as a BLACK frame ({seg}, {st:.2f}s). Tal 2026-11-23: never anything empty on screen (LESSONS 249)"
        h.append(f'      <img id="v{i}" class="clip footage{cls}" src="photos/{ref}" data-start="{st:.2f}" data-duration="{d:.2f}" data-track-index="0" style="{style}" />')
    cred_ = PC.get(ref) or (PC.get(str(ref).split("@")[0] + "@0") if "@" in str(ref) else None) or ("ILLUSTRATION &middot; AI IMAGE" if (str(ref).startswith("g_") and k == "P") else None)          # 2026-12-06: fall back to the clip's @0 credit; only a g_ PHOTO is an AI still (real AP clips named g_* were labelled AI) or (getattr(S, "BITECREDIT", {}).get(seg) if k == "V" else None) or CREDIT.get("X" if k == "V" else k, "")
    if d >= 0.7 and seg != "end" and cred_:
        h.append(f'      <div id="cr{i}" class="clip" data-start="{st:.2f}" data-duration="{d:.2f}" data-track-index="1"><div class="credit{" lowc" if mode else ""}">{cred_}</div></div>')
    # movement: every shot pushes in gently; a still photo also slides; one punch-in only on a long shot
    small = bool(mode) or k == "V"
    k0, k1 = (1.0, 1.06) if small else (1.0, 1.10)
    fl = flags.split()
    z = next((float(f[1:]) for f in fl if re.fullmatch(r"z[\d.]+", f)), 1.0)
    k0, k1 = round(k0 * z, 3), round(k1 * z, 3)
    _pf = max([float(p_.split(":")[2]) if p_.count(":") > 1 else 1.6 for p_ in fl if p_.startswith("punch:")] or [1.0])
    SHOTGEO[i] = {"path": MEDIA[i]["src"] if i in MEDIA else f"photos/{ref}", "ts": [MEDIA[i]["ms"] + d * f_ for f_ in (0.15, 0.5, 0.85)] if i in MEDIA else [None],
                  "mode": mode, "x": x if isinstance(x, (int, float)) else 50, "k": (k0, max(k1, 1.16 if "cine" in flags else k1) * _pf)}
    num = next((f[4:].replace("_", " ") for f in fl if f.startswith("num:")), None)          # "_" = a space, as in title: ("18_HRS" printed raw, Sugihara V1)
    if num:
        # 330 px is right for "18"; "8,500+" ran off both edges (Save a Child's Heart V1, 2026-11-24): shrink to fit 960 px
        _em = sum(0.30 if c in ",." else 0.92 if c in "MW%" else 0.66 if c.isdigit() or c in "$+" else 0.72 for c in num) * 0.96 + 0.1
        _fs = int(min(230, 960 / max(_em, 0.1)))
        h.append(f'      <div id="bn{i}" class="clip" data-start="{st:.2f}" data-duration="{d:.2f}" data-track-index="4"><div class="bignum" id="bnt{i}" style="font-size:{_fs}px">{num}</div></div>')
        tl.append(f'tl.fromTo("#bnt{i}", {{scale:2.4, opacity:0}}, {{scale:1, opacity:1, duration:0.16, ease:"back.out(2.2)"}}, {st + 0.10:.2f}); tl.to("#bnt{i}", {{scale:1.08, duration:{max(0.1, d - 0.4):.2f}, ease:"none"}}, {st + 0.26:.2f}); tl.to("#bnt{i}", {{opacity:0, duration:0.10}}, {en - 0.12:.2f});')
        sfx.append((st + 0.08, "impact2", 1.2)); sfx.append((st + 0.06, "boom", 2.0))          # Tal 2026-11-26: "when I said 3.5 million, there should be a sound effect"
    for f_ in fl:
        if f_.startswith("arrow:"):          # arrow:X,Y  -> a hand-drawn gold arrow from the title up to the person ("this man", Tal 2026-10-08)
            av_ = [float(v) for v in f_[6:].split(",")]          # optional third number: how long the arrow stays (it may outlive its shot)
            ARROWS.append((i, st, av_[2] if len(av_) > 2 else d, av_[0], av_[1], av_[3] if len(av_) > 3 else 125))          # 4th number: how far from the face centre the tip stops (face radius + a margin)
        if f_.startswith("geo:"):            # geo:NAME -> S.GEO[NAME], a vector map that flies in and lights the place in gold (tools/geomap.py)
            _h, _t, _s = geo_zoom(f"gz{i}", st, d, S.GEO[f_[4:]], f"photos/_geo{i}", track=3)
            h.append(_h); tl += _t; sfx += [x for x in _s if not (CAPLOOK == "rolefont" and x[1] == "swish")]          # Founded has no whooshes (review 2026-12-06)
        if f_.startswith("map:"):            # map:NAME,lon,lat;NAME,lon,lat@lon0,lon1,lat0,lat1  -> route map with two pins
            pts_, box_ = f_[4:].split("@")
            MAPS.append((i, st, d, [(q.split(",")[0].replace("_", " "), float(q.split(",")[1]), float(q.split(",")[2])) for q in pts_.split(";")], [float(v) for v in box_.split(",")]))
        if f_.startswith("count:cap|"):
            # CAPTION-SLOT COUNTER (2026-12-05, Obsession reels: "her $788 ... $12,000" ticking in place of the caption).
            #   count:cap|LEAD|FROM..TO|SUFFIX|STAY     e.g.  count:cap|her|$788..$12,000   count:cap||0..3.5|_million   count:cap||-$800,000||2.4
            # FROM defaults to 0; the printed prefix ($, -$, +) and the format come from TO: commas if TO has them, decimals as TO has.
            # A new value every 2 frames (steps), linear over 22 frames, no card behind it: it sits where the caption sits and the
            # captions are hidden while it is up. STAY (seconds) may be longer than the shot: the hook counter keeps counting ACROSS
            # a cut. Sound: the counter tick + a chime on the final value (the "ding on counts").
            _, lead_, num_, *rest_ = f_.split(":", 1)[1].replace("_", " ").split("|")
            suf_ = rest_[0] if rest_ else ""
            stay_ = float(rest_[1]) if len(rest_) > 1 and rest_[1].strip() else d
            fr_, to_ = num_.split("..") if ".." in num_ else ("0", num_)
            pre_, v1_, dec_, com_ = _num_spec(to_)
            v0_ = _num_spec(fr_)[1]
            if v0_ == 0:          # 2026-12-15: never "0.0 million" on screen
                v0_ = _cstart(v1_, dec_)
            cd_ = min(22 / 30, stay_ * 0.6)
            c0_, cd_ = _croll(seg, st, stay_, cd_, v1_)
            if cd_ == 0:
                v0_ = v1_
            fmt0_ = f"{v0_:,.{dec_}f}" if com_ else f"{v0_:.{dec_}f}"
            top_ = 960 if CAPLOOK in ("obsession", "rolefont") else 1170          # rolefont: counters sit where the captions sit (Tal 2026-12-06: nothing jumps up and down)          # 2026-12-06: a counter on a caplow face shot goes under the chin too (Yoel/Yossi review)
            fs_ = 54 if CAPLOOK == "obsession" else 80
            lead_h = f'<span class="cqlead">{lead_.strip()} </span>' if lead_.strip() else ""
            h.append(f'      <div id="cq{i}" class="clip" data-start="{st:.2f}" data-duration="{stay_:.2f}" data-track-index="19"><div class="cqw" style="top:__CQTOP{i}__px;font-size:{fs_}px">{lead_h}<span class="cqn">{pre_}<span id="cqv{i}">{fmt0_}</span>{suf_}</span></div></div>')
            JSDEF.add("fmt")
            CQPOS.append((i, st, st + stay_, top_, fs_, len(re.sub(r"<[^>]+>", "", lead_ + pre_ + fmt0_ + suf_)) * fs_ * 0.62))
            if cd_ > 0:
                tl.append(f'(function(){{var o={{v:{v0_}}}, el=document.querySelector("#cqv{i}"); tl.fromTo(o, {{v:{v0_}}}, {{v:{v1_}, duration:{cd_:.3f}, ease:"steps({max(1, round(cd_ * 15))})", onUpdate:function(){{el.textContent=_fmtN(o.v,{dec_},{1 if com_ else 0});}}}}, {c0_:.2f});}})();')
            sfx += [] if CAPLOOK == "rolefont" else [(c0_, "mg_counter", 1.05), (c0_ + cd_, "mg_chime", 0.95)]
            CQSPAN.append((st, st + stay_))
        elif f_.startswith("count:"):          # count:#hex|lead|NUMBER|suffix  -> a number that rolls up (Motion Graphics starter kit: "count-up")
            col_, lead_, num_, *suf_ = f_.split(":", 1)[1].replace("_", " ").split("|")
            suf_ = suf_[0] if suf_ else ""
            _no_dark(col_, "count:")
            cd_ = min(1.05, d * 0.5)
            n1_ = int(num_)
            n0_ = int(_cstart(n1_, 0))          # 2026-12-15: never a "0" card; ~60 %, landed by the time the number is spoken
            c0_, cd_ = _croll(seg, st + 0.07, d, cd_, n1_)
            n0_ = n1_ if cd_ == 0 else n0_
            h.append(f'      <div id="cn{i}" class="clip" data-start="{st:.2f}" data-duration="{d:.2f}" data-track-index="4"><div class="solid" style="background:{col_}"></div><div class="tw" style="top:600px"><span class="lead" id="cnl{i}">{lead_}</span><span class="big" id="cnb{i}" style="font-size:300px">{n0_}</span><span class="cnsuf" id="cns{i}">{suf_}</span></div></div>')
            tl.append(f'tl.fromTo("#cnl{i}", {{opacity:0, y:18}}, {{opacity:1, y:0, duration:0.16}}, {st + 0.05:.2f}); ' + (f'(function(){{var o={{v:{n0_}}}, el=document.querySelector("#cnb{i}"); tl.fromTo(o, {{v:{n0_}}}, {{v:{n1_}, duration:{cd_:.2f}, ease:"power2.out", onUpdate:function(){{el.textContent=Math.round(o.v);}}}}, {c0_:.2f});}})(); ' if cd_ > 0 else "") + f'tl.fromTo("#cns{i}", {{opacity:0, y:24}}, {{opacity:1, y:0, duration:0.2, ease:"back.out(2)"}}, {c0_ + cd_:.2f}); tl.fromTo("#cnb{i}", {{scale:1}}, {{scale:1.1, duration:0.12, yoyo:true, repeat:1}}, {c0_ + cd_:.2f});')
            sfx += [] if CAPLOOK == "rolefont" else [(c0_, "mg_counter", 1.05), (c0_ + cd_, "mg_chime", 0.95)]
        if f_.startswith("check:"):          # check:#hex|title|item|item|item  -> a list that ticks itself ("checklist tick"), editorial paper look
            col_, ttl_, *items_ = f_.split(":", 1)[1].replace("_", " ").split("|")
            rows_ = "".join(f'<div class="ckrow" id="ck{i}_{q}"><span class="ckdot" id="ckd{i}_{q}">&#10003;</span><span class="cktxt">{it_}</span></div>' for q, it_ in enumerate(items_))
            h.append(f'      <div id="ckw{i}" class="clip" data-start="{st:.2f}" data-duration="{d:.2f}" data-track-index="4"><div class="solid" style="background:{col_}"></div><div class="ckwrap"><div class="ckrule"></div><div class="cktitle" id="ckt{i}">{ttl_}</div>{rows_}</div></div>')
            tl.append(f'tl.fromTo("#ckt{i}", {{opacity:0, y:20}}, {{opacity:1, y:0, duration:0.2}}, {st + 0.05:.2f});')
            for q in range(len(items_)):
                t_ = st + 0.35 + q * (d - 0.9) / len(items_)
                tl.append(f'tl.fromTo("#ck{i}_{q}", {{opacity:0, scale:0.6, y:40}}, {{opacity:1, scale:1, y:0, duration:0.3, ease:"back.out(2.2)"}}, {t_:.2f}); tl.fromTo("#ckd{i}_{q}", {{scale:0}}, {{scale:1, duration:0.2, ease:"back.out(3)"}}, {t_ + 0.14:.2f});')
                sfx += [(t_, "mg_pop", 0.17), (t_ + 0.14, "mg_success" if q == len(items_) - 1 else "mg_chime", 0.75 if q == len(items_) - 1 else 0.95)]          # a ding on every item (Tal: "when it pops up make a ding and nicer")
        if f_.startswith("title:") or f_.startswith("card:"):
            parts_ = f_.split(":", 1)[1].replace("_", " ").split("|")
            card = f_.startswith("card:")
            col = parts_.pop(0) if card else None
            if card: _no_dark(col, "card:")
            lead_, big_ = parts_[0], "<br />".join(parts_[1:])
            bg_ = f'<div class="solid" style="background:{col}"></div>' if card else ""
            top_ = 640 if card else (300 if mode == "inset" else 1090)
            fs_ = 104 if len(parts_) > 2 else (118 if len(big_) > 9 else (150 if len(big_) > 5 else 230))
            fs_ = min(fs_, int(1250 / max(1, max([len(x) for x in parts_[1:]] or [1]))))          # 2026-11-24: "THE RESORT CLOSES" (17 chars) at 118 px ran off both edges: cap by the longest big line
            h.append(f'      <div id="tw{i}" class="clip" data-start="{st:.2f}" data-duration="{d:.2f}" data-track-index="4">{bg_}<div class="tw{" dark" if mode == "inset" else ""}" style="top:{top_}px"><span class="lead" id="twl{i}">{lead_}</span><span class="big" id="twb{i}" style="font-size:{fs_}px">{big_}</span></div></div>')
            tl.append(f'tl.fromTo("#twl{i}", {{opacity:0, y:18}}, {{opacity:1, y:0, duration:0.16}}, {st + 0.05:.2f}); tl.fromTo("#twb{i}", {{opacity:0, scale:1.9}}, {{opacity:1, scale:1, duration:0.16, ease:"power4.out"}}, {st + min(0.45, d * 0.35):.2f}); tl.to("#twb{i}", {{scale:1.06, duration:{max(0.1, d - 0.7):.2f}, ease:"none"}}, {st + min(0.45, d * 0.35) + 0.16:.2f});')
            sfx.append((st + min(0.45, d * 0.35) - 0.02, "mg_pop", 0.17))
        if f_.startswith("wcard:"):
            # RED / WHITE WORD CARD (2026-12-05, Obsession: ~1 s flat #F6451C or #FFFFFF cards carrying the connecting phrase,
            # "the card IS the caption, a breath between pictures"). The card fills the whole shot, so the shot length is the card
            # length (give it a fixed share, e.g. -0.9). Hard cut in and out, no pop, no sound.
            #   wcard:red:Until_one_day        red card, white text, each word appears on its spoken start
            #   wcard:white:Rule_*number_one*  white card, black text; *...* = a highlighter sweep (7 frames) on its spoken start
            #   wcard:red+grain:Ten_years_later   + fine moving grain and a soft vignette (DfwmvCkydzn's grained red)
            #   wcard:red                      no text: the running caption carries on over the card (CAPLOOK "obsession" prints it
            #                                  black on a white card); with text, the captions are hidden for the shot
            # STYLE = red | white | #hex (+grain). Text: "_" = space, "|" = new line. Never a dark card (_no_dark).
            wp_ = f_.split(":", 2)
            sty_, wtxt_ = wp_[1], (wp_[2] if len(wp_) > 2 else "")
            mods_ = sty_.split("+")[1:]          # "+grain", "+type" (2026-12-05 audit: typed year card, Business Bulls DfPxxvsSp6E)
            grain_, type_ = "grain" in mods_, "type" in mods_
            sty_ = sty_.split("+")[0]
            wcol_ = {"red": "#F6451C", "white": "#FFFFFF", "deep": "#DB080E"}.get(sty_, sty_)          # "deep" = DgGWaDZRkwD's red #DB080E with a corner vignette (2026-12-05 audit)
            _no_dark(wcol_, "wcard:")
            _c = wcol_.lstrip("#")
            light_ = 0.2126 * int(_c[0:2], 16) + 0.7152 * int(_c[2:4], 16) + 0.0722 * int(_c[4:6], 16) > 180
            WCARDS.append((st, en, wcol_, bool(wtxt_), light_))
            wh_ = f'      <div id="wc{i}" class="clip" data-start="{st:.2f}" data-duration="{d:.2f}" data-track-index="4"><div class="solid" style="background:{wcol_}"></div>'
            if sty_ == "deep" and not grain_:
                wh_ += '<div class="wvig"></div>'
            if grain_:
                wh_ += f'<div class="wgrain" id="wg{i}"></div><div class="wvig"></div>'
                for q_ in range(int(d * 15) + 1):          # the grain moves on twos (a still grain reads as a dirty screen)
                    tl.append(f'tl.set("#wg{i}", {{x:{(q_ * 37) % 60 - 30}, y:{(q_ * 53) % 60 - 30}}}, {st + q_ / 15:.3f});')
            if wtxt_:
                toks_ = wtxt_.replace("|", " | ").replace("_", " ").split()
                plain_ = [w_.strip("*") for w_ in toks_ if w_ != "|"]
                ons_ = _onsets(plain_, seg, st, en)
                if ons_:          # never an EMPTY card: the first word is up ON the card's first frame (2026-12-15: it was only pulled when >0.12 s late,
                    ons_[0] = st - 0.02          # so 1-3 blank yellow frames opened 25 of 28 explainers' cards; the tween now sits before the clip starts)
                body_, q_, g_, inhl_ = "", 0, 0, False
                for w_ in toks_:
                    if w_ == "|":
                        body_ += "<br />"
                        continue
                    if w_.startswith("*") and not inhl_:
                        inhl_, g_ = True, g_ + 1
                        body_ += f'<span class="hlw" id="hl{i}_{g_}"><span class="hlb" id="hlb{i}_{g_}" style="background:{HLCOL if light_ else "#FDFAF7"}"></span>'
                        t_hl = ons_[q_]
                        tl.append(f'tl.fromTo("#hlb{i}_{g_}", {{scaleX:0}}, {{scaleX:1, duration:0.23, ease:"none"}}, {t_hl:.2f});')
                        if not light_:          # on a red card the bar is white and the marked words turn the card's red
                            tl.append(f'tl.fromTo("#hl{i}_{g_}", {{color:"#FDFAF7"}}, {{color:"{wcol_}", duration:0.01, ease:"none"}}, {t_hl + 0.1:.2f});')
                        sfx.append((t_hl, "marker", 0.6))
                    if type_:          # TYPED like a typewriter: one character after another from the first word's spoken start, TYPEFR frames
                        # apart, faster if needed so the last one lands 0.25 s before the card ends ("A year later" on a 1 s card
                        # typed per word left gaps "A yea  la" - first test render); a soft key tick each
                        chs_ = w_.strip("*")
                        if q_ == 0:
                            nall_ = sum(len(x_.strip("*")) for x_ in toks_ if x_ != "|")
                            tfr_ = min(TYPEFR / 30, max(1 / 30, (en - 0.25 - max(st, ons_[0] - 0.012)) / max(1, nall_)))
                            tch_ = [st - 0.02]          # 2026-12-15: the first character is on the card's first frame
                        body_ += f'<span class="wcw" id="wcw{i}_{q_}" style="opacity:1">' + "".join(f'<span class="wch" id="wch{i}_{q_}_{c_}">{ch_}</span>' for c_, ch_ in enumerate(chs_)) + "</span> "
                        for c_ in range(len(chs_)):
                            tc_ = min(en - 0.05, tch_[0])
                            tch_[0] = max(tch_[0], st)
                            tch_[0] += tfr_
                            tl.append(f'tl.fromTo("#wch{i}_{q_}_{c_}", {{opacity:0}}, {{opacity:1, duration:0.001, ease:"none"}}, {tc_:.3f});')
                            sfx.append((round(tc_, 3), "mg_tick", 0.09))
                        WTYPE[0] = True
                    else:
                        body_ += f'<span class="wcw" id="wcw{i}_{q_}">{w_.strip("*")}</span> '
                        tl.append(f'tl.fromTo("#wcw{i}_{q_}", {{opacity:0}}, {{opacity:1, duration:0.001, ease:"none"}}, {(st - 0.02) if q_ == 0 else max(st, ons_[q_] - 0.012):.3f});')
                    if w_.endswith("*") and inhl_ and (len(w_) > 1 or not w_.startswith("*")):
                        body_ = body_.rstrip() + "</span> "
                        inhl_ = False
                    q_ += 1
                if inhl_:
                    body_ += "</span>"
                _ln = max(len(x_) for x_ in wtxt_.replace("*", "").replace("_", " ").split("|"))
                wfs_ = min(WCARD_FS, int(940 / max(1, _ln * 0.56)))
                wh_ += f'<div class="wct" style="color:{"#0b0b0b" if light_ else "#FDFAF7"};font-size:{wfs_}px{";text-shadow:none" if light_ else ""}">{body_.strip()}</div>'
            WCH.append(wh_ + "</div>")          # placed after the shade layer (DOM order = stacking): the shade greyed a white card's top and bottom
        if f_.startswith("cuts:"):
            names_ = f_[5:].split(",")
            for q_, o_ in enumerate(names_):
                t_ = st + 0.25 + q_ * (d - 0.5) / len(names_)
                x_, y_, w_ = POS_BY_N[min(3, len(names_))][q_]
                if CAPLOOK == "arno":          # the arno title block sits mid-frame (to ~1470): a flag sticker goes under it, not on the gold word (Hanukkah V1)
                    y_ = max(y_, 1520)
                for z_ in range(3):
                    h.append(f'      <div class="clip" data-start="{st:.2f}" data-duration="{d:.2f}" data-track-index="{60 + q_ * 3 + z_}"><img id="ct{i}_{q_}_{z_}" class="cut" src="photos/{o_}{z_}.png" style="left:{x_ + w_ // 2}px;top:{y_}px;max-width:{w_}px;max-height:470px;width:auto;height:auto;opacity:0" /></div>')
                    tl.append(f'tl.fromTo("#ct{i}_{q_}_{z_}", {{xPercent:-50, scale:0.2, rotation:{-16 + q_ * 14}}}, {{xPercent:-50, scale:1, rotation:{-5 + q_ * 5}, duration:0.2, ease:"back.out(2.2)"}}, {t_:.2f});')
                    for w2_ in range(int((en - t_) * 6)):
                        tl.append(f'tl.set("#ct{i}_{q_}_{z_}", {{opacity:{1 if w2_ % 3 == z_ else 0}}}, {t_ + w2_ / 6:.3f});')
                sfx += [(t_, "slap", 0.38), (t_ + 0.18, "pop", 0.72)]
    tag = next((f[4:] for f in re.findall(r"tag:[A-Z ,.'0-9]+?(?= [a-z]|$)", flags)), None)
    if tag:
        h.append(f'      <div id="tg{i}" class="clip" data-start="{st:.2f}" data-duration="{min(d + 0.9, 1.8):.2f}" data-track-index="8"><div class="tagchip" id="tgc{i}">{tag.strip()}</div></div>')
        tl.append(f'tl.fromTo("#tgc{i}", {{scale:1.9, opacity:0, rotation:-7}}, {{scale:1, opacity:1, rotation:-3, duration:0.12, ease:"power4.out"}}, {st + 0.06:.2f}); tl.to("#tgc{i}", {{opacity:0, duration:0.10}}, {st + min(d + 0.9, 1.8) - 0.12:.2f});')
        sfx.append((st + 0.05, "stamp", 0.48))
    # ---- 2026-12-05 audit build: flag stickers on the spoken word, chapter white flash / light leak, headline-box hook ----
    flg_ = [f_ for f_ in fl if f_.startswith("flag:")]
    for q_, f_ in enumerate(flg_):
        # FLAG ON THE WORD (Tal on Birhan x2, Nvidia, Flight 1073: "put flags of the country"). flag:CODE@WORD[@X,Y]
        #   flag:ae@Emirates   flag:gb@London@540,600   (X,Y = the sticker's centre; default: centred, under the arno block / top third)
        # The PNG is photos/flag_CODE.png; if missing it is copied from ai-story-kit/flags/CODE.png (put any new flag there once).
        # White sticker border, drop shadow, -4 deg; pops in (0.2 s back-out from 20 %) on the word's spoken start, stays to the
        # end of the shot; slap + pop sound. Two or three flags in one shot spread across the frame. Never a political flag.
        bits_ = f_[5:].split("@")
        code_, fw_ = bits_[0].lower(), (bits_[1] if len(bits_) > 1 else "")
        fp_ = f"photos/flag_{code_}.png"
        if not os.path.exists(fp_):
            src_ = os.path.join(KIT, "flags", code_ + ".png")
            if not os.path.exists(src_):
                raise SystemExit(f"engine: flag:{code_} - no {fp_} and no {src_}. Put the flag PNG in ai-story-kit/flags/{code_}.png (LESSONS 249: never an empty pop)")
            __import__("shutil").copy(src_, fp_)
        tf_ = _onsets([fw_], seg, st, en)[0] if fw_ else st + 0.15
        tf_ = min(max(st, tf_), en - 0.3)
        nf_ = min(3, len(flg_))
        cx_, cy_ = ([540], [270, 810], [200, 540, 880])[nf_ - 1][min(q_, nf_ - 1)], (1660 if CAPLOOK == "arno" else 520)
        if strip_ and STRIPTOP != 656:          # 2026-12-07 Yoel: y 520 is inside a raised strip (often a face) - sit on the black under the caption
            cy_ = 1210
        if len(bits_) > 2:
            cx_, cy_ = [float(v) for v in bits_[2].split(",")]
        fwid_ = 300 if nf_ < 3 else 250
        FLAGOUT.append(f'      <div id="fgc{i}_{q_}" class="clip" data-start="{tf_:.2f}" data-duration="{en - tf_:.2f}" data-track-index="{40 + q_}"><img id="fg{i}_{q_}" class="flagst" src="{fp_}" style="left:{cx_:.0f}px;top:{cy_:.0f}px;width:{fwid_}px" /></div>')
        tl.append(f'tl.fromTo("#fg{i}_{q_}", {{xPercent:-50, yPercent:-50, scale:0.2, rotation:-16, opacity:0}}, {{xPercent:-50, yPercent:-50, scale:1, rotation:-4, opacity:1, duration:0.2, ease:"back.out(2.2)"}}, {tf_:.2f});')
        sfx += [(tf_, "slap", 0.38), (tf_ + 0.12, "pop", 0.72)]
    if "hit" in fl and IMPACTS:          # a person's introduction (one group photo cropped to each person on the name: same photo, z1.8 + x%)
        sfx += [(st, "impact2", 1.2), (st, "boomshort", 1.0)]
    if "wflash" in fl and i > 0 and False:          # 2026-12-15: no white flash (Tal 2026-12-05 "the white smear transitions"; audit: read as glitches)          # CHAPTER WHITE FLASH (Business Bulls x2, ~10 frames, WITHOUT their glitch, which Tal rejected): up over the last 2 frames of the old shot, pure white 3 frames, fades over 5
        h.append(f'      <div id="wx{i}" class="clip" data-start="{st - 0.07:.2f}" data-duration="0.37" data-track-index="7"><div class="solid" id="wxs{i}" style="background:#fff;opacity:0"></div></div>')
        tl.append(f'tl.fromTo("#wxs{i}", {{opacity:0}}, {{opacity:1, duration:0.06, ease:"none"}}, {st - 0.07:.2f}); tl.to("#wxs{i}", {{opacity:0, duration:0.17, ease:"power1.in"}}, {st + 0.10:.2f});')
        sfx.append((st - 0.30, "whoosh", 0.57))
    if "leak" in fl and i > 0:          # LIGHT-LEAK BURN into this shot (SA Fabian / Nissim / Birhan chapter changes; deploy look already does it into each bite)
        h.append(f'      <div id="lx{i}" class="clip" data-start="{st - 0.18:.2f}" data-duration="0.40" data-track-index="18"><div class="leakh" id="lxh{i}"></div></div>')
        tl.append(f'tl.fromTo("#lxh{i}", {{opacity:0, xPercent:12}}, {{opacity:1, xPercent:0, duration:0.17, ease:"power2.in"}}, {st - 0.18:.2f}); tl.to("#lxh{i}", {{opacity:0, xPercent:-10, duration:0.2, ease:"power2.out"}}, {st:.2f});')
        sfx.append((st - 0.05, "whoosh", 0.4))
    hb_ = next((f_ for f_ in fl if f_.startswith("hbox:")), None)
    if hb_:
        # HEADLINE-BOX HOOK (Business Bulls DgfgxCjNsPx + DfPxxvsSp6E): the spoken hook printed as a static headline - black caps on a
        # white box at ~0.68 of the height - with a small gold tag above it, over photos that cut every 9-12 frames. No animation.
        #   hbox:MEET_THE_FOUNDER|THIS_24-YEAR-OLD_BUILT/A_$37_MILLION_EMPIRE@4.5     "_" = space, "/" = new line, @STAY seconds
        # STAY may outlive the shot (the box rides over the next quick shots); the captions are hidden while it is up.
        body_hb, _, sty_hb = hb_[5:].partition("@")
        tag_hb, _, head_hb = body_hb.partition("|")
        stay_hb = float(sty_hb) if sty_hb else d
        lines_hb = [x_.replace("_", " ") for x_ in head_hb.split("/")]
        fs_hb = min(64, int(880 / max(1, max(len(x_) for x_ in lines_hb) * 0.62)))
        h.append(f'      <div id="hb{i}" class="clip" data-start="{st:.2f}" data-duration="{stay_hb:.2f}" data-track-index="20"><div class="hbwrap">'
                 + (f'<div class="hbtag">{tag_hb.replace("_", " ")}</div>' if tag_hb else "")
                 + f'<div class="hbbox" style="font-size:{fs_hb}px">{"<br />".join(lines_hb)}</div></div></div>')
        HBSPAN.append((st, st + stay_hb))
    if i > 0 and seg != "end":
        if "whip" in fl:                                  # a whip already has its whoosh: add a quick flash
            pass          # 2026-12-15: the whip's white veil is gone (a hard cut + its scale pop and whoosh)
        elif "tint" not in fl and "cine" not in fl:        # every other cut clicks
            pass                                           # house model: no click on an ordinary cut (LESSONS 125)
    if "bigflash" in fl:          # 2026-12-15: sound only, the white frame is gone
        sfx.append((st - 0.02, "boomshort", 1.0))
    if "flash" in fl:          # 2026-12-15: sound only, the white frame is gone
        sfx.append((st - 0.08, "whoosh", 0.57))          # Sheikh Musa reel: every flash/whip transition has its whoosh
    if "pop1" in fl:          # a cut-out pop-in landing 3 frames into the shot (Tal's Arno & Mubin pop, 2026-12-05)
        sfx.append((st + 0.10, "pop", 0.72))
    if "thud0" in fl:
        sfx.append((st, "thud", 0.8))
    if "door0" in fl:
        sfx.append((st, "door", 1.0))
    if "shim" in fl:
        sfx.append((st + 0.1, "shimmer", 2.48))
    drift = 0 if (isvid or "still" in flags) else (-1) ** i * 18
    # 2026-12-16: the slide must go TOWARD the side the push-in grows. The zoom is anchored at the framing point (transform-origin
    # x%), so at x 100% the picture only grows to the left: a slide to the left then uncovered a black strip on the RIGHT edge
    # (Emmanuel Acho p_kids2, x 100%). Framed right of centre -> slide right; left of centre -> slide left; centre -> alternate.
    try:
        ox_ = 50.0 if mode in ("band", "win", "wide", "tall") else float(x)
    except (TypeError, ValueError):
        ox_ = 50.0
    if drift and ox_ > 50:
        drift = -18          # ends at x +18 (moves right)
    elif drift and ox_ < 50:
        drift = 18           # ends at x -18 (moves left)
    t0 = st
    if "pan" in flags.split():          # Sheikh Musa reference: whip pan, sideways smear (not a scale pop), 0.28 s, whoosh
        dp_ = round(min(0.28, max(0.04, d * 0.5)), 2)          # 2026-12-15b: never longer than half the shot (a 0.2 s shot gave a negative push duration)
        tl.append(f'tl.fromTo("#hbg{i}", {{attr:{{stdDeviation:"80 0"}}}}, {{attr:{{stdDeviation:"0 0"}}, duration:{dp_}, ease:"power2.out"}}, {st:.2f});')
        tl.append(f'tl.fromTo("#v{i}", {{x:300}}, {{x:0, duration:{dp_}, ease:"power3.out"}}, {st:.2f});')
        sfx.append((st - 0.06, "whoosh-short", 0.57))
        t0 = st + dp_
    if "whip" in flags:
        dw_ = round(min(0.26, max(0.04, d * 0.5)), 2)          # 2026-12-15b: a whip on a shot of <= 0.26 s gave the push-in a NEGATIVE duration
        tl.append(f'tl.fromTo("#v{i}", {{scale:{round(k0 * (1.10 if small else 1.16), 3)}}}, {{scale:{k0}, duration:{dw_}, ease:"power3.out"}}, {st:.2f});')
        sfx.append((st - 0.05, "whoosh-short", 0.57))
        t0 = st + dw_
    pun_ = next((f_ for f_ in fl if f_.startswith("punch:")), None)
    if pun_ and "cine" not in flags:
        # PUNCH-IN ON A WORD (Corteiz De9Mk8GphXi x2: the same photo jumps ~1.6x on a spoken word, with an air whoosh into it).
        #   punch:Nike        punch:Nike:1.8        (the word's spoken start inside this shot; factor default 1.6)
        # The slow push carries on before and after the jump. Zooms about the shot's framing point (x% across, 34% down).
        pw_, _, pf_ = pun_[6:].partition(":")
        pf_ = float(pf_) if pf_ else 1.6
        tp_ = min(max(t0 + 0.12, _onsets([pw_], seg, st, en)[0]), en - 0.12)
        ks_, ke_ = (k0, k0) if "still" in flags else (k0, k1)
        r_ = (tp_ - t0) / max(0.01, en - t0)
        km_, xm_ = round(ks_ + (ke_ - ks_) * r_, 4), round(-drift * r_, 2)          # 2026-12-16: the slide starts at x 0 (see below)
        tl.append(f'tl.fromTo("#v{i}", {{scale:{ks_}, x:0}}, {{scale:{km_}, x:{xm_}, duration:{tp_ - t0:.2f}, ease:"none"}}, {t0:.2f});')
        tl.append(f'tl.fromTo("#v{i}", {{scale:{round(km_ * pf_, 4)}, x:{xm_}}}, {{scale:{round(ke_ * pf_, 4)}, x:{-drift}, duration:{en - tp_:.2f}, ease:"none", immediateRender:false}}, {tp_:.2f});')
        sfx.append((tp_ - 0.42, "whoosh", 0.57))
    elif d >= 99 and "still" not in flags:          # the mid-shot punch-in read as a cut: off
        mid = t0 + (en - t0) / 2
        tl.append(f'tl.fromTo("#v{i}", {{scale:{k0}, x:0}}, {{scale:{k1}, x:0, duration:{mid - t0:.2f}, ease:"none"}}, {t0:.2f});')
        tl.append(f'tl.fromTo("#v{i}", {{scale:{k1 + 0.14:.2f}, x:0}}, {{scale:{k1 + 0.2:.2f}, x:{-drift}, duration:{en - mid:.2f}, ease:"none"}}, {mid:.2f});')
    elif "still" not in flags and "cine" not in flags:
        pv_ = PUSHEND.get(i - 1)
        if pv_ and k == "P" and pv_[0] == (ref, x, z) and t0 == st and i - 1 >= 0 and abs(shots[i - 1][1] - st) < 0.02:
            # 2026-12-15b: the SAME photo cut to itself at the same framing restarted the push-in (a visible jump back): carry it on
            ks_, xs_ = pv_[1], pv_[2]
            ke_ = round(ks_ + (k1 - k0), 4)          # the same push a fresh shot gets, from where the last one stopped
            tl.append(f'tl.fromTo("#v{i}", {{scale:{ks_}, x:{xs_}}}, {{scale:{ke_}, x:{xs_}, duration:{max(0.04, en - t0):.2f}, ease:"none"}}, {t0:.2f});')
            GATE_NOTE.append(f"photo     shot {i} {seg} {ref} at {st:.2f}: the same photo at the same framing as the shot before - its push-in carries on (scale {ks_} -> {ke_}) instead of jumping back")
            PUSHEND[i] = ((ref, x, z), ke_, xs_, pv_[3])
        else:
            # 2026-12-16: the slide used to run x +18 -> -18 from scale 1.0, so its first frames uncovered an 18 px BLACK strip down one
            # edge (head-covering V4: 12 of 19 photo shots). It now runs x 0 -> -18: the push-in always covers the slide (at scale 1+0.06t
            # the margin is 32t px each side, the slide 18t px). Same zoom as before, so the face gate's measurements still hold.
            tl.append(f'tl.fromTo("#v{i}", {{scale:{k0}, x:0}}, {{scale:{k1}, x:{-drift}, duration:{max(0.04, en - t0):.2f}, ease:"none"}}, {t0:.2f});')
            if k == "P":
                PUSHEND[i] = ((ref, x, z), k1, -drift, max(0.1, en - t0))
    if "tint" in flags:
        h.append(f'      <div id="tn{i}" class="clip" data-start="{st:.2f}" data-duration="{d:.2f}" data-track-index="3"><div class="solid" style="background:{GOLD};mix-blend-mode:multiply"></div><div class="solid" style="background:rgba(250,204,39,.25)"></div></div>')
        sfx.append((st, "click", 0.2))
h.append(f'      <div id="shade" class="clip" data-start="0" data-duration="{DUR}" data-track-index="2"><div class="shade"></div></div>')
h += WCH          # word cards sit above the shade, under the logo and captions
h += FLAGOUT          # flag stickers too (2026-12-05 audit)
if GRADE:          # the one grade: a warm tone curve that rolls the highlights off (white -> ~0.84 R / 0.80 G / 0.72 B) + saturation 1.35
    h.insert(0, '      <svg width="0" height="0" style="position:absolute"><filter id="hgrade" x="0" y="0" width="100%" height="100%" color-interpolation-filters="sRGB">'
             '<feComponentTransfer><feFuncR type="table" tableValues="0.02 0.27 0.52 0.72 0.84"/><feFuncG type="table" tableValues="0.015 0.25 0.49 0.68 0.80"/>'
             '<feFuncB type="table" tableValues="0.01 0.21 0.43 0.61 0.72"/></feComponentTransfer><feColorMatrix type="saturate" values="1.35"/></filter></svg>')
if IMPACTS:          # DgGWaDZRkwD: ~1 hit per 6.5 s, NOT on every cut - person intros, dates, the end (shot flag "hit" adds one at a shot start)
    hits_ = [T[sg_][0] + 0.02 for sg_ in WHO if sg_ in T]
    for sg_, ws_ in WORDS.items():
        if sg_ in T:
            hits_ += [T[sg_][0] + w_["start"] for w_ in ws_ if re.match(r"^\W*(1[5-9]\d\d|20\d\d)s?\b", w_["word"])]
    lastseg_ = SEQ[-1][0]
    if WORDS.get(lastseg_):
        hits_.append(T[lastseg_][0] + WORDS[lastseg_][-1]["start"])
    kept_ = []
    for x_ in sorted(hits_):
        if not kept_ or x_ - kept_[-1] >= 1.5:
            kept_.append(x_)
    for x_ in kept_:
        sfx += [(x_, "impact2", 1.2), (x_, "boomshort", 1.0)]
if CUTTICK:          # 2026-12-05 audit: a faint shutter tick on every plain picture change (Corteiz: air-band +16 dB at cuts vs +6 random)
    db_ = -8.0 if CUTTICK is True else float(CUTTICK)
    tick_ = f"tick_soft{abs(int(db_))}"
    if not os.path.exists(f"sfx/{tick_}.wav"):
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "sfx/shutter.wav", "-af", f"volume={db_}dB", f"sfx/{tick_}.wav"])
    for i_, s_ in enumerate(shots):
        if i_ and s_[6] != "end" and not set(s_[5].split()) & {"whip", "pan", "flash", "bigflash", "wflash", "leak"}:
            sfx.append((s_[0], tick_, 0.48))
h.append(f'      <div id="logo" class="clip" data-start="0" data-duration="{DUR}" data-track-index="9"><div class="wordmark"><span class="w1">THE</span><span class="w2">SOCIAL</span><span class="w3">ACCORDS</span></div></div>')
for _a, _b, _c, _t, _l in WCARDS:          # on a light (yellow/white) card the white+gold wordmark vanished (hyperframes check contrast 1.3:1, 2026-12-06): print it dark while the card is up
    if _l:
        tl.append(f'tl.set(["#logo .w1", "#logo .w2", "#logo .w3"], {{color:"#1a1410", textShadow:"none"}}, {_a:.3f}); tl.set(["#logo .w1", "#logo .w2", "#logo .w3"], {{color:"", textShadow:""}}, {_b:.3f});')


def shot_of(flag):
    return next((s for s in shots if flag in s[5].split()), None)


def arrow(aid, start, d, path, head, plen=1500):
    h.append(f'''      <div id="{aid}" class="clip" data-start="{start:.2f}" data-duration="{d:.2f}" data-track-index="6">
        <svg class="arrow" width="1080" height="1920" viewBox="0 0 1080 1920"><defs><mask id="{aid}m"><path id="{aid}p" d="{path}" fill="none" stroke="#fff" stroke-width="30" stroke-linecap="round"/></mask></defs>
        <g mask="url(#{aid}m)"><path d="{path}" fill="none" stroke="{GOLD}" stroke-width="12" stroke-linecap="round"/></g>
        <path id="{aid}h" d="{head}" fill="none" stroke="{GOLD}" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/></svg></div>''')
    tl.append(f'gsap.set("#{aid}p", {{strokeDasharray:{plen}, strokeDashoffset:{plen}}}); tl.to("#{aid}p", {{strokeDashoffset:0, duration:0.24, ease:"power2.out"}}, {start + 0.02:.2f});')
    tl.append(f'tl.fromTo("#{aid}h", {{opacity:0, scale:0.3, transformOrigin:"50% 50%"}}, {{opacity:1, scale:1, duration:0.10, ease:"back.out(3)"}}, {start + 0.22:.2f});')
    sfx.append((start + 0.04, "marker", 0.6))


import math
for i_, st_, d_, ax_, ay_, pb_ in ARROWS:
    sx_, sy_ = (880.0, 1060.0) if ax_ < 620 else (200.0, 1060.0)
    # Tal 2026-11-26 (Parastoo): "the arrow should be smaller and just faster. It was way too long. Again." - it now starts
    # 330 px from the face (was from the far corner, ~800 px), thinner, and draws in 0.24 s
    _dx, _dy = sx_ - ax_, sy_ - ay_
    _L = max(1.0, math.hypot(_dx, _dy))
    sx_, sy_ = ax_ + _dx * 330 / _L, ay_ + _dy * 330 / _L
    cx_, cy_ = sx_ + (70 if ax_ < 620 else -70), (sy_ + ay_) / 2
    ang_ = math.atan2(ay_ - cy_, ax_ - cx_)
    ax_, ay_ = ax_ - pb_ * math.cos(ang_), ay_ - pb_ * math.sin(ang_)          # the tip stops beside the head and points at the person: it never lies across the face (Tal, 2026-10-09)
    hd_ = " ".join(f"{'M' if k == 0 else 'L'}{ax_ - 52 * math.cos(ang_ + t_):.0f} {ay_ - 52 * math.sin(ang_ + t_):.0f} L{ax_:.0f} {ay_:.0f}" for k, t_ in enumerate((0.5, -0.5)))
    arrow(f"ar{i_}_{int(ax_)}", st_ + 0.18, max(0.5, d_ - 0.18), f"M{sx_:.0f} {sy_:.0f} Q {cx_:.0f} {cy_:.0f}, {ax_:.0f} {ay_:.0f}", hd_)
for i_, st_, d_, pts_, box_ in MAPS:
    _h, _t, _s = route_map(f"mp{i_}", st_, d_, pts_, f"photos/_map{i_}.jpg", box_[0], box_[1], box_[2], box_[3], track=3)
    h.append(_h); tl += _t; sfx += [(x[0], x[1], 0.6) if len(x) == 2 else x for x in _s]
FOUNDED_SFX = CAPLOOK == "rolefont"          # Founded: no light leaks, risers, whooshes or counter ticks (reviews 2026-12-06; Tal: "never Deploy orange")
if LOOK == "deploy":          # HOUSE transitions + texture (Tal's Oasis/Yahunda, 2026-11-23)
    import shutil as _sh
    os.makedirs("fonts", exist_ok=True)
    if not os.path.exists("fonts/Anton-Regular.ttf"):
        _sh.copy(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../assets/brand/fonts/Anton-Regular.ttf"), "fonts/")
    for n_, (seg_, g_) in enumerate(SEQ):          # a light leak (+ a riser ending on it) into each of the subject's own bites after the first
        if n_ and seg_.startswith("b") and not FOUNDED_SFX:
            t0_ = T[seg_][0]
            h.append(f'      <div id="lk{n_}" class="clip" data-start="{t0_ - 0.18:.2f}" data-duration="0.40" data-track-index="18"><div class="leakh" id="lkh{n_}"></div></div>')
            tl.append(f'tl.fromTo("#lkh{n_}", {{opacity:0, xPercent:12}}, {{opacity:1, xPercent:0, duration:0.17, ease:"power2.in"}}, {t0_ - 0.18:.2f}); tl.to("#lkh{n_}", {{opacity:0, xPercent:-10, duration:0.2, ease:"power2.out"}}, {t0_:.2f});')
            sfx += [(t0_ - 1.25, "riser", 0.3), (t0_ - 0.05, "whoosh", 0.4)]
    for i_, (st_, en_, k_, ref_, x_, fl_, seg_) in enumerate(shots):          # faint halftone on B-roll photos (never on an article page)
        if k_ == "P" and not str(ref_).startswith("cnn") and en_ - st_ > 0.3 and "wcard:" not in fl_ and not FOUNDED_SFX:          # no halftone in the Founded look: a 7 px dot grid over zooming photos shimmers on a phone (glitch suspect, 2026-12-06)          # never over a word card (the dots printed on the red)
            h.append(f'      <div id="ht{i_}" class="clip" data-start="{st_:.2f}" data-duration="{en_ - st_:.2f}" data-track-index="2"><div class="halftone"></div></div>')
a = shots[0]
if not getattr(S, "NO_GLOW", False):          # NO_GLOW = True: no gold screen-glow on the first shot (review 2026-12-05: it tinted the hook's Bahrain flag orange and haloed Thaha's cut-out)
    h.append(f'      <div id="open" class="clip" data-start="{a[0]:.2f}" data-duration="{a[1] - a[0]:.2f}" data-track-index="3"><div class="glow" id="glow"></div></div>')
    tl.append('tl.fromTo("#glow", {opacity:0, yPercent:30}, {opacity:1, yPercent:0, duration:0.3, ease:"power2.out"}, 0);')
ART = (-9, -9)
# the end card
e0 = VOICE_END
if LOOK == "deploy":          # the last picture holds 0.4 s, then his outro is joined on after the render
    pass
else:
    h.append(f'''      <div id="end" class="clip" data-start="{e0:.2f}" data-duration="{DUR - e0:.2f}" data-track-index="7"><div class="dim" style="background:rgba(8,6,5,.82)"></div>
            <div class="endwrap" id="endw"><div class="e1" id="e1">{END[0]}<span class="strike" id="estr"></span></div><div class="e2" id="e2">{END[1]}</div><div class="e3" id="e3">FOLLOW THE SOCIAL ACCORDS<br />FOR STORIES THAT UNITE PEOPLE</div></div></div>''')
    tl.append(f'tl.fromTo("#e1", {{opacity:0, scale:1.3}}, {{opacity:1, scale:1, duration:0.2, ease:"power3.out"}}, {e0 + 0.10:.2f});')
    tl.append(f'tl.fromTo("#estr", {{scaleX:0}}, {{scaleX:1, duration:0.32, ease:"power2.inOut"}}, {e0 + 0.65:.2f}); tl.to("#e1", {{opacity:0.45, duration:0.25}}, {e0 + 0.90:.2f});')
    tl.append(f'tl.fromTo("#e2", {{opacity:0, scale:0.5, y:40}}, {{opacity:1, scale:1, y:0, duration:0.26, ease:"back.out(2.2)"}}, {e0 + 1.10:.2f}); tl.fromTo("#e3", {{opacity:0}}, {{opacity:1, duration:0.3}}, {e0 + 1.70:.2f});')
    tl.append(f'tl.fromTo("#endw", {{scale:1}}, {{scale:1.07, duration:{DUR - e0:.2f}, ease:"none"}}, {e0:.2f});')
    sfx += [(e0 + 0.02, "whoosh", 0.57), (e0 + 0.62, "whoosh-short", 0.57), (e0 + 1.08, "boom", 2.0), (e0 + 1.12, "pianohi", 2.0), (e0 + 1.15, "shimmer", 2.48),  ]
sfx += [(0.02, "pop", 0.72), (T[next(n for n, g in SEQ if not n.startswith("h"))][0] - 0.02, "impact", 1.2)]

# ---- 3. captions: one pill at a time, never two on screen, under the face when someone is on camera ----------
def win_at(t):
    s = next((s for s in shots if s[0] <= t < s[1]), None)
    return bool(s) and isinstance(s[4], str)


def tall_at(t):
    s = next((s for s in shots if s[0] <= t < s[1]), None)
    return bool(s) and isinstance(s[4], str) and s[4].startswith("tall")


NUMSHOT = [(s_[0], s_[1]) for s_ in shots if "num:" in s_[5]]          # a number on screen is never also written in the caption
NUMWORD = re.compile(r"\d|\b(hundred|thousand|million|billion|eighteen|fifty|sixty|seventy|eighty|ninety)\b", re.I)
def _captop(t):          # arno title block: a shot flagged "caplow" (a face high in frame) takes the block lower, onto the chest (Thaha V2: "HER SHOP" sat on his glasses)
    s_ = next((s for s in shots if s[0] <= t + 0.05 < s[1]), None)
    # Tal 2026-12-05 (Thaha V2 "37 YEARS", "JUST AS", "ABOUT RELIGION"): on a BAND shot the faces sit at the top of the band, right
    # under a top title - the block goes to the middle instead, over their bodies (his Arno "BUT NOW" sits there too)
    # 2026-12-05 later, after three notes ("move this to the middle") Tal wants the MIDDLE everywhere: in arno look the block sits
    # mid-frame (y 1180) on every shot; only a shot flagged "captop" (the hook's pop-ins, his Arno opener) keeps it at the top
    if CAPLOOK != "arno":
        return CAPTOP
    return 290 if (s_ and "captop" in s_[5].split()) else 1180


HIDE = [(s_[0], s_[1]) for s_ in shots if "nocap" in s_[5] or "title:" in s_[5] or "card:" in s_[5].replace("wcard:", "") or "count:" in s_[5] or "check:" in s_[5] or "map:" in s_[5]]      # the words are already on screen as a title
HIDE += [(a_, b_) for a_, b_, _c, txt_, _l in WCARDS if txt_] + CQSPAN          # a word card with its own text, or a caption-slot counter, IS the caption
HIDE += HBSPAN          # a headline-box hook IS the caption while it is up (2026-12-05 audit)
caps = []
for seg, g in SEQ:
    if not TEXT[seg]:
        continue
    phrases = [p.strip() for p in TEXT[seg].split("|")]
    ws = WORDS[seg]
    total = sum(len(re.sub(r"[*“”~]", "", p).split()) for p in phrases)
    idx = 0
    for p in phrases:
        whole_ = p.startswith("!")
        p = p[1:] if whole_ else p
        n_ = len(p.split())
        j = min(len(ws) - 1, round(idx * len(ws) / total))
        t_ = T[seg][0] + ws[j]["start"]
        key = next((T[seg][0] + ws[min(len(ws) - 1, round((idx + q) * len(ws) / total))]["start"] for q, wd in enumerate(p.split()) if "*" in wd), None)
        idx += n_
        pe_ = T[seg][0] + ws[min(len(ws) - 1, round(idx * len(ws) / total))]["start"] if idx < total else T[seg][1]          # when the next phrase starts
        if p.startswith("~") or any(a_ - 0.15 <= t_ < b_ - 0.05 for a_, b_ in HIDE) or (NUMWORD.search(p) and any(t_ < b_ and pe_ > a_ + 0.05 for a_, b_ in NUMSHOT)):          # any overlap with a num: shot ("saved 669 children" started 0.3 s before the 669, Winton 2026-11-24)
            continue
        p_ = re.sub(r"[“”�~]", "", p).strip()
        if whole_:                                     # "!": the whole phrase is the big caption
            p_, key = "\u2063" + '<span class="k">' + p_.replace("*", "") + "</span>", t_
        elif "*" in p_:                                  # the key words (from the star on) go gold, like their newest reels
            p_ = p_.split("*", 1)[0] + '<span class="k">' + p_.split("*", 1)[1].replace("*", "") + "</span>"
        tws_ = [T[seg][0] + ws[min(len(ws) - 1, round((idx - n_ + q) * len(ws) / total))]["start"] for q in range(n_)]          # each word's own start, for the word-by-word pop
        caps.append([t_, p_, seg, key, tws_])
caps.sort(key=lambda c: c[0])
for i in range(1, len(caps)):          # two phrases can never share a start (Whisper sometimes hears fewer words)
    caps[i][0] = max(caps[i][0], caps[i - 1][0] + 0.35)
LAST_BIG = [-9.0]
STORYOUT = []
# every whole-line big caption ("!") in the hook takes ONE size, the smallest that fits them all (the reference pair matches)
_hook = [re.sub(r"<[^>]+>|&[#a-z0-9]+;", "x", c[1].lstrip("⁣")) for c in caps if c[1].startswith("⁣") and c[0] < 8]
def _halves(t):
    w_ = t.split()
    if len(t) <= 16 or len(w_) < 2:
        return [t]
    best = min(range(1, len(w_)), key=lambda k: abs(len(" ".join(w_[:k])) - len(" ".join(w_[k:]))))
    return [" ".join(w_[:best]), " ".join(w_[best:])]


def _wfs(t):
    return int(1650 / max(1, max(len(x) for x in _halves(t))))


HOOK_FS = min([140] + [_wfs(re.sub(r"[,.;:!?]+$", "", x_)) for x_ in _hook])
PULLED = set()
if CAPLOOK == "rolefont":          # a blank light card that cuts in before its first word sat EMPTY (Shared Gold) - pull that word to the card's first frame,
    for i_, c_ in enumerate(caps):          # but ONLY if no caption is already on screen there (Victor: "he says," printed over "sold OxyContin,")
        wcp_ = next((w_ for w_ in WCARDS if w_[4] and not w_[3] and w_[0] < c_[0] - 0.001 and c_[0] - w_[0] <= 0.9), None)          # 2026-12-15: ANY lateness (was > 0.12 s: 1-3 blank frames)
        if not wcp_:
            continue
        if i_ > 0:
            pa_, ps_ = caps[i_ - 1][0], caps[i_ - 1][2]
            pend_ = min(c_[0], T[ps_][1] + 0.25, T[ps_][2] - 0.02, pa_ + 2.6)
            _ps0 = next((s_ for s_ in shots if s_[0] <= pa_ + 0.05 < s_[1]), None)
            if getattr(S, "ROLEFONT_LOWSLOT", False) and _ps0 and ("caplow" in _ps0[5].split() or (_ps0[2] == "V" and str(_ps0[3]).startswith("b_"))):
                pend_ = min(pend_, wcp_[0])          # a low (bite/face) caption is cut at the card, so the card needs the next word (Victor "my new drug." -> empty card)
            if pa_ >= wcp_[0] - 0.01 or pend_ > wcp_[0] + 0.05:          # the previous phrase starts on the card, or is still up when it cuts in
                continue
        c_[0] = wcp_[0]          # 2026-12-15: on the card's own start (+0.01 printed one frame later = 1 blank yellow frame)
        PULLED.add(i_)
for i, (a, txt, seg, key, *_tw) in enumerate(caps):
    nxt = caps[i + 1][0] if i + 1 < len(caps) else VOICE_END
    pulled_ = i in PULLED
    b = min(nxt - (0.0 if CAPLOOK == "rolefont" else 0.03), T[seg][1] + 0.25, T[seg][2] - 0.02, a + 2.6)          # rolefont: phrases BUTT (a 1-frame gap between every phrase read as caption flicker - glitch hunt 2026-12-06)
    b = min([b] + [a_ - 0.02 for a_, b_ in HIDE if a_ > a])
    b = min([b] + [w_[0] for w_ in WCARDS if w_[4] and a + 0.1 < w_[0] < b and b - w_[0] < 0.09])          # never leak 1-2 frames onto a light card
    _s0 = next((s_ for s_ in shots if s_[0] <= a + 0.05 < s_[1]), None)
    if CAPLOOK == "rolefont" and getattr(S, "ROLEFONT_LOWSLOT", False) and _s0 and ("caplow" in _s0[5].split() or (_s0[2] == "V" and str(_s0[3]).startswith("b_"))):
        b = min([b] + [w_[0] for w_ in WCARDS if w_[4] and a + 0.1 < w_[0] < b])          # a LOW (face/bite) caption ends when a light card cuts in - it printed small and dark at the bottom of the card (Yoel 2026-12-06)
    if CAPLOOK == "rolefont" and 0 < nxt - b < 0.07 and not any(b - 0.01 <= w_[0] <= nxt + 0.01 for w_ in WCARDS):
        b = nxt          # close a 1-2 frame blank at a segment join (17 of them in head-covering read as flicker)
    sh_ = next((s_ for s_ in shots if s_[0] <= a + 0.05 < s_[1]), shots[0])
    art_ = ART[0] - 0.05 <= a < ART[1] - 0.05
    dark = art_ or (sh_[3] == "paper.jpg" and "map" not in sh_[5]) or sh_[4] == "inset"
    y_ = 1560 if (art_ or "caplow" in sh_[5]) else (1170 if LOOK == "deploy" else 1322)
    txt = txt.replace("'", "&rsquo;")
    if CAPLOOK in ("twofont", "rolefont"):
        # ROLEFONT variant (2026-12-05 audit, Tal's "this is the level" reel DgGWaDZRkwD, 67 cuts/min): the same line, but the font
        # follows the word's ROLE - function words ("in", "his", "on a", "the") and every number/date in the serif italic, content
        # words in Inter 800 tight; ONE size (ROLEFONT_FS, default 51 = 0.047 W), sentence case as typed, y 0.50 on every shot,
        # each word HARD on its onset (CAPBLUR = True adds the 3-frame blur). Stars are ignored: the font contrast IS the emphasis.
        #   CAPLOOK = "rolefont"      ROLEFONT_FS = 51
        rf_ = CAPLOOK == "rolefont"
        # TWO-FONT LINE (2026-12-05 audit; Corteiz De9Mk8GphXi, 33K likes, + Deploy DgaoGGrx6Z1's serif dates): every word in heavy
        # sans CAPS (Inter 800, TWOFONT_FS px, default 46), and every NUMBER / year / price (any word with a digit) and every starred
        # Name (a starred word with a capital: "*Clint Ogbenna", "*MD Motivator") in a high-contrast SERIF ITALIC (Cormorant Garamond 600) at 1.9x on the same baseline. The phrase ("|" split) is laid
        # out centred at full width; each word blur-fades IN PLACE on its own spoken start (30% -> 100%, blur 3 px -> 0, 3 frames).
        # One line, never wraps (shrinks to 960 px). y 0.41 on pictures, 0.50 on strips and word cards, 0.61 on a "caplow" shot.
        # Cream serif by default; TWOFONT_GOLD = True prints the serif words in the story's GOLD. Dark brown on a light word card.
        #   CAPLOOK = "twofont"      TWOFONT_GOLD = True      TWOFONT_FS = 46
        body0_ = txt.lstrip("⁣")
        whole_ = txt.startswith("⁣")
        m_ = re.search(r'<span class="k">(.*?)</span>', body0_)
        pre_w = re.sub(r"<[^>]+>", "", body0_[:m_.start()] if m_ else body0_).split()
        key_w = re.sub(r"<[^>]+>", "", m_.group(1) + body0_[m_.end():]).split() if m_ else []
        if whole_:
            pre_w, key_w = [], pre_w + key_w
        toks_ = [(w, False) for w in pre_w] + [(w, True) for w in key_w]
        tws_ = _tw[0] if _tw else [a]
        wc_ = next((w for w in WCARDS if w[0] <= a + 0.05 < w[1] and not w[3]), None)
        sh2_ = next((s_ for s_ in shots if s_[0] <= a + 0.05 < s_[1]), shots[0])
        fl2_ = sh2_[5].split()
        def _lowshot(s_):
            f_ = s_[5].split()
            return "caplow" in f_ or (rf_ and "capmid" not in f_ and "wcard:" not in s_[5] and s_[2] == "V" and str(s_[3]).startswith("b_"))
        low_ = _lowshot(sh2_) or (rf_ and not wc_ and any(_lowshot(s_) for s_ in shots if s_[0] < b - 0.05 and s_[1] > a + 0.05))          # ONE slot per phrase: low if ANY shot under it needs it (a phrase starting mid then running onto a face jumped / covered the face - glitch hunt 2026-12-06)
        if rf_ and not getattr(S, "ROLEFONT_LOWSLOT", False):
            low_ = False          # Tal 2026-12-06: "they move like down and up. They're not staying in the middle" - ONE caption position, the middle (Founded's y 0.50)
        ytf_ = (ROLEFONT_LOW if rf_ else 1170) if low_ else (960 if (rf_ or wc_ or any(p_ <= a + 0.05 < q2_ for p_, q2_ in STRIPSH)) else 787)          # 2026-12-06 reviews x4: y 960 / 1170 sat on eyes, mouths and beards of every close-up

        def _serif(w, kw):
            if re.search(r"\d", w):
                return True
            if rf_:
                return re.sub(r"[^a-z']", "", w.lower().replace("&rsquo;", "'")) in STOPW
            return bool(kw and w[:1].isupper())
        if rf_:
            em_ = sum((len(re.sub(r"&[#a-z0-9]+;", "x", w)) * (0.45 if _serif(w, kw) else 0.58)) + 0.26 for w, kw in toks_)
            fs2_ = min(ROLEFONT_FS * (2 if (wc_ and wc_[4]) else 1), int(960 / max(1, em_)))          # on an empty yellow/white card the line IS the card: 2x (Erika V1: 51 px on a full yellow frame read as empty)
        else:
            em_ = sum((len(re.sub(r"&[#a-z0-9]+;", "x", w)) * (0.5 * 1.9 if _serif(w, kw) else 0.7)) + 0.28 for w, kw in toks_)
            fs2_ = min(TWOFONT_FS, int(960 / max(1, em_)))
        ytf_ = _capslot(a, b, ytf_, fs2_, em_ * fs2_, f"caption c{i} '{re.sub(r'<[^>]+>|&[#a-z0-9]+;', '', ' '.join(w for w, _k in toks_))[:30]}'")          # 2026-12-15: never on a face (Tal 2026-12-13 "always")
        CAPREC.append((round(a, 2), round(max(0.25, b - a), 2), a - 0.02, f"c{i}"))
        sp_ = ""
        for q_, (w, kw) in enumerate(toks_):
            tw_ = (a - 0.02) if q_ == 0 else min(max(a, tws_[min(q_, len(tws_) - 1)]), max(a, b - 0.08))          # 2026-12-15: the first word is ON with the clip
            sf_ = _serif(w, kw)          # numbers always; twofont: a starred word only when it is a Name (capitalised) - "*20 million views" keeps MILLION VIEWS in caps
            sp_ += f'<span class="tfw{" tfs" if sf_ else ""}" id="ow{i}_{q_}">{w}</span> '
            if rf_ and not CAPBLUR:
                tl.append(f'tl.fromTo("#ow{i}_{q_}", {{opacity:0}}, {{opacity:1, duration:0.001, ease:"none"}}, {tw_ if q_ == 0 else max(a, tw_ - 0.012):.3f});')
            else:
                JSDEF.add("blur")
                tl.append(f'tl.fromTo("#ow{i}_{q_}", {{opacity:0, filter:"blur(3px)"}}, {{opacity:1, filter:"blur(0px)", duration:0.1, ease:_tfE}}, {tw_:.3f});')
        h.append(f'      <div id="c{i}" class="clip" data-start="{a:.2f}" data-duration="{max(0.25, b - a):.2f}" data-track-index="5"><div class="tfl{" rf" if rf_ else ""}{" tfd" if (wc_ and wc_[4]) else ""}" style="top:{ytf_}px;font-size:{fs2_}px">{sp_.strip()}</div></div>')
        if rf_ and wc_ and wc_[4] and b > wc_[1] + 0.02:          # a caption that starts on a blank light card and runs past it: back to the normal white line when the card ends (glitch hunt 2026-12-06)
            fsn_ = min(ROLEFONT_FS, int(960 / max(1, em_)))
            tl.append(f'tl.set("#c{i} .tfl", {{fontSize:"{fsn_}px", color:"#F8F8F5", textShadow:"0 2px 3px rgba(0,0,0,.5), 0 3px 12px rgba(0,0,0,.3)"}}, {wc_[1]:.3f}); tl.set("#c{i} .tfs", {{color:"#F8F8F5"}}, {wc_[1]:.3f});')
        for w_ in WCARDS:          # a light card that cuts in MID-caption (Holy Sepulchre V1: "dates to 1517" stayed white on the yellow): dark while the card is up
            if w_[4] and not w_[3] and w_ is not wc_ and w_[0] < b and w_[1] > a + 0.05:
                tl.append(f'tl.set(["#c{i} .tfl", "#c{i} .tfs"], {{color:"#0b0b0b", textShadow:"none"}}, {max(a, w_[0]):.3f}); tl.set(["#c{i} .tfl", "#c{i} .tfs"], {{color:"", textShadow:""}}, {w_[1]:.3f});')
        continue
    if CAPLOOK == "obsession":
        # OBSESSION captions (2026-12-05, @theobsession x5 + Zach King, ai-explainer.md 4b): white #FDFAF7 Inter 700 ~54 px,
        # sentence case as written in TEXT, centred at y 0.50, soft shadow, no box. The phrase (the "|" split, 1-4 words) is laid
        # out at full width first and every word appears IN ITS PLACE on its own spoken start (hard on; CAPBLUR = True: blur 6 px +
        # 40% -> 100% over 4 frames). The starred key words (from the "*" on; "!" = the whole phrase) sit on their own line at
        # 1.35x. On a light wcard the caption prints black. No word sounds, no snap.
        #   CAPLOOK = "obsession"     (story.py; works with or without LOOK = "deploy")
        #   CAPBLUR = True            (optional)
        whole_ = txt.startswith("⁣")
        body0_ = txt.lstrip("⁣")
        m_ = re.search(r'<span class="k">(.*?)</span>', body0_)
        l1_ = re.sub(r"<[^>]+>", "", body0_[:m_.start()] if m_ else body0_).split()
        l2_ = re.sub(r"<[^>]+>", "", m_.group(1) + body0_[m_.end():]).split() if m_ else []
        if whole_:
            l1_, l2_ = [], l1_ + l2_
        tws_ = _tw[0] if _tw else [a]
        wc_ = next((w for w in WCARDS if w[0] <= a + 0.05 < w[1] and not w[3]), None)
        dk_ = " obd" if wc_ and wc_[4] else ""
        def _fit(ws, fs):          # one line, never wraps: shrink a long line to 960 px
            n_ = len(re.sub(r"&[#a-z0-9]+;", "x", " ".join(ws)))
            return min(fs, int(960 / max(1, n_ * (0.66 if all(w.isupper() for w in ws if w.isalpha()) else 0.54))))          # CAPS are wider: "MEDICAL SCHOOL" overflowed at 0.54 (Tal, MD V4)
        lines_, q_ = [], 0
        for ws, fs in ((l1_, OB_FS1), ([w.upper() for w in l2_] if OB_CAPS2 else l2_, OB_FS2)):
            if not ws:
                continue
            sp_ = ""
            for w in ws:
                tw_ = (a - 0.02) if q_ == 0 else min(max(a, tws_[min(q_, len(tws_) - 1)]), max(a, b - 0.08))          # 2026-12-15: the first word is ON with the clip
                sp_ += f'<span class="ow" id="ow{i}_{q_}">{w}</span> '
                if CAPBLUR:
                    JSDEF.add("blur")
                    tl.append(f'tl.fromTo("#ow{i}_{q_}", {{opacity:0}}, {{opacity:1, duration:0.13, ease:_obE}}, {tw_:.3f}); tl.fromTo("#ow{i}_{q_}", {{filter:"blur(6px)"}}, {{filter:"blur(0px)", duration:0.13, ease:"none"}}, {tw_:.3f});')
                else:
                    tl.append(f'tl.fromTo("#ow{i}_{q_}", {{opacity:0}}, {{opacity:1, duration:0.001, ease:"none"}}, {tw_ if q_ == 0 else max(a, tw_ - 0.012):.3f});')
                q_ += 1
            lines_.append(f'<div class="obl{" obk" if fs > OB_FS1 else ""}" style="font-size:{_fit(ws, fs)}px">{sp_.strip()}</div>')
        _oy = OB_Y_ON if (seg in getattr(S, "ON", {})) else OB_Y          # Deploy: y 0.47 on B-roll, 0.69 over a talking face
        CAPREC.append((round(a, 2), round(max(0.25, b - a), 2), a - 0.02, f"c{i}"))
        h.append(f'      <div id="c{i}" class="clip" data-start="{a:.2f}" data-duration="{max(0.25, b - a):.2f}" data-track-index="5"><div class="obw{dk_}{" obx" if OB_BOX and not dk_ else ""}" style="top:{_oy}px">{"".join(lines_)}</div></div>')
        h[-1] = _placeblock(h[-1], a, b, f"caption c{i} '{re.sub(r'<[^>]+>|&[#a-z0-9]+;', '', ' '.join(l1_ + l2_))[:30]}'", low="caplow" in sh_[5].split())          # 2026-12-15b: off faces
        continue
    if LOOK == "deploy":          # HOUSE look (Tal's Oasis + Yahunda, 2026-11-23): small white sentence line cut on; the starred key word
        # becomes one big white Anton word stacked under it, cut on its own word with a low hit; at most one big word per 3.5 s
        whole_ = txt.startswith("\u2063")
        txt = txt.lstrip("\u2063")
        m_ = re.search(r'<span class="k">(.*?)</span>', txt)
        big_ = m_ and key is not None and (whole_ or key - LAST_BIG[0] >= (0.8 if CAPLOOK == "arno" else 3.5))
        story_ = CAPLOOK != "arno" and big_ and whole_ and re.match(r"(this is|that'?s|that&rsquo;s) (his|her|their) story", re.sub(r"<[^>]+>", "", m_.group(1)).strip(), re.I)
        if story_:          # Tal 2026-11-25 (Yossi): "This is his story" should pop up in a DIFFERENT font - a gold serif italic, popping in, not another Anton line
            LAST_BIG[0] = key
            small_ = txt[:m_.start()].strip()
            st_ = re.sub(r"[.!]+$", "", re.sub(r"<[^>]+>", "", m_.group(1)).strip())
            fs_ = min(170, int(2500 / max(1, len(re.sub(r"&[#a-z0-9]+;", "x", st_)))))
            body_ = f'<div class="solid" id="kd{i}" style="background:rgba(0,0,0,.5);opacity:0"></div>' + (f'<div class="capx dp" style="top:1150px">{small_}</div>' if small_ else "") + f'<div class="storyl" id="kb{i}" style="font-size:{fs_}px;top:{1262 if small_ else 1120}px;opacity:0">{st_}</div>'
            tl.append(f'tl.to("#kd{i}", {{opacity:1, duration:0.15}}, {max(a, key):.2f});')          # the picture dims so the line reads over anything (it sat on the Mazal Tov sign's lettering)
            tl.append(f'tl.fromTo("#kb{i}", {{opacity:0, scale:0.55, y:40}}, {{opacity:1, scale:1, y:0, duration:0.34, ease:"back.out(2.2)"}}, {max(a, key):.2f});')
            sfx.append((max(a, key), "pop", 0.72))
            STORYOUT.append((i, a))          # the fade-out is placed once the clip's end (b) is known, below
        elif big_:
            LAST_BIG[0] = key
            small_ = txt[:m_.start()].strip()
            bw_ = re.sub(r"&([A-Za-z]+);", lambda e: "&" + e.group(1).lower() + ";", re.sub(r"[,.;:!?]+$", "", re.sub(r"<[^>]+>", "", m_.group(1))).upper())          # keep HTML entities lower-case: "Macy&rsquo;s" upper-cased to &RSQUO; and printed raw (2026-11-24)
            fs_ = min(230, int(1650 / max(1, len(re.sub(r"&[#a-z0-9]+;", "x", bw_)))))
            if CAPLOOK == "arno":          # his gold word fills the same width as the white line ("OUR STORY" 814 px, cap 185 px)
                fs_ = min(250, int(1700 / max(1, len(re.sub(r"&[#a-z0-9]+;", "x", bw_)))))
            if whole_:          # a whole line ("I'M A MUSLIM" / "I'M A JEW") keeps one size, like the reference pair
                _plain = re.sub(r"&[#a-z0-9]+;", "x", bw_)
                fs_ = HOOK_FS if a < 8 else min(140, _wfs(_plain))
                if len(_halves(_plain)) == 2:          # break the real text at the same word as the measured one
                    _w = bw_.split(); _k = len(_halves(_plain)[0].split())
                    bw_ = " ".join(_w[:_k]) + "<br>" + " ".join(_w[_k:])
            _bt = getattr(S, "BIGTXT", {}).get(bw_)          # per-story override for one big word: (html, px, top). Tal 2026-12-05 (Buffett): "$72 BILLION" on a black card, big, in the GIVEN AWAY font
            top_ = 1262 if small_ else 1170
            if CAPLOOK == "arno":
                top_ = _captop(a) + int(_arno_fs(small_) * 0.86) + 6 if small_ else _captop(a)
            if _bt:
                bw_, fs_, top_ = _bt
                sfx.append((max(a, key), "boom", 0.9))          # a number gets a sound (LESSONS 268)
            kw_ = f'<div class="kwd" id="kb{i}" style="font-size:{fs_}px;top:{top_}px;opacity:0">{bw_}</div>'
            # Tal 2026-11-25 (Yossi "for MILES"): a big word that would be gone in under a second stays up >= 1.0 s, never into a
            # title/number card or past the segment. 2026-11-26 (Parastoo): the WHOLE caption holds (its small line with it) and the
            # next caption waits for it: holding only the big word put PERFORMING under "and no leaving Iran" - Tal: "the captions are wrong".
            k0_ = max(a, key)
            hold_ = min([max(b, k0_ + 1.0), T[seg][2] - 0.02, VOICE_END] + [a_ - 0.02 for a_, b_ in HIDE + NUMSHOT if a_ > a])
            if i + 2 < len(caps):
                hold_ = min(hold_, caps[i + 2][0] - 0.40)          # the pushed line still gets >= 0.37 s before the one after it
            if not whole_ and hold_ > b + 0.05:
                b = hold_
                if i + 1 < len(caps) and caps[i + 1][0] < hold_ + 0.03:
                    caps[i + 1][0] = hold_ + 0.03          # the next line starts when the held one ends (a few tenths late, never mismatched)
            body_ = (f'<div class="capx dp" style="top:{_captop(a)}px;{f'font-size:{_arno_fs(small_)}px' if CAPLOOK == 'arno' else ''}">{small_}</div>' if small_ else "") + kw_
            tl.append(f'tl.set("#kb{i}", {{opacity:1}}, {k0_:.2f});')
            BIGREC.append((round(a, 2), round(k0_, 2), round(a, 2) + round(max(0.25, b - a), 2)))
            sfx.append((max(a, key), "thud", 0.3))
        else:
            _pl = re.sub(r"</?span[^>]*>", "", txt)
            body_ = f'<div class="capx dp" style="top:{_captop(a)}px;{f"font-size:{_arno_fs(_pl)}px" if CAPLOOK == "arno" else ""}">{_pl}</div>'
        cbx_ = " cb" if (CAPBOX or "capbox" in sh_[5].split()) else ""          # 2026-12-05 audit: CAPBOX = True (or a shot flagged capbox) puts a dark box behind the block (Deploy #1A1514 on busy shots)
        CAPREC.append((round(a, 2), round(max(0.25, b - a), 2), a, f"c{i}"))
        h.append(f'      <div id="c{i}" class="clip{cbx_}" data-start="{a:.2f}" data-duration="{max(0.25, b - a):.2f}" data-track-index="5">{body_}</div>')
        h[-1] = _placeblock(h[-1], a, b, f"caption c{i} '{re.sub(r'<[^>]+>|&[#a-z0-9]+;', '', txt)[:30]}'", low="caplow" in sh_[5].split())          # 2026-12-15b: deploy/arno block off faces (wasi v3: 18 on his mouth)
        if cbx_:
            CBOXUSED[0] = True
        if STORYOUT and STORYOUT[-1][0] == i:          # the dim and the line fade out over their last 0.2 s: switched off, the picture jumped bright one frame before the cut (Yossi 9.23 s, Al Samawi 12.05 s, 2026-11-25)
            tl.append(f'tl.to(["#kd{i}", "#kb{i}"], {{opacity:0, duration:0.2, ease:"power1.in"}}, {max(a, b - 0.22):.2f});')
    else:
        CAPREC.append((round(a, 2), round(max(0.25, b - a), 2), a, f"c{i}"))
        h.append(f'      <div id="c{i}" class="clip" data-start="{a:.2f}" data-duration="{max(0.25, b - a):.2f}" data-track-index="5"><div class="capx{" dk" if dark else ""}" style="top:{y_}px" id="ct{i}">{txt}</div></div>')
        h[-1] = _placeblock(h[-1], a, b, f"caption c{i} '{re.sub(r'<[^>]+>|&[#a-z0-9]+;', '', txt)[:30]}'")          # 2026-12-15b: house capx off faces
        tl.append(f'tl.fromTo("#ct{i}", {{opacity:0, y:18, scale:0.82}}, {{opacity:1, y:0, scale:1, duration:0.14, ease:"back.out(2.4)"}}, {a:.2f});')
    if key and LOOK != "deploy":
        sfx.append((key, "mg_snap", 0.16))
for seg, g in SEQ:
    if seg in WHO:
        # 2026-12-05 audit (REVIEW-2026-12-05 must-fix x2): a long chip wrapped onto a second line over itself. Montserrat 800 caps at
        # 26 px + .2em tracking is ~24 px a character; a chip wider than 1000 px now shrinks to one line. Chips that fit are unchanged.
        nch_ = len(re.sub(r"&[#a-z0-9]+;", "x", WHO[seg]))
        wfit_ = f' style="font-size:{max(14, int(26 * 1000 / (nch_ * 24 + 32)))}px;white-space:nowrap"' if nch_ * 24 + 32 > 1000 else ""
        h.append(f'      <div id="who_{seg}" class="clip" data-start="{_whospan(seg)[0]:.2f}" data-duration="{_whospan(seg)[1] - _whospan(seg)[0]:.2f}" data-track-index="6"><div class="who" style="top:{1600 if tall_at(T[seg][0] + 0.3) else 1580}px"><span{wfit_}>{WHO[seg]}</span></div></div>')
        _wy, _ww = (1600 if tall_at(T[seg][0] + 0.3) else 1580), min(1080, nch_ * 24 + 32)          # 2026-12-15b: the name label is text too - never on a face (wasi v3 b0: on his chin)
        if not os.environ.get("GATE_TEST_NOFACE"):
            for q_, s_ in enumerate(shots):
                if s_[0] < _whospan(seg)[1] - 0.03 and s_[1] > _whospan(seg)[0] + 0.03 and "wcard:" not in s_[5] and "capok" not in s_[5].split():
                    if any(not (X2 < 540 - _ww / 2 or X1 > 540 + _ww / 2) and _wy - 10 < Y2 and _wy + 36 > Y1 for X1, Y1, X2, Y2 in _screen_faces(q_)):
                        GATE_ERR.append(f"FACE     name label who_{seg} ({_whospan(seg)[0]:.2f}-{_whospan(seg)[1]:.2f}, y {_wy - 10}-{_wy + 36}) sits on a face in shot {q_} {s_[3]}. Put WHO on a segment whose picture has room under the chin")
                        break
# ---- 2026-12-15b: a darkok near-black shot passes when a BIG caption word (deploy key word / BIGTXT) is on it within 2 frames of its
# first frame and stays on (Buffett n3: black card + "$72 BILLION" on the spoken word = Tal's design). Arriving later = an empty screen first.
for i_, st_, en_, seg_, ref_, dark_s in DARKDEFER:
    f0_ = round(st_, 2) + 2 / 30 + 0.001          # the frame 2 frames into the shot
    on_ = [r_ for r_ in BIGREC if r_[0] <= f0_ and r_[1] <= f0_ and r_[2] > f0_]
    if on_:
        GATE_NOTE.append(f"darkok    shot {i_} {seg_} {ref_} at {st_:.2f}: near-black for {dark_s:.2f}s, a big caption word is on it from {max(on_[0][1], st_):.2f} - allowed")
    else:
        late_ = min((r_[1] for r_ in BIGREC if st_ - 0.05 <= r_[1] < en_), default=None)
        GATE_ERR.append(f"BLACK    shot {i_} {seg_} {ref_} at {st_:.2f}-{en_:.2f}: darkok, but no text is on the near-black picture within 2 frames of its start" + (f" (the big word arrives at {late_:.2f}, {late_ - st_:.2f}s in)" if late_ is not None else "") + ". Start the shot on the word, or put the word up from the first frame")
# ---- 2026-12-15: caption-slot counters stay off faces too ----
for i_, a_, b_, y0_, fs_, w_ in CQPOS:
    y_ = _capslot(a_, b_, y0_, fs_ * 1.35, min(1000, w_ * 1.35), f"counter cq{i_}")
    h = [x_.replace(f"__CQTOP{i_}__", str(y_)) for x_ in h]
# ---- 2026-12-15 CARD GUARD: no frame of a word card without words on it (25 of 28 explainers opened cards on 1-3 blank yellow
# frames; Spielberg 30.80 sat empty 0.15 s mid-card). Checked frame by frame on the PRINTED clip times, the way the renderer sees them.
_TXT = [[cs_, cs_ + cd_, fw_, id_] for cs_, cd_, fw_, id_ in CAPREC] + [[a_, b_, a_, None] for a_, b_ in CQSPAN + HBSPAN]
def _blank(ps_, pd_):
    return [round(k_ / 30, 3) for k_ in range(int(ps_ * 30) - 1, int((ps_ + pd_) * 30) + 2)
            if ps_ <= k_ / 30 + 1e-6 and k_ / 30 < ps_ + pd_ - 1e-6 and not any(a_ <= k_ / 30 + 1e-6 and k_ / 30 < b_ - 1e-6 and fw_ <= k_ / 30 + 1e-6 for a_, b_, fw_, _i in _TXT)]
for wst_, wen_, wcol_, has_, light_ in WCARDS:
    if has_:
        continue          # a card with its own text: its first word is on from the card's first frame (built that way above)
    ps_, pd_ = round(wst_, 2), round(wen_ - wst_, 2)
    blank_ = _blank(ps_, pd_)
    for t_ in list(blank_):          # auto-fix a short hole (<= 4 frames) right after a caption on this card: that caption holds on
        if t_ not in _blank(ps_, pd_):
            continue
        prv_ = max((x_ for x_ in _TXT if x_[3] and x_[1] <= t_ + 1e-6 and t_ - x_[1] <= 0.14 and x_[0] < t_), key=lambda x_: x_[1], default=None)
        if not prv_:
            continue
        nxt_ = min([x_[0] for x_ in _TXT if x_[0] > t_ - 1e-6] + [ps_ + pd_])
        if nxt_ - prv_[1] > 0.15:
            continue
        new_d = round(nxt_ - prv_[0], 2)
        h = [re.sub(r'(<div id="' + prv_[3] + r'" class="clip[^"]*" data-start="[\d.]+" data-duration=")[\d.]+"', lambda m_: m_.group(1) + f'{new_d:.2f}"', x_, count=1) for x_ in h]
        GATE_NOTE.append(f"card      {wcol_} card at {ps_:.2f}: {prv_[3]} held {nxt_ - prv_[1]:.2f}s longer so the card never shows empty at {t_:.2f}")
        prv_[1] = prv_[0] + new_d
    blank_ = _blank(ps_, pd_)
    if blank_:
        GATE_ERR.append(f"CARD     the {wcol_} card at {ps_:.2f}-{ps_ + pd_:.2f} has {len(blank_)} frame(s) with no words on it (t {blank_[:6]}{' ...' if len(blank_) > 6 else ''}): an empty screen. Give it text (wcard:COLOUR:Words) or move it onto speech")
# ---- 2026-12-15 TEXT-ON-TEXT GUARD (Mashaly V1: the name label "DR. MOHAMED MASHALY" at y 1580 sat on the low-slot captions at
# 1600 for 5 s; only hyperframes' layout warnings saw it, at render time). Every text element in the finished clip list gets a box
# (from its printed top / font size / text length) and its printed time; any two that share time (> 1 frame) AND space are refused.
def _txtlen(s_):
    return len(re.sub(r"&[#a-z0-9]+;", "x", re.sub(r"<[^>]+>", "", s_)).strip())
def _textboxes(items):
    out = []
    for x_ in items:
        m_ = re.match(r'\s*<div id="([^"]+)" class="clip[^"]*" data-start="([\d.]+)" data-duration="([\d.]+)"[^>]*>(.*)$', x_, re.S)
        if not m_:
            continue
        id_, s0_, d0_, body_ = m_.group(1), float(m_.group(2)), float(m_.group(3)), m_.group(4)
        top_ = re.search(r"top:(-?\d+)px", body_)
        top_ = int(top_.group(1)) if top_ else None
        fsm_ = re.search(r"font-size:(\d+)px", body_)
        fs_ = int(fsm_.group(1)) if fsm_ else None
        n_ = _txtlen(body_)
        box_ = None
        if 'class="tfl' in body_:          # rolefont/twofont caption: centred on top
            f_ = fs_ or ROLEFONT_FS
            w_ = min(1000, n_ * f_ * 0.52)
            box_ = (540 - w_ / 2, top_ - 0.65 * f_, 540 + w_ / 2, top_ + 0.65 * f_)
        elif 'class="obw' in body_:
            f_ = OB_FS2
            nl_ = body_.count('class="obl')
            w_ = min(1000, n_ / max(1, nl_) * f_ * 0.55)
            box_ = (540 - w_ / 2, top_ - nl_ * f_ * 0.6, 540 + w_ / 2, top_ + nl_ * f_ * 0.6)
        elif 'class="who"' in body_:
            w_ = min(1080, n_ * 24 + 32)
            box_ = (540 - w_ / 2, top_ - 10, 540 + w_ / 2, top_ + 36)
        elif 'class="credit' in body_:
            if LOOK == "deploy":
                box_ = (40, 1920 - 120 - 34, 40 + n_ * 18 * 0.85 + 20, 1920 - 120)
            else:
                t2_ = 340 if "lowc" in body_ else 178
                box_ = (44, t2_, 44 + n_ * 20 * 0.85 + 20, t2_ + 36)
        elif 'class="cqw' in body_:
            f_ = (fs_ or 80) * 1.35
            w_ = min(1000, n_ * f_ * 0.55)
            box_ = (540 - w_ / 2, top_ - 0.62 * f_, 540 + w_ / 2, top_ + 0.62 * f_)
        elif 'class="wct' in body_:
            f_ = fs_ or WCARD_FS
            nl_ = body_.count("<br />") + 1
            box_ = (70, 960 - nl_ * f_ * 0.63, 1010, 960 + nl_ * f_ * 0.63)
        elif 'class="tw' in body_ and top_ is not None:
            f_ = fs_ or 230
            nl_ = body_.count("<br />") + 1
            box_ = (60, top_, 1020, top_ + 78 + nl_ * f_)
        elif 'class="tagchip"' in body_:
            box_ = (70, 240, 70 + n_ * 34 + 48, 316)
        elif 'class="bignum"' in body_:
            box_ = (60, 640, 1020, 640 + (fs_ or 230))
        elif 'class="hbwrap"' in body_:
            nl_ = body_.count("<br />") + 1
            box_ = (70, 1200, 1010, 1200 + 46 + nl_ * 70 + 42)
        elif 'class="capx' in body_ and top_ is not None:          # deploy / house captions (+ a big Anton word, its own top)
            cs_ = re.search(r'class="capx[^"]*"[^>]*style="([^"]*)"', body_)
            cf_ = re.search(r"font-size:(\d+)px", cs_.group(1)) if cs_ else None
            ct_ = re.search(r"top:(-?\d+)px", cs_.group(1)) if cs_ else None
            top_ = int(ct_.group(1)) if ct_ else top_
            f_ = int(cf_.group(1)) if cf_ else (80 if " dp" in body_ else 72)
            n_ = _txtlen(re.sub(r'<div class="kwd".*?</div>', "", body_))
            box_ = (60, top_, 1020, top_ + f_ * 1.1)
            k_ = re.search(r'class="kwd"[^>]*font-size:(\d+)px;top:(\d+)px', body_)
            if k_:
                out.append((id_ + ":big", s0_, s0_ + d0_, (0, int(k_.group(2)), 1080, int(k_.group(2)) + int(k_.group(1)) * 0.9)))
        elif 'class="kwd"' in body_:
            k_ = re.search(r'font-size:(\d+)px;top:(\d+)px', body_)
            if k_:
                box_ = (0, int(k_.group(2)), 1080, int(k_.group(2)) + int(k_.group(1)) * 0.9)
        if box_ and n_:
            out.append((id_, s0_, s0_ + d0_, box_))
    return out
_TB = _textboxes(h) + [("logo", 0.0, DUR, (805, 88, 1040, 148))]          # the wordmark measured on a frame: 88-~165 px
_TB.sort(key=lambda b: b[1])
_seen = set()
for p_ in range(len(_TB)):
    for q_ in range(p_ + 1, len(_TB)):
        A_, B_ = _TB[p_], _TB[q_]
        if B_[1] >= A_[2] - 0.034:
            if A_[0] != "logo":
                break
            continue
        if min(A_[2], B_[2]) - max(A_[1], B_[1]) <= 0.034 or A_[0].split(":")[0] == B_[0].split(":")[0]:
            continue          # no time together, or the two lines of ONE caption block (small line + its big word, stacked by design)
        a_, b_ = A_[3], B_[3]
        if a_[0] < b_[2] - 4 and b_[0] < a_[2] - 4 and a_[1] < b_[3] - 4 and b_[1] < a_[3] - 4:
            k_ = (A_[0].split(":")[0], B_[0].split(":")[0])
            if k_ in _seen:
                continue
            _seen.add(k_)
            GATE_ERR.append(f"OVERLAP  text {A_[0]} ({A_[1]:.2f}-{A_[2]:.2f}, y {a_[1]:.0f}-{a_[3]:.0f}) and {B_[0]} ({B_[1]:.2f}-{B_[2]:.2f}, y {b_[1]:.0f}-{b_[3]:.0f}) are on screen together in the same place. Move one (WHO chip / ROLEFONT_LOW / caption slot) or shorten it")
# ---- 2026-12-15d: BIG NUMBERS, TITLES, CARD TEXT AND DATELINE CHIPS never cover a face (Buffett v2 ~30 s: "99%" num: across his nose
# and mouth passed - only captions were face-checked). Every such element's full box (from the built HTML) is tested against the face
# boxes (+20 % hair, +40 px under the chin) of every shot it is on screen over. A shot whose own overlay is a solid card (card:, a
# full-card count:, wcard:) hides the picture and has no face to cover. Refused, not moved: these are designed placements.
_FACEKIND = {"bn": "big number (num:)", "tw": "title", "cn": "count", "tg": "dateline/tag chip", "hb": "headline box", "wc": "card text"}
for id_, t0_, t1_, (bx1, by1, bx2, by2) in _TB:
    kk_ = re.match(r"([a-z]+)\d", id_)
    if not kk_ or kk_.group(1) not in _FACEKIND:
        continue
    for q_, s_ in enumerate(shots):
        if not (s_[0] < t1_ - 0.034 and s_[1] > t0_ + 0.034):
            continue
        fl5_ = s_[5]
        if "wcard:" in fl5_ or "capok" in fl5_.split() or re.search(r"(^| )card:", fl5_) or re.search(r"(^| )count:(?!cap)", fl5_):
            continue
        hitf_ = [f_ for f_ in _screen_faces(q_) if not (f_[2] < bx1 or f_[0] > bx2) and by1 < f_[3] + 40 and by2 > f_[1] - 0.2 * (f_[3] - f_[1])]
        if hitf_:
            f_ = hitf_[0]
            GATE_ERR.append(f"FACE     {_FACEKIND[kk_.group(1)]} {id_} ({t0_:.2f}-{t1_:.2f}, box y {by1:.0f}-{by2:.0f}) covers a face in shot {q_} {s_[3]} (face y {f_[1]:.0f}-{f_[3]:.0f}). Re-frame the picture (x / z / another photo), or put the number on a card")
            break
sfx = sorted(set((round(max(0, t), 2), n, d) for t, n, d in sfx))
h.append(f'      <audio id="music" data-start="0" data-duration="{DUR}" data-track-index="80" src="sfx/music_lo.wav"></audio>')
h.append(f'      <audio id="vo" data-start="0" data-duration="{VOICE_END:.2f}" data-track-index="10" src="voice.wav"></audio>')
for i, (t, n, d) in enumerate(sfx):
    h.append(f'      <audio id="fx{i}" data-start="{t:.2f}" data-duration="{d}" data-track-index="{11 + i}" src="sfx/{n}.wav"></audio>')

css = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "base.css"), encoding="utf-8").read()          # was read out of ai-story-daryl-davis/v10/index.html, lost 2026-10-12
css += MAP_CSS + GEO_CSS
css += '''
      .capwrap .cap { white-space: nowrap; }
      .cap-tal { font-size: 46px; }
      .capx { position: absolute; left: 90px; width: 900px; text-align: center; font: 900 72px/1.12 "Montserrat", "Inter", Arial, sans-serif; letter-spacing: -0.03em; color: #fff; text-shadow: 0 3px 0 rgba(0,0,0,.55), 0 4px 14px rgba(0,0,0,.75), 0 0 50px rgba(0,0,0,.55); text-transform: none; -webkit-text-stroke: 0; }
      .capx.dk { color: #16130f; text-shadow: none; }
      .capx.dp { left: 40px; width: 1000px; font: 400 80px/1.05 "Helvetica Neue", Arial, sans-serif; letter-spacing: 0; text-shadow: 0 2px 6px rgba(0,0,0,.6), 0 3px 18px rgba(0,0,0,.45); }
      .storyl { position: absolute; left: 0; width: 1080px; text-align: center; font: italic 600 140px/1 "EB Garamond", Georgia, serif; color: #F3D58E; letter-spacing: -0.01em; text-shadow: 0 3px 0 rgba(0,0,0,.55), 0 6px 22px rgba(0,0,0,.7); white-space: nowrap; }          /* "This is his story": Tal 2026-11-25 */
      .kwd { position: absolute; left: 0; width: 1080px; text-align: center; font: 400 230px/0.9 "Anton", sans-serif; color: #fff; text-transform: uppercase; text-shadow: 0.035em 0.035em 0 #D2AE6E, 0 4px 16px rgba(0,0,0,.45); white-space: nowrap; }          /* gold offset shadow: Tal's Sheikh Musa reel, 2026-11-24 */
      .halftone { position: absolute; inset: -40%; background-image: radial-gradient(circle, rgba(0,0,0,.95) 30%, transparent 33%); background-size: 7px 7px; transform: rotate(45deg); mix-blend-mode: multiply; opacity: .13; }
      .leakh { position: absolute; inset: -10%; mix-blend-mode: screen; background: linear-gradient(225deg, rgba(255,255,255,1) 0%, rgba(255,248,225,.95) 18%, rgba(255,196,110,.85) 32%, rgba(255,110,60,.55) 46%, rgba(220,60,160,.28) 58%, rgba(80,120,255,.12) 68%, rgba(0,0,0,0) 80%); }
      @font-face { font-family: "Anton"; src: url("fonts/Anton-Regular.ttf"); font-weight: 400; }
      .capx.dp .k { font-size: 1em; text-transform: none; letter-spacing: -0.01em; }
      .capx .k { color: #FACC27; font-size: 1.16em; text-transform: uppercase; letter-spacing: -0.02em; }
      .capx.dk .k { color: #c8102e; }
      .e2 { font-size: 132px !important; white-space: nowrap; }
      .e3 { font-size: 42px; line-height: 1.55; letter-spacing: .14em; color: #fff; text-align: center; }
      .tagchip { position: absolute; left: 70px; top: 240px; font: 900 46px/1 "Montserrat", Arial, sans-serif; letter-spacing: 0.05em; color: #0b0b0d; background: #FACC27; padding: 16px 24px 14px; border-radius: 10px; box-shadow: 0 12px 34px rgba(0,0,0,.55); transform-origin: 0 50%; }
      .bignum { position: absolute; left: 0; width: 1080px; top: 640px; text-align: center; font: 900 330px/1 "Montserrat", Arial, sans-serif; letter-spacing: -0.04em; color: #FACC27; -webkit-text-stroke: 18px #0b0b0d; paint-order: stroke fill; text-shadow: 0 16px 50px rgba(0,0,0,.6); }
      .cinev.full { left: 0; top: 0; width: 1080px; height: 1920px; border-radius: 0; }
      .yearsub { position: absolute; left: 0; width: 1080px; top: 1400px; text-align: center; font: 800 54px/1 'Montserrat', sans-serif; letter-spacing: .18em; color: #fff; text-shadow: 0 4px 18px rgba(0,0,0,.7); }
      video.footage.tall { inset: auto; left: 0; top: 330px; width: 1080px; height: 1590px; object-fit: cover; }   /* 2026-11-23: runs to the frame bottom; ending at 1546 left a near-black band of blurred dark clothing (LESSONS 249) */
      video.footage.band { inset: auto; left: 0; top: 560px; width: 1080px; height: 608px; object-fit: cover; }
      video.footage.band { inset: auto; left: 0; top: 420px; width: 1080px; height: 810px; object-fit: cover; }
      video.footage.wide { inset: auto; left: 0; top: 600px; width: 1080px; height: 608px; object-fit: cover; }
      video.footage.bandbg { filter: blur(26px) brightness(0.62) saturate(1.15); }
      .tw { position: absolute; left: 0; width: 1080px; display: flex; flex-direction: column; align-items: center; color: #fff; text-shadow: 0 6px 30px rgba(0,0,0,.6); }
      .tw.dark { color: #1b1712; text-shadow: none; }
      .cnsuf { font: 900 96px/1 "Montserrat", Arial, sans-serif; letter-spacing: -0.02em; color: #FACC27; margin-top: 14px; }
      .ckwrap { position: absolute; left: 80px; top: 470px; width: 920px; color: #1a1a1a; }
      .ckrule { width: 120px; height: 8px; background: #c2412d; margin-bottom: 34px; }
      .cktitle { font: italic 500 100px/1.05 "EB Garamond", Georgia, serif; margin-bottom: 54px; }
      .ckrow { display: flex; align-items: center; gap: 34px; margin-bottom: 40px; background: #fff; border-radius: 34px; padding: 34px 38px; box-shadow: 0 18px 44px rgba(40,30,10,.22), 0 2px 0 rgba(0,0,0,.06); transform-origin: 50% 50%; }
      .ckdot { flex: none; width: 108px; height: 108px; border-radius: 50%; background: #34c759; color: #fff; font: 900 66px/108px Arial, sans-serif; text-align: center; }
      .cktxt { font: 800 70px/1.12 "Montserrat", Arial, sans-serif; letter-spacing: -0.03em; }
      .tw .lead { font: italic 500 70px/1 "EB Garamond", Georgia, serif; }
      .tw .big { font: 900 230px/0.98 "Montserrat", Arial, sans-serif; letter-spacing: -0.04em; margin-top: 8px; white-space: nowrap; }
      img.cut { position: absolute; height: auto; filter: drop-shadow(0 18px 22px rgba(0,0,0,.35)); }
      video.footage.inset { inset: auto; left: 130px; top: 600px; width: 820px; height: 615px; object-fit: cover; box-shadow: 0 20px 50px rgba(0,0,0,.25); }
      img.footage.bandbg { inset: 0; left: 0; top: 0; width: 1080px; height: 1920px; object-fit: cover; filter: blur(30px) brightness(0.4); }
      video.footage.bandbg { inset: 0; left: 0; top: 0; width: 1080px; height: 1920px; object-fit: cover; filter: blur(30px) brightness(0.4); transform: scale(1.2); }
      .cinev { position: absolute; left: 40px; top: 400px; width: 1000px; height: 1040px; border-radius: 34px; background: radial-gradient(ellipse at 50% 42%, rgba(0,0,0,0) 38%, rgba(0,0,0,.78) 100%); }
'''
if LOOK == "deploy":
    css += '''
      .capx { font-size: 56px; letter-spacing: -0.01em; }
      .capx .k { font-size: 1.0em; text-transform: none; }
      .credit { top: auto !important; bottom: 120px; left: 40px !important; font-size: 18px; background: rgba(0,0,0,.45); }
      .endlogo { position: absolute; left: 0; width: 1080px; top: 860px; text-align: center; font: 900 70px/1 "Montserrat", Arial, sans-serif; letter-spacing: .03em; color: #0b0b0d; white-space: nowrap; }
      .endcur { margin-left: 6px; }
      .endsub { position: absolute; left: 0; width: 1080px; top: 980px; text-align: center; font: 700 30px/1 "Montserrat", Arial, sans-serif; letter-spacing: .22em; color: #0b0b0d; }
'''
if GOLD.upper() != "#FACC27":          # Tal 2026-12-05 (Thaha V2): "copy that kind of captions color" from his Arno & Mubin titles - the big word is FILLED gold, not white with a gold shadow
    css += f'''
      .kwd {{ color: {GOLD}; text-shadow: 0 3px 0 rgba(0,0,0,.35), 0 6px 22px rgba(0,0,0,.55); }}
'''
if CAPLOOK == "arno":          # measured off his Arno & Mubin frames: white serif caps, gold Anton with a thin pale edge and a dark drop
    css += f'''
      @font-face {{ font-family: "Source Serif 4"; src: url("fonts/SourceSerif4.ttf"); font-weight: 200 900; }}
      .capx.dp {{ left: 40px; width: 1000px; font: 600 80px/1 "Source Serif 4", Georgia, serif; text-transform: uppercase; letter-spacing: 0.005em; color: #fff; text-shadow: 0 2px 0 rgba(0,0,0,.35), 0 4px 18px rgba(0,0,0,.55); white-space: nowrap; }}
      .kwd {{ font: 400 230px/0.9 "Anton", sans-serif; color: {GOLD}; -webkit-text-stroke: 5px #f3ead9; paint-order: stroke fill; text-shadow: 0 5px 0 rgba(0,0,0,.35), 0 8px 26px rgba(0,0,0,.6); }}
'''
if CAPLOOK == "obsession":          # 2026-12-05 Obsession captions (see the caption loop)
    css += '''
      .obw { position: absolute; left: 40px; width: 1000px; top: 960px; transform: translateY(-50%); text-align: center; color: #FDFAF7; }
      .obl { font: 700 54px/1.2 "Inter", Arial, sans-serif; letter-spacing: -0.02em; white-space: nowrap; text-shadow: 0 2px 4px rgba(0,0,0,.5), 0 2px 16px rgba(0,0,0,.28); }
      .obl.obk { font-weight: 800; letter-spacing: -0.025em; }
      .obw.obd { color: #0b0b0b; } .obw.obd .obl { text-shadow: none; }
      .obw.obx .obl { text-shadow: none; }
      .obw.obx .ow { display: inline-block; background: rgba(26,21,20,.9); padding: 0.04em 0.2em 0.06em; margin: 0 -0.06em; }          /* the box builds word by word with the words (Deploy) */
      .ow { opacity: 0; }
'''
if WCARDS:          # 2026-12-05 red/white word cards + highlighter
    css += '''
      .wct { position: absolute; left: 70px; width: 940px; top: 960px; transform: translateY(-50%); text-align: center; font: 700 64px/1.25 "Inter", Arial, sans-serif; letter-spacing: -0.02em; text-shadow: 0 2px 4px rgba(0,0,0,.25); }
      .wcw { opacity: 0; }
      .hlw { position: relative; display: inline-block; isolation: isolate; }
      .hlb { position: absolute; left: -0.14em; right: -0.14em; top: 0.08em; bottom: 0.02em; z-index: -1; transform-origin: 0 50%; transform: scaleX(0); border-radius: 0.06em; }
      .wgrain { position: absolute; inset: -40px; opacity: .5; mix-blend-mode: overlay; background-image: url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='256' height='256'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.85' numOctaves='2' seed='7' stitchTiles='stitch'/><feColorMatrix type='saturate' values='0'/></filter><rect width='100%' height='100%' filter='url(%23n)'/></svg>"); }
      .wvig { position: absolute; inset: 0; background: radial-gradient(ellipse 75% 60% at 50% 50%, rgba(0,0,0,0) 45%, rgba(0,0,0,.30) 100%); }
'''
if STRIPSH:          # 2026-12-05 audit: 16:9 letterbox strip on black (y 0.34-0.66; rolefont middle captions: y 0.15-0.47, STRIPTOP)
    css += '''
      .footage.strip { inset: auto; left: 0; top: STRIPTOPpx; width: 1080px; height: 608px; object-fit: cover; }
      .stripbar { position: absolute; left: 0; width: 1080px; background: #020202; }
'''
    css = css.replace("top: STRIPTOPpx;", f"top: {STRIPTOP}px;")
if FLAGOUT:          # 2026-12-05 audit: flag stickers
    css += '''
      .flagst { position: absolute; height: auto; border: 12px solid #fff; border-radius: 12px; box-shadow: 0 14px 30px rgba(0,0,0,.45); }
'''
if HBSPAN:          # 2026-12-05 audit: headline-box hook
    css += '''
      .hbwrap { position: absolute; left: 0; width: 1080px; top: 1200px; display: flex; flex-direction: column; align-items: center; }
      .hbtag { font: 800 30px/1 "Inter", Arial, sans-serif; letter-spacing: .05em; text-transform: uppercase; color: #0b0b0d; background: #FACC27; padding: 11px 20px 10px; border-radius: 999px; margin-bottom: 16px; }
      .hbbox { max-width: 940px; background: #FBFDFC; color: #0b0b0d; font: 800 64px/1.08 "Inter", Arial, sans-serif; letter-spacing: -0.02em; text-transform: uppercase; text-align: center; padding: 22px 30px 20px; border-radius: 6px; box-shadow: 0 10px 30px rgba(0,0,0,.35); }
'''
if CBOXUSED[0]:          # 2026-12-05 audit: caption box (review: thin white serif over the lit Burj / busy engravings)
    css += '''
      .cb .capx.dp, .cb .kwd { left: 0; right: 0; width: fit-content; max-width: 1040px; margin: 0 auto; background: rgba(26,21,20,.86); padding: 4px 24px 10px; border-radius: 8px; box-sizing: border-box; }
      .cb .kwd { padding: 10px 26px 6px; }
'''
if WTYPE[0]:          # 2026-12-05 audit: typed word card
    css += '''
      .wch { opacity: 0; }
'''
if CAPLOOK in ("twofont", "rolefont"):          # 2026-12-05 audit: two-font caption line
    css += f'''
      .tfl {{ position: absolute; left: 40px; width: 1000px; transform: translateY(-50%); text-align: center; white-space: nowrap; color: #FBF7F0; font-family: "Inter", Arial, sans-serif; font-weight: 800; line-height: 1.1; letter-spacing: -0.01em; text-transform: uppercase; text-shadow: 0 2px 4px rgba(0,0,0,.55), 0 3px 18px rgba(0,0,0,.35); }}
      .tfw {{ opacity: 0; }}
      .tfs {{ font-family: "Cormorant Garamond", "EB Garamond", Georgia, serif; font-style: italic; font-weight: 600; font-size: 1.9em; letter-spacing: 0; text-transform: none; font-variant-numeric: lining-nums; color: {GOLD if TWOFONT_GOLD else "#F3E6D2"}; }}
      .tfl.tfd, .tfl.tfd .tfs {{ color: #2B1F14; text-shadow: none; }}
      .tfl.rf {{ text-transform: none; letter-spacing: -0.03em; color: #F8F8F5; text-shadow: 0 2px 3px rgba(0,0,0,.5), 0 3px 12px rgba(0,0,0,.3); }}
      .tfl.rf .tfs {{ font-size: 1.14em; font-weight: 500; color: #F8F8F5; }}
      .tfl.rf.tfd, .tfl.rf.tfd .tfs {{ color: #0b0b0b; text-shadow: none; }}
'''
if CQSPAN:          # 2026-12-05 caption-slot counters
    css += '''
      .cqw { position: absolute; left: 40px; width: 1000px; transform: translateY(-50%); text-align: center; color: #FDFAF7; font: 700 54px/1.2 "Inter", Arial, sans-serif; letter-spacing: -0.02em; white-space: nowrap; text-shadow: 0 2px 4px rgba(0,0,0,.5), 0 2px 16px rgba(0,0,0,.28); }
      .cqn { font-size: 1.35em; font-weight: 800; font-variant-numeric: tabular-nums; }
'''
if "fmt" in JSDEF:
    tl.insert(0, r"function _fmtN(v,dec,com){var s=v.toFixed(dec); if(com){var p=s.split('.'); p[0]=p[0].replace(/\B(?=(\d{3})+(?!\d))/g, ','); s=p.join('.');} return s;}")
if "blur" in JSDEF:
    tl.insert(0, "function _obE(p){return p>0?0.4+0.6*p:0;}")
    if CAPLOOK in ("twofont", "rolefont"):
        tl.insert(0, "function _tfE(p){return p>0?0.3+0.7*p:0;}")          # 30% on the word, eased to 100% (Corteiz 30 -> 70 -> 100 over 3 frames)          # opacity jumps 0 -> 40% on the word, then eases to 100%; at progress 0 it is 0, so any seek order is safe
if os.environ.get('HOOK_ONLY'):
    DUR = float(os.environ['HOOK_ONLY'])
html = f'''<!doctype html>
<html lang="en" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.14.2/dist/gsap.min.js"></script>
    <link rel="stylesheet" href="captions.css" />
    <style>{css}</style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="1080" data-height="1920">
{chr(10).join(h)}
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      const tl = gsap.timeline({{ paused: true }});
      {chr(10).join("      " + x for x in tl).strip()}
      tl.to({{}}, {{ duration: 0.01 }}, {DUR - 0.01});
      window.__timelines["main"] = tl;
      tl.seek(0);
    </script>
  </body>
</html>
'''
if GOLD.upper() != "#FACC27":          # every hard-coded house gold (captions, chips, numbers, base.css) takes the story's gold
    html = re.sub("#FACC27", GOLD, html, flags=re.I).replace("rgba(250,204,39,", "rgba(%d,%d,%d," % tuple(int(GOLD[i:i + 2], 16) for i in (1, 3, 5)))
# ---- 2026-12-15 GLITCH GATE verdict: nothing is written unless every check passed ----
import hashlib as _hl
json.dump({"shotgeo": {str(k_): v_ for k_, v_ in SHOTGEO.items()}, "capslots": CAPDBG}, open("_facegate.json", "w", encoding="utf-8"))          # for facesheet.py          # written on a refusal too, so the refused captions can be looked at
print(f"GLITCH GATE {GATE_VERSION}: {len(GATE_ERR)} refused, {len(GATE_NOTE)} notes")
for n_ in GATE_NOTE:
    print("  NOTE   ", n_)
for e_ in GATE_ERR:
    print("  REFUSED", e_)
if GATE_ERR and os.environ.get("GATE_TEST_WRITE_REFUSED"):          # control test only: write the refused build so an outside checker can count what is left
    open("index.html", "w", encoding="utf-8", newline="").write(html)
    json.dump({"T": T, "shots": shots, "caps": caps, "DUR": DUR}, open("timeline.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)
if GATE_ERR:
    open("_GATE-REFUSED.txt", "w", encoding="utf-8").write(f"engine {GATE_VERSION}: index.html NOT written\n" + "\n".join(GATE_ERR) + "\n")
    sys.exit(f"engine: GLITCH GATE refused {len(GATE_ERR)} problem(s); index.html was NOT written (the REFUSED lines above say what to change)")
if os.path.exists("_GATE-REFUSED.txt"):
    os.remove("_GATE-REFUSED.txt")
open("index.html", "w", encoding="utf-8", newline="").write(html)
_gate = {"version": GATE_VERSION, "story_sha1": _hl.sha1(open(STORYFILE, "rb").read()).hexdigest(), "index_sha1": _hl.sha1(html.encode("utf-8")).hexdigest(),
         "media_in": {str(q_): MEDIA[q_]["ms"] for q_ in MEDIA}, "notes": GATE_NOTE}
json.dump({"T": T, "shots": shots, "caps": caps, "DUR": DUR, "gate": _gate}, open("timeline.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)
gaps = [round(T[SEQ[i + 1][0]][0] - T[SEQ[i][0]][1], 2) for i in range(len(SEQ) - 1)]
print(f"{DUR}s total, voice ends {VOICE_END:.2f}; {len(shots)} shots = {round(len(shots) / DUR * 60)} a minute; shortest shot {min(s[1] - s[0] for s in shots):.2f}s; {len(caps)} captions; longest pause {max(gaps)}s")
for s in shots:
    print(f"  {s[0]:6.2f}-{s[1]:6.2f}  {s[6]:4s} {s[2]} {s[3]}")
if getattr(S, "PACE", None):          # 2026-12-05 audit: PACE = (45, 60) checks picture changes a minute over the voiced part (the explainer target)
    lo_, hi_ = S.PACE
    n_ = len([s for s in shots if s[6] != "end"])
    pm_ = round(n_ / max(1, VOICE_END) * 60)
    print(f"PACE {pm_} picture changes a minute over the voice ({n_} shots / {VOICE_END:.1f} s): " + ("OK" if lo_ <= pm_ <= hi_ else f"OUTSIDE {lo_}-{hi_} - split or merge shots"))
