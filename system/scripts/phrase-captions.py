# PHRASE-CAPTIONS - one PHRASE per caption, in the look of Tal's own edits, laid on a
# finished build-edit render whose beats were rendered WITHOUT captions ("nocap": true).
#
#   python system/scripts/phrase-captions.py <slug> [preview]
#
# Generalised 2026-11-14 from projects/homeless-day/make-cues.py + stitch-v6.sh (LESSONS 215):
# the builder's chunker splits a phrase into 2-3 word pieces and drops quiet lines, and Tal
# asked for captions "like the example video I did": small bold white sentence case with
# punctuation, one phrase at a time (render-caption.py style "tal").
#
# WORDING, per clip id, first hit wins:
#   1. projects/<slug>/phrases.json   { "<id or 8-char prefix>": [ {start,end,text}, ... ] }
#   2. projects/_frameio/cache/translate/<id>.json   (hand-written English for Hebrew/Arabic)
#   3. auto: the clip's own aligned words, broken at punctuation and at ~MAXCH characters
# then edit.json "captionFix": {"wrong": "right"} is applied to every caption.
# TIMING: each cue start snaps to the nearest WhisperX word onset within 0.35 s.
# A beat with push.mute or push.nocue gets no captions. Cue list is written to
# projects/<slug>/cues.json - derived, never typed by hand.
#
# Input film  = projects/<slug>/<edit.out>            (from build-edit, all beats nocap)
# Output film = projects/<slug>/<edit.out minus _RAW>_CAP.mp4   (or ..._preview.mp4, 540x960)
import glob, json, os, re, subprocess, sys
from PIL import Image, ImageDraw, ImageFont

ROOT = "C:/Users/taldo/Downloads/videos to edit/system"
CACHE = ROOT + "/projects/_frameio/cache"
slug = sys.argv[1]
PREVIEW = len(sys.argv) > 2 and sys.argv[2] == "preview"
P = f"{ROOT}/projects/{slug}"
cfg = json.load(open(P + "/edit.json", encoding="utf-8"))
SIZE, CAP_Y, MAXW = cfg.get("capSize", 52), cfg.get("capY", 0.68), 1000
MAXCH = cfg.get("phraseChars", 34)
FONT = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", SIZE)
# "classic" (Tal's 2026-11-15 reference, "What makes / you happy?") is TWO short lines of a big face: a phrase
# splits only when it cannot fit on two of them, measured in its own font. The one-line Arial rule chopped
# every phrase into 2-word scraps ("time someone") at capSize 108.
# "povsub" (2026-11-26, his 123K Nissim reel DewAic1INGP): small sentence-case Montserrat Bold, white, *gold* key
# words, at most TWO short lines (~470 px each). Pairs with "pops" (below). Spec: formats/pov-walk-up.md section 0.
POVSUB = cfg.get("captionStyle") == "povsub"
if POVSUB:
    SIZE = cfg.get("capSize", 46)
    CAP_Y = cfg.get("capY", 0.69)
    FONT = ImageFont.truetype("C:/Users/taldo/Downloads/videos to edit/system/assets-fonts/Montserrat.ttf", SIZE)
    try:
        FONT.set_variation_by_name("Bold")
    except Exception:
        pass
    MAXW = 2 * 470
    MAXCH = cfg.get("phraseChars", 36)
# "md" (Tal 2026-12-20, MD Motivator reels): Arial Narrow Bold, white, yellow for phrases marked "yellow": true in
# phrases.json (hook, message voice-over, *stage notes*). The yellow flag rides in the cue's "sub" slot as "__yellow__"
# so a split phrase keeps it. capSize 70, capY 0.62.
MD = cfg.get("captionStyle") == "md"
if MD:
    SIZE = cfg.get("capSize", 70)
    CAP_Y = cfg.get("capY", 0.62)
    FONT = ImageFont.truetype("C:/Windows/Fonts/ARIALNB.TTF", SIZE)
    MAXW = 2 * 600
if cfg.get("captionStyle") == "classic":
    FONT = ImageFont.truetype("C:/Windows/Fonts/seguibl.ttf", SIZE)
    MAXW = int(2 * 930 * 0.92)
# 2026-12-05, his NAS-style edits (formats/nas-explainer.md "Built 2026-12-05"): "nissim" (Montserrat Bold 64, y 0.634,
# optional yellow translation line from phrases.json "sub"), "fabian" (heavy serif + thin outline, y 0.65, a *marked*
# word drawn under it in gold Anton, gold translation line), "nvidia" (small Arial 48, y 0.633). Each caps the words
# a caption shows ("capWords": nissim 3, nvidia 4, fabian 5 - measured 1-3 / 2-4 / 2-5) and is pinned by its FIRST
# line, so a key word or translation hangs below without moving it.
NASLOOK = cfg.get("captionStyle") if cfg.get("captionStyle") in ("nissim", "fabian", "nvidia") else None
if NASLOOK:
    SIZE = cfg.get("capSize", {"nissim": 64, "fabian": 93, "nvidia": 48}[NASLOOK])
    CAP_Y = cfg.get("capY", {"nissim": 0.634, "fabian": 0.65, "nvidia": 0.633}[NASLOOK])
    if NASLOOK == "nissim":
        FONT = ImageFont.truetype("C:/Users/taldo/Downloads/videos to edit/system/assets-fonts/Montserrat.ttf", SIZE)
        FONT.set_variation_by_name("Bold")
    elif NASLOOK == "fabian":
        FONT = ImageFont.truetype("C:/Users/taldo/Downloads/videos to edit/system/assets-fonts/SourceSerif4.ttf", SIZE)
        FONT.set_variation_by_name("Black")
    else:
        FONT = ImageFont.truetype("C:/Windows/Fonts/arial.ttf", SIZE)
    MAXW = {"nissim": 900, "fabian": 2 * 880, "nvidia": 760}[NASLOOK]
    NASWORDS = cfg.get("capWords", {"nissim": 3, "fabian": 5, "nvidia": 4}[NASLOOK])
# "dose" (Tal 2026-12-19, formats/street-qa-dose.md): Century Gothic, white, shadow, one line. A beat whose push has
# "question": true gets the big opening-question look (DOSE_QSIZE, 1-2 words, centred y 0.62); every other cue is the
# small answer look (capSize, 1-3 words, centred at capY 0.84).
DOSE = cfg.get("captionStyle") == "dose"
if DOSE:
    SIZE = cfg.get("capSize", 84)
    CAP_Y = cfg.get("capY", 0.842)
    DOSE_QSIZE, DOSE_QY = cfg.get("questionSize", 132), cfg.get("questionY", 0.618)
    # Tal 2026-12-19 on the first Dose renders: "the captions need to be one line ... like 'My community here', I liked
    # how that was". An answer caption is ONE line of at most ~20 characters (that one is 18), never two lines.
    DOSE_MAXC = cfg.get("doseMaxChars", 20)
    FONT = ImageFont.truetype("C:/Windows/Fonts/GOTHIC.TTF", SIZE)
    MAXW = 1000
# "karaoke" (Tal 2026-11-20, his reel Df8FR3ro9e5): ONE line of 2-4 caps words, the spoken word yellow. Measured in
# its own face, upper-cased; KMAX words a line at most.
KARAOKE = cfg.get("captionStyle") == "karaoke"
KMAX = cfg.get("karaokeWords", 4)
# 2026-11-26, his teachers reel DeXlBu5R0Tu (formats/pov-walk-up.md section 0): "karaokeCase": "spoken" = the words as said,
# lowercase, a capital only on a name or I, no punctuation; "karaokeItalic" / "karaokeOutline": true; a phrase in
# phrases.json may carry "sub" (the Arabic line), drawn small under every karaoke piece of that phrase.
KCASE = cfg.get("karaokeCase", "upper")


# 2026-11-26 (QA on pov-maasai): a name that opens a sentence ("Israel is your home") lost its capital. Every
# capitalised word in a captionFix value ("israel": "Israel") is a name and keeps it.
NAMES = {w for v in (cfg.get("captionFix") or {}).values() for w in re.findall(r"[A-Z][\w'’-]*", v)}


def spoken(t):
    """'You are a Jew. Are you' -> 'you are a Jew. are you': a sentence-initial capital goes, a name's stays.
    Punctuation is kept here (the line breaker reads it); render-caption drops it for case "spoken"."""
    out, start = [], True
    for w in t.split():
        m = re.match(r"^(\W*)(\w[\w'’-]*)(.*)$", w)
        if m:
            pre, bare, post = m.groups()
            if start and bare[:1].isupper() and not re.fullmatch(r"I('[a-zA-Z]+)?", bare) and not bare.isupper()                     and bare not in NAMES:
                bare = bare[:1].lower() + bare[1:]
            if re.fullmatch(r"i('[a-z]+)?", bare):          # whisper's unpunctuated runs write "i love", "i'm"
                bare = "I" + bare[1:]
            w = pre + bare + post
            start = bool(re.search(r"[.!?]\W*$", w))
        out.append(w)
    return " ".join(out)
if KARAOKE:
    SIZE = cfg.get("capSize", 74)
    FONT = ImageFont.truetype("C:/Users/taldo/Downloads/videos to edit/system/assets-fonts/Montserrat.ttf", SIZE)
    try:
        FONT.set_variation_by_axes([800])
    except Exception:
        pass
    MAXW = 940
    _gl = FONT.getlength
    FONT.getlength = lambda t: _gl(t.upper())


def dur(f):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                 "-of", "csv=p=0", f], capture_output=True, text=True).stdout.strip())


beat_dirs = sorted(glob.glob(P + "/beats_*"), key=os.path.getmtime)
if not beat_dirs:
    sys.exit("no beats_* folder in " + P + " - run build-edit first")
BD = beat_dirs[-1].replace("\\", "/")
film = f"{P}/{cfg['out']}"
if not os.path.exists(film):
    sys.exit("missing " + film)
# 2026-12-09 INSERTS TRACK (scripts/apply-inserts.mjs, skills/tal-video-editor/MOTION.md): when the edit has "inserts"
# and apply-inserts wrote <out>_INS_RAW.mp4 from THIS film (inserts.resolved.json), caption that film instead, and keep
# captions out of every "nocap" window (a card carries its own words: nas-explainer TOP LESSON 7). A RAW rebuilt after
# the inserts were applied makes the _INS film stale: it is ignored, loudly.
NOCAP_WIN = []
_ri = P + "/inserts.resolved.json"
if cfg.get("inserts") and os.path.exists(_ri):
    _r = json.load(open(_ri, encoding="utf-8"))
    _ins = os.path.join(P, _r.get("output", ""))
    if _r.get("source") == cfg["out"] and os.path.exists(_ins) and abs(os.path.getsize(film) - _r.get("sourceSize", -1)) == 0             and os.path.getmtime(_ins) >= os.path.getmtime(film):
        film = _ins.replace("\\", "/")
        NOCAP_WIN = [(w["at"], w["to"]) for w in _r.get("windows", []) if w.get("nocap")]
        print(f"  inserts: captioning {_r['output']} ({len(_r.get('windows', []))} inserts, {len(NOCAP_WIN)} nocap windows)")
    else:
        print(f"  !! inserts.resolved.json does not match {cfg['out']} (rebuilt since?) - run apply-inserts again; captioning the RAW without inserts", file=sys.stderr)

hand = {}
if os.path.exists(P + "/phrases.json"):
    hand = json.load(open(P + "/phrases.json", encoding="utf-8"))


# A caption never ends on a word that needs the next one ("About two and a" / "half hours"): Tal 2026-11-16,
# "make them better" on the six drafts, where 40 captions broke like that. Length breaks carry these forward.
HARD = {"a", "an", "the", "my", "your", "our", "their", "his", "her", "of", "to", "for", "with", "in", "on", "at",
        "from", "by", "about", "very"}                      # a caption must never end here
WEAK = HARD | {"and", "but", "so", "because", "if", "when", "that", "or", "as", "i", "i'm", "you're", "we're",
               "they're", "it", "we", "they", "he's", "she's", "it's", "there's", "just", "is", "are", "be", "not",
               "don't", "can", "will", "would", "i'll"}     # better not


# ...and a second line reads best when it STARTS a phrase: "Because my parents taught me / to help people",
# "That gives me happiness / in my life" (Ahava final, 2026-11-17: "taught / me to help", "That gives me / happiness").
STARTERS = {"and", "but", "because", "so", "to", "for", "in", "when", "with", "that", "if", "or", "than", "from",
            "at", "on", "until", "while", "who", "where", "which", "after", "before", "like"}


def binds(w, k):
    """True when w[k-1] and w[k] belong together and must not be split onto two captions: "two and a half",
    "going to", "feel like", "passed away", "how many" (promenade final, 2026-11-17: the STARTERS bonus alone
    split all five)."""
    lw = lambda i: re.sub(r"[^\w']", "", w[i].lower()) if 0 <= i < len(w) else ""
    a, b = lw(k - 1), lw(k)
    if w[k - 1].rstrip()[-1:] in ",.!?;:":
        return False
    if b == "to" and a in {"going", "want", "wants", "wanted", "have", "has", "had", "got", "need", "needs", "able",
                           "trying", "used", "supposed", "like", "love", "came", "come"}:
        return True
    if b == "like" and a in {"feel", "feels", "felt", "look", "looks", "looked", "sounds", "seems"}:
        return True
    if b == "and" and lw(k + 1) == "a" and lw(k + 2) in {"half", "quarter"}:
        return True
    if b in {"away", "up", "out", "off", "down", "back", "over", "on", "in"} and a in {"passed", "pass", "give",
            "gave", "came", "come", "get", "got", "take", "took", "hold", "holding", "go", "went", "pick", "picked", "giving",
            "handing", "hand", "shut", "shutting", "set", "find", "figure", "sit", "stand", "turn", "turned"}:
        return True
    return a in {"how", "so", "too", "very", "a", "an", "the"}


def weak(t, words=None):
    t = t.strip()
    return not re.search(r"[.!?,;:]$", t) and re.sub(r"[^\w']", "", t.lower()) in (words or WEAK)


def auto_phrases(words):
    """aligned words -> phrases: break after . ! ? always, after , when the phrase is long enough,
    and before a word that would push the line past MAXCH."""
    out, cur = [], []
    def flush():
        if cur:
            out.append({"start": cur[0]["start"], "end": cur[-1]["end"],
                        "text": " ".join(w["word"].strip() for w in cur)})
            cur.clear()
    for k, w in enumerate(words):
        t = w["word"].strip()
        if not t:
            continue
        if cur and w["start"] - cur[-1]["end"] > 0.6:
            flush()
        elif cur and len(" ".join(x["word"].strip() for x in cur)) + 1 + len(t) > MAXCH:
            carry = []
            while len(cur) > 1 and weak(cur[-1]["word"]) and len(carry) < 3:
                carry.insert(0, cur.pop())
            flush()
            cur.extend(carry)
        cur.append(w)
        if re.search(r"[.!?]$", t) or (t.endswith(",") and len(" ".join(x["word"].strip() for x in cur)) >= 14):
            flush()
    flush()
    # never leave a one-word orphan that belongs to the phrase before it
    fixed = []
    for p in out:
        if fixed and len(p["text"].split()) == 1 and not re.search(r"[.!?]$", fixed[-1]["text"]) \
                and len(fixed[-1]["text"]) + 1 + len(p["text"]) <= MAXCH + 8 and p["start"] - fixed[-1]["end"] < 0.4:
            fixed[-1]["end"] = p["end"]; fixed[-1]["text"] += " " + p["text"]
        else:
            fixed.append(p)
    for k, p in enumerate(fixed):      # a capital only where a sentence starts
        if k == 0 or re.search(r"[.!?]$", fixed[k - 1]["text"]):
            p["text"] = p["text"][:1].upper() + p["text"][1:]
    return fixed


def phrases_for(aid):
    for k, v in hand.items():
        if aid.startswith(k):
            return v, "hand"
    tp = f"{CACHE}/translate/{aid}.json"
    if os.path.exists(tp):
        return json.load(open(tp, encoding="utf-8"))["segments"], "translate"
    own = json.load(open(f"{CACHE}/transcripts/{aid}.json", encoding="utf-8"))
    return auto_phrases(sorted(own.get("words", []), key=lambda w: w["start"])), "auto"


def fix(t):
    for a, b in (cfg.get("captionFix") or {}).items():
        t = re.sub(re.escape(a), b, t, flags=re.I)
    return t.strip()


cues, off, last_start = [], 0.0, 0.0
BEATS = {}                      # n -> (film offset, clip in-point, length, clip id): where pops find their word
nb = len(cfg["beats"])
for n, b in enumerate(cfg["beats"], 1):
    d = dur(f"{BD}/{n:02d}.mp4")
    _p = (b[6] if len(b) > 6 else None) or {}
    BEATS[n] = (off, (_p.get("audio") or {}).get("at", b[1]), d, (_p.get("audio") or {}).get("id") or b[0])
    last_start = off
    push = (b[6] if len(b) > 6 else None) or {}
    aid = (push.get("audio") or {}).get("id") or b[0]
    A = (push.get("audio") or {}).get("at", b[1])
    if push.get("card"):
        # A question shown as TEXT with no voice under it (Tal 2026-12-19, Dose shoot: only the interviewer's own final
        # ask is heard; a question Tal asked himself plays the guest listening, over room tone, with the words on screen).
        # Split like a spoken Dose question (2 words a piece), spread evenly over the beat.
        cw = fix(push["card"]).split()
        pcs = [" ".join(cw[i:i + 2]) for i in range(0, len(cw), 2)]
        a0, span = 0.1, max(0.5, d - 0.15)
        for k, t in enumerate(pcs):
            c = {"beat": n, "at": round(off + a0 + span * k / len(pcs), 3),
                 "to": round(off + a0 + span * (k + 1) / len(pcs), 3), "text": t, "src": "card"}
            if DOSE:
                c["q"] = True
            cues.append(c)
    if not push.get("mute") and not push.get("nocue"):
        tf = f"{CACHE}/transcripts/{aid}.json"
        if not os.path.exists(tf):
            print(f"  !! beat {n}: no transcript for {aid[:8]}", file=sys.stderr)
        else:
            own = json.load(open(tf, encoding="utf-8"))
            if not own.get("aligned"):
                print(f"  !! beat {n}: {aid[:8]} is not WhisperX-aligned - caption timing is loose", file=sys.stderr)
            onsets = [w["start"] for w in own.get("words", [])]
            segs, src = phrases_for(aid)
            if src == "auto":
                # 2026-11-26 (pov-arno V1): an unpunctuated run ("...neo-nazi i am a former neo-nazi do you mind if...")
                # made ONE long auto phrase across two shots; clipped into the shorter one, it showed "do you mind" over
                # a shot where nobody says it. Auto phrases are now built from THIS beat's own words only.
                segs = auto_phrases(sorted([w for w in own.get("words", []) if A - 0.05 <= w["start"] < A + d - 0.05],
                                           key=lambda w: w["start"]))
            mine = []
            for s in sorted(segs, key=lambda s: s["start"]):
                mid = (s["start"] + s["end"]) / 2
                if not (A - 0.05 <= mid <= A + d + 0.05) or s["start"] < A - 0.6:
                    continue
                st = s["start"]
                # "exact": true on a phrase = its time was measured by hand (sound level + a window re-read) because
                # the clip's alignment drifted there (LESSONS 222) - do not pull it onto a drifted word onset
                near = [] if s.get("exact") else [o for o in onsets if abs(o - st) <= 0.35]
                if near:
                    st = min(near, key=lambda o: abs(o - st))
                t = fix(s["text"])
                if KARAOKE and KCASE == "spoken":
                    t = spoken(t)
                if t:
                    mine.append([max(0.0, st - A), min(d, s["end"] - A), t, s.get("sub") or ("__yellow__" if MD and s.get("yellow") else None)])
            fit = []
            for a, z, t, sb in mine:                  # split what cannot fit on one line (a split keeps its phrase's sub)
                parts = [[a, z, t]]
                big = (lambda t: (len(t.split()) > KMAX or FONT.getlength(t) > MAXW) and len(t.split()) >= 2) if KARAOKE                     else (lambda t: (len(t.split()) > (2 if push.get("question") else 3) or (not push.get("question") and len(t) > DOSE_MAXC)) and len(t.split()) >= 2) if DOSE                     else (lambda t: (len(t.split()) > NASWORDS or FONT.getlength(t) > MAXW) and len(t.split()) >= 2) if NASLOOK                     else (lambda t: FONT.getlength(t) > MAXW and len(t.split()) >= 4)
                while any(big(x[2]) for x in parts):
                    nxt = []
                    for a2, z2, t2 in parts:
                        if not big(t2):
                            nxt.append([a2, z2, t2]); continue
                        w = t2.split()
                        ks = list(range(2, len(w) - 1)) or [max(1, len(w) // 2)]
                        best = min(ks, key=lambda k: abs(len(" ".join(w[:k])) - len(t2) / 2)
                                   - (5 if w[k - 1].endswith(",") else 0) - (8 if re.search(r"[.!?]$", w[k - 1]) else 0)
                                   + (40 if weak(w[k - 1], HARD) else 15 if weak(w[k - 1]) else 0)
                                   - (12 if re.sub(r"[^\w']", "", w[k].lower()) in STARTERS else 0)
                                   + (50 if binds(w, k) else 0)
                                   + (30 if min(len(" ".join(w[:k])), len(" ".join(w[k:]))) < 10 else 0))
                        t1, t3 = " ".join(w[:best]), " ".join(w[best:])
                        # 2026-11-27 (Tal: "the captions are not timed the same place"): the next line starts when its
                        # first word is SAID. It used to be placed by letter count, so any pause inside a sentence ("So...
                        # just spread kindness") lit the next line up to 0.8 s early. Letter count only as a fallback when
                        # the spoken words and the caption words do not line up one-to-one (a captionFix changed the count).
                        pw = sorted([x for x in own.get("words", []) if A + a2 - 0.06 <= x["start"] < A + z2 - 0.02
                                     and re.search(r"\w", x["word"])], key=lambda x: x["start"])
                        if len(pw) == len(w) and a2 < pw[best]["start"] - A < z2:
                            cut = pw[best]["start"] - A
                        else:
                            cut = a2 + (z2 - a2) * len(t1) / len(t2)
                        nxt += [[a2, cut, t1], [cut, z2, t3]]
                    parts = nxt
                fit += [p + [sb] for p in parts]
            if DOSE and not push.get("question"):
                # 2026-12-19 (Dose 5321: fast speech left 3-word answer captions on screen 0.26-0.44 s): a piece that
                # would show under 0.8 s joins the next one, up to 7 words (render_dose puts it on two lines), and never
                # across a sentence end. Same rule as holdCaptions in the builder (LESSONS 62, 66).
                mg = []
                for p_ in fit:
                    if mg:
                        a0, z0, t0, s0 = mg[-1]
                        if p_[0] - a0 < 0.8 and len(t0 + " " + p_[2]) <= DOSE_MAXC and not re.search(r"[.!?]$", t0):
                            mg[-1] = [a0, p_[1], t0 + " " + p_[2], s0]
                            continue
                    mg.append(list(p_))
                if len(mg) > 1 and mg[-1][1] - mg[-1][0] < 0.8 and len(mg[-2][2] + " " + mg[-1][2]) <= DOSE_MAXC \
                        and not re.search(r"[.!?]$", mg[-2][2]):
                    mg[-2:] = [[mg[-2][0], mg[-1][1], mg[-2][2] + " " + mg[-1][2], mg[-2][3]]]
                fit = mg
            for k, (a, z, t, sb) in enumerate(fit):
                nxt = fit[k + 1][0] if k + 1 < len(fit) else d
                z = min(nxt, max(z + 0.25, a + 0.8))  # readable, never past the next line or the cut
                if z - a < 0.25 and k + 1 < len(fit):
                    # Sivan final 2026-11-17: "I saw" and "So you" were split off, timed at 0.15 s and DROPPED, so
                    # the captions read "that it's written..." and "don't need to be...". Carry it into the next piece.
                    fit[k + 1] = [a, fit[k + 1][1], t + " " + fit[k + 1][2], fit[k + 1][3]]
                    print(f"  .. beat {n}: '{t}' too short to show - joined to the next caption", file=sys.stderr)
                    continue
                if z - a >= 0.25:
                    c = {"beat": n, "at": round(off + a, 3), "to": round(off + z, 3), "text": t, "src": src}
                    if DOSE and push.get("question"):
                        c["q"] = True
                    if sb and cfg.get("subLine", True):
                        c["sub"] = sb
                    if KARAOKE:
                        ws = t.split()
                        cw = [w["start"] - A for w in own.get("words", []) if a - 0.2 <= w["start"] - A < z - 0.05]
                        if len(cw) != len(ws):
                            L = [len(w) + 1 for w in ws]
                            cw = [a + (z - a) * sum(L[:i]) / sum(L) for i in range(len(ws))]
                        cw[0] = a
                        c["wst"] = [round(off + max(a, min(x, z - 0.05)), 3) for x in cw]
                    cues.append(c)
    off += d

if NOCAP_WIN:                     # inserts that carry their own words: no caption may show under them
    _n = len(cues)
    def _clip(c):
        for a, z in NOCAP_WIN:
            if c["at"] < z and a < c["to"]:
                if c["at"] >= a - 0.05:          # starts inside the window: push the start to its end, or drop it
                    c = {**c, "at": round(z, 3)}
                else:                            # starts before: end it as the card arrives
                    c = {**c, "to": round(a, 3)}
        return c
    cues = [c for c in map(_clip, cues) if c["to"] - c["at"] >= 0.12]
    if "wst" in (cues[0] if cues else {}):
        cues = [{**c, "wst": [max(c["at"], min(x, c["to"])) for x in c["wst"]]} for c in cues]
    print(f"  inserts: {_n - len(cues)} caption(s) dropped, others trimmed out of {len(NOCAP_WIN)} nocap window(s)")

# 2026-12-20 (Iman V5, Tal: "22 seconds, there's no captions"): a hand phrase that runs across a cut belongs to neither beat
# and was dropped WITHOUT A WORD - 7 seconds of speech. Every spoken word must now have a caption or a nocap window.
_miss = []
for _n2, (_o, _a, _d, _id) in BEATS.items():
    _f = f"{CACHE}/transcripts/{_id}.json"
    for _w in (json.load(open(_f, encoding="utf-8")).get("words", []) if os.path.exists(_f) else []):
        _t = _o + _w["start"] - _a + 0.05
        if _a <= _w["start"] < _a + _d - 0.1 and not any(c["at"] - 0.35 <= _t <= c["to"] + 0.15 for c in cues) and not any(x <= _t < y for x, y in NOCAP_WIN):
            _miss.append((round(_t, 2), _w["word"].strip()))
if _miss:
    print(f"  !! {len(_miss)} SPOKEN WORD(S) WITH NO CAPTION: " + " ".join(f"{w}@{t}" for t, w in _miss[:40]), file=sys.stderr)

total = dur(film)
if abs(total - off) > 0.25:
    print(f"  !! beats add up to {off:.2f}s but the film is {total:.2f}s - captions may drift", file=sys.stderr)

R = P + "/_review/cues"
os.makedirs(R, exist_ok=True)
if KARAOKE:                       # one cue per word: the same line, that word yellow
    sub = []
    for c in cues:
        ws = c["wst"]
        for i in range(len(ws)):
            z = ws[i + 1] if i + 1 < len(ws) else c["to"]
            if z - ws[i] >= 0.04:
                sub.append({**c, "at": ws[i], "to": round(z, 3), "key": i})
    cues = sub
    meta = json.loads(subprocess.run(["python", ROOT + "/scripts/render-caption.py", R, str(MAXW), str(SIZE)],
                                     input=json.dumps([{"text": c["text"], "style": "karaoke",
                                                        "key": c["key"], "color": cfg.get("capColor"), "case": KCASE,
                                                        "italic": cfg.get("karaokeItalic", False), "outline": cfg.get("karaokeOutline", False), "font": cfg.get("capFont"),
                                                        "sub": c.get("sub")}
                                                       for c in cues]).encode("utf-8"),
                                     capture_output=True).stdout.decode("utf-8").strip())
elif DOSE:
    meta = json.loads(subprocess.run(["python", ROOT + "/scripts/render-caption.py", R, str(MAXW), str(SIZE)],
                                     input=json.dumps([{"text": c["text"], "style": "dose", "size": DOSE_QSIZE if c.get("q") else SIZE}
                                                       for c in cues]).encode("utf-8"),
                                     capture_output=True).stdout.decode("utf-8").strip())
elif POVSUB:
    meta = json.loads(subprocess.run(["python", ROOT + "/scripts/render-caption.py", R, str(MAXW), str(SIZE)],
                                     input=json.dumps([{"text": c["text"], "style": "povsub", "size": SIZE} for c in cues]).encode("utf-8"),
                                     capture_output=True).stdout.decode("utf-8").strip())
elif MD:
    meta = json.loads(subprocess.run(["python", ROOT + "/scripts/render-caption.py", R, str(MAXW), str(SIZE)],
                                     input=json.dumps([{"text": c["text"], "style": "md", "size": SIZE, "yellow": c.get("sub") == "__yellow__"}
                                                       for c in cues]).encode("utf-8"),
                                     capture_output=True).stdout.decode("utf-8").strip())
elif NASLOOK:
    meta = json.loads(subprocess.run(["python", ROOT + "/scripts/render-caption.py", R, str(MAXW), str(SIZE)],
                                     input=json.dumps([{"text": c["text"], "style": NASLOOK, "size": SIZE, "sub": c.get("sub")}
                                                       for c in cues]).encode("utf-8"),
                                     capture_output=True).stdout.decode("utf-8").strip())
else:
  meta = json.loads(subprocess.run(["python", ROOT + "/scripts/render-caption.py", R, str(MAXW), str(SIZE)],
                                 input=json.dumps([{"text": c["text"], "style": cfg.get("captionStyle") if cfg.get("captionStyle") == "classic" else "tal", "keepcase": True,
                                                   "color": cfg.get("capColor"), "caps": cfg.get("capCaps", False)} for c in cues]).encode("utf-8"),
                                 capture_output=True).stdout.decode("utf-8").strip())
for c, m in zip(cues, meta):
    c["file"], c["w"], c["h"] = m["file"], m["w"], m["h"]
    c["text"] = c["text"].replace("*", "")         # *gold* marks are for the renderer; checkers read plain words
    if DOSE:
        c["y"] = round(1920 * (DOSE_QY if c.get("q") else CAP_Y) - m["cy"])
    if m.get("cy") is not None and (c.get("sub") or NASLOOK):       # a sub line hangs BELOW: the English line stays at capY
        c["y"] = round(1920 * CAP_Y - m["cy"])

# POPS (2026-11-26, his Nissim reel DewAic1INGP): the keyword card - a small gold serif italic lead-in over a big white
# caps word ("raised / MUSLIM", "then / CHRISTIANITY", "converted in / 2013"), shown with the subtitle under it.
#   edit.json "pops": [{"beat": 3, "word": "Muslim", "lead": "raised", "big": "Muslim", "hold": 2.0}]
#   word  - starts on that word's WhisperX onset inside that beat (first match, or "nth": 2); or "at": secs into the beat
#   big   - the big word (default = word); a number is drawn big and gold. "y" = the big word's centre (default 0.527)
#   photo - "broll/x.jpg" + label/note/credit: his archive photo card (pastor reel), top at 0.50 H; the captions
#           move to capYPhoto (0.205) while it shows
#   icon  - "✡️" (any one emoji), "pride" (drawn rainbow flag) or "../_pov_assets/flag-india.png": a symbol
#           popping in over the speaker (centre 0.44 H) on the word that names it (Tal 2026-11-26)
#   every pop POPS IN (0.22 s ease-out-back scale) with a sound - pop.wav, whoosh.wav for a photo - unless
#   "anim": false / "sfx": false. Sounds: projects/_pov_assets/sfx (scripts/make-sfx.py), ~9 dB under the voice
#   pill  - "It's not what you see": the yellow myth card of his 505K reel (y 0.70, black on yellow); with a caption
#           style that sits near 0.62-0.70, also set "replace": true so the caption steps aside under it
#   replace: true - his "EXCUSE ME" / "WE EXIST." / "I'm a / BLACK JEW": sits where the subtitle sits and the
#             subtitle steps aside for those seconds
#   md: true - the line in the md caption look (yellow unless "yellow": false), e.g. Sivan's held "Link in bio"
# Each pop is a cue with "src": "pop" - a graphic, not a transcript line.
pops = []
for pp in cfg.get("pops") or []:
    if pp["beat"] not in BEATS:
        print(f"  !! pop {pp}: no beat {pp['beat']}", file=sys.stderr); continue
    boff, bA, bd, baid = BEATS[pp["beat"]]
    if "at" in pp:
        st = float(pp["at"])
    else:
        ws = json.load(open(f"{CACHE}/transcripts/{baid}.json", encoding="utf-8")).get("words", [])
        key = re.sub(r"[^\w']", "", pp["word"].lower())
        hits = [w["start"] - bA for w in sorted(ws, key=lambda w: w["start"])
                if bA - 0.05 <= w["start"] <= bA + bd and re.sub(r"[^\w']", "", w["word"].lower()) == key]
        if len(hits) < pp.get("nth", 1):
            print(f"  !! pop: '{pp['word']}' not spoken in beat {pp['beat']} - skipped", file=sys.stderr); continue
        st = hits[pp.get("nth", 1) - 1]
    at = round(boff + max(0.0, st - 0.05), 3)
    pops.append({"beat": pp["beat"], "at": at, "to": round(min(off, at + pp.get("hold", 2.0)), 3),
                 "text": pp.get("pill") or " / ".join(x for x in (pp.get("lead"), pp.get("big") or pp.get("word")) if x), "src": "pop",
                 "_r": ({"style": "md", "text": pp.get("big") or pp.get("word", ""), "size": pp.get("size", 70),
                         "yellow": pp.get("yellow", True)} if pp.get("md") else
                        {"style": "titleword", "big": pp.get("big") or pp.get("word", ""), "lead": pp.get("lead"),
                         "size": pp.get("size", 154), "leadSize": pp.get("leadSize"), "leadFont": pp.get("leadFont", "serif"),
                         "shadow": pp.get("shadow", "extrude"), "align": pp.get("align", "center"), "color": pp.get("color"),
                         "squeeze": pp.get("squeeze", 1.0)} if pp.get("titleword") else
                        {"style": "icon", "icon": (os.path.join(P, pp["icon"]) if os.path.exists(os.path.join(P, pp["icon"]))
                                                   else pp["icon"]), "size": pp.get("size", 400)} if pp.get("icon") else
                        {"style": "photo", "photo": os.path.join(P, pp["photo"]), "label": pp.get("label"), "note": pp.get("note"),
                         "credit": pp.get("credit"), "bw": pp.get("bw", True)} if pp.get("photo") else
                        {"style": "pill", "text": pp["pill"], "size": pp.get("size", 64)} if pp.get("pill") else
                        {"style": "pop", "big": pp.get("big") or pp.get("word", ""), "lead": pp.get("lead"),
                         "size": pp.get("size", 78), "number": pp.get("number"), "color": pp.get("color")}),
                 "_y": pp.get("y", 0.44 if pp.get("icon") or pp.get("titleword") else 0.50 if pp.get("photo") else 0.72 if pp.get("pill") else
                              CAP_Y if pp.get("replace") else 0.527),
                 "anim": pp.get("anim", True),
                 "sfx": None if pp.get("sfx") is False or (pp.get("titleword") and not pp.get("sfx")) else (pp.get("sfx") or ("whoosh" if pp.get("photo") else "pop")),
                 **({"x": pp["x"]} if pp.get("x") is not None else {}),
                 "photo": bool(pp.get("photo")),
                 "replace": bool(pp.get("replace"))})
if pops:
    pm = json.loads(subprocess.run(["python", ROOT + "/scripts/render-caption.py", R + "/pops", "1000", "78"],
                                   input=json.dumps([p["_r"] for p in pops]).encode("utf-8"),
                                   capture_output=True).stdout.decode("utf-8").strip())
    for p, m in zip(pops, pm):
        p["file"], p["w"], p["h"] = m["file"], m["w"], m["h"]
        _yy = p.pop("_y")
        p["y"] = round(1920 * _yy - m["top"]) if p["photo"] else round(1920 * _yy - m.get("cy", m["h"] / 2)); p.pop("_r")
    for p in [p for p in pops if p.pop("photo")]:           # his pastor reel: captions go UP (~0.205 H) over a photo card
        for c in cues:
            if c["at"] < p["to"] - 0.02 and c["to"] > p["at"] + 0.02:
                c["y"] = round(1920 * cfg.get("capYPhoto", 0.205) - c.get("h", 0) / 2)
    for p in [p for p in pops if p.pop("replace")]:         # the subtitle steps aside under a replacing pop
        cues = [c for c in cues if c["to"] <= p["at"] + 0.02 or c["at"] >= p["to"] - 0.02]
    cues = sorted(cues + pops, key=lambda c: c["at"])
    print(f"  {len(pops)} pops", file=sys.stderr)

# END TEXT over the last shot (white bold lines on black rounded boxes, near the top)
if cfg.get("endText"):
    ef = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", 46)
    px, py = 20, 11
    boxes = [(ef.getlength(t), t) for t in cfg["endText"]]
    lh = 46 + 2 * py + 6
    im = Image.new("RGBA", (1080, lh * len(boxes) + 8), (0, 0, 0, 0)); dr = ImageDraw.Draw(im)
    for k, (w, t) in enumerate(boxes):
        x0 = (1080 - w) / 2 - px
        dr.rounded_rectangle([x0, k * lh, x0 + w + 2 * px, k * lh + lh + 4], radius=14, fill=(0, 0, 0, 255))
    for k, (w, t) in enumerate(boxes):
        dr.text(((1080 - w) / 2, k * lh + py + 2), t, font=ef, fill=(255, 255, 255, 255))
    ep = R + "/endtext.png"; im.save(ep)
    cues.append({"beat": nb, "at": round(last_start + 0.25, 3), "to": round(off, 3), "text": " / ".join(cfg["endText"]),
                 "file": ep, "w": im.width, "h": im.height, "y": cfg.get("endTextY", 190), "src": "endText"})

# "capYAt": [[from_s, to_s, centre_y]] - a close punch-in puts the chin under the caption line; move the captions
# of those seconds below it (Iman V6.1, 2026-12-20: 0.66 sat on his mouth at 10.7 s and 72 s).
for c in cues:
    for a_, b_, y_ in cfg.get("capYAt", []):
        if a_ <= c["at"] < b_ and not c.get("anim"):
            c["y"] = round(1920 * y_ - c["h"] / 2)
# Every cue carries its real y BEFORE cues.json is written: capface-check reads it (2026-12-21, the md style left y to
# the overlay loop, and capYAt was applied after the dump, so the check saw neither).
for c in cues:
    c.setdefault("y", round(1920 * CAP_Y - c["h"] / 2))
json.dump({"total": round(off, 3), "cues": cues}, open(P + "/cues.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)

# Every caption position is in 1080x1920 pixels. A film built with `build-edit --preview` is 540x960, and
# 2026-11-20 every caption of INST V7 landed below the bottom edge (y ~1267 on a 960-high frame): only the end
# text near the top showed, and Tal got a video with no captions. Refuse anything that is not 1080x1920.
_wh = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height",
                      "-of", "csv=p=0", film], capture_output=True, text=True).stdout.strip()
_wh = ",".join([v for v in _wh.replace("\n", ",").split(",") if v][:2])   # some builds print "1080,1920," (a trailing field)
if _wh != "1080,1920":
    sys.exit(f"!! {film} is {_wh}, not 1080,1920 - captions would sit off-frame. Rebuild it WITHOUT --preview "
             f"(this script makes the low-res preview itself with the 'preview' argument).")
lines, prev = [], "[0:v]"
SFXDIR = os.path.join(ROOT, "projects", "_pov_assets", "sfx")
# 2026-12-05: a sound not in _pov_assets/sfx (glitch, impact, boomshort, shimmer, whoosh-short ...) comes from the
# ai-story-kit library, the one engine.py uses (new.sh copies it from ai-story-rami-bassam/v4/sfx).
SFXLIB = os.path.join(ROOT, "projects", "ai-story-rami-bassam", "v4", "sfx")
def sfx_path(n):
    p_ = os.path.join(SFXDIR, n + ".wav")
    return p_ if os.path.exists(p_) else os.path.join(SFXLIB, n + ".wav")
for k, c in enumerate(cues, 1):
    y = c.get("y", round(1920 * CAP_Y - c["h"] / 2))
    if c.get("anim"):
        # POP-IN (2026-11-26, Tal: "VFX"): the card scales up from nothing with a little overshoot (ease-out-back,
        # 0.22 s) about its own centre. The image is a looped input, so `t` is film time.
        x = f"clip((t-{c['at']})/0.22,0,1)"
        sc = f"max(0.04,1+2.70158*pow({x}-1,3)+1.70158*pow({x}-1,2))"
        yc = y + c["h"] / 2
        lines.append(f"[{k}:v]scale=w='iw*{sc}':h='ih*{sc}':eval=frame[s{k}]")
        xo = "(W-w)/2" if c.get("x") is None else f"{c['x'] + c['w'] / 2}-w/2"     # "x": a pop's left edge in px (2026-12-05)
        lines.append(f"{prev}[s{k}]overlay=x='{xo}':y='{yc}-h/2':enable='gte(t,{c['at']})*lt(t,{c['to']})'[v{k}]")
    else:
        lines.append(f"{prev}[{k}:v]overlay={'(W-w)/2' if c.get('x') is None else c['x']}:{y}:enable='gte(t,{c['at']})*lt(t,{c['to']})'[v{k}]")
    prev = f"[v{k}]"
lines.append(f"{prev}scale=540:960[vo]" if PREVIEW else f"{prev}null[vo]")

base = re.sub(r"_RAW$", "", os.path.splitext(cfg["out"])[0])
out = f"{P}/{base}_{'preview' if PREVIEW else 'CAP'}.mp4"
enc = ["-c:v", "libx264", "-preset", "veryfast", "-crf", "26"] if PREVIEW else       ["-c:v", "libx264", "-preset", "medium", "-crf", "19", "-color_range", "tv", "-colorspace", "bt709"]
cmd = ["ffmpeg", "-v", "error", "-y", "-i", film]
for c in cues:
    # a path relative to the project: an 80 s karaoke cut has ~300 caption inputs, and absolute paths took the
    # command past Windows' 32,767-character limit (WinError 206, pov-black-christian 2026-11-26)
    rel = os.path.relpath(c["file"], P).replace("\\", "/")
    cmd += (["-loop", "1", "-framerate", "30", "-t", f"{off + 1:.2f}", "-i", rel] if c.get("anim") else ["-i", rel])
# LOUDNESS: the builder's own pass lands a speech-only film near -16 LUFS; deliver at -14 (TP <= -1.5).
# One static gain + a limiter, so the dynamics inside the film are untouched.
m = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", film, "-af", "ebur128=peak=true", "-f", "null", "-"],
                   capture_output=True, text=True).stderr
I_now = float(re.findall(r"I:\s+(-?[\d.]+) LUFS", m)[-1])
gain = round(-14.0 - I_now, 2)
print(f"loudness {I_now} LUFS -> gain {gain} dB")
sfx = [c for c in cues if c.get("sfx")]
if sfx:     # the pop sounds are mixed under the voice; the gain + limiter run after the mix
    n0 = len(cues) + 1
    for c in sfx:
        cmd += ["-i", sfx_path(c["sfx"])]
    alines = [f"[0:a]volume={gain}dB[a0]"]
    for q, c in enumerate(sfx):
        ms = max(0, int(round(c["at"] * 1000)))
        alines.append(f"[{n0 + q}:a]aresample=48000,adelay={ms}:all=1,volume=-9dB[x{q}]")
    alines.append("[a0]" + "".join(f"[x{q}]" for q in range(len(sfx))) +
                  f"amix=inputs={len(sfx) + 1}:normalize=0:dropout_transition=0:duration=first,"
                  "alimiter=limit=0.84:attack=3:release=60:level=false[ao]")
    lines += alines
    amap = ["-map", "[ao]", "-c:a", "aac", "-b:a", "192k", "-ar", "48000"]
    print(f"  {len(sfx)} pop sounds mixed under the voice")
else:
    amap = ["-map", "0:a"] + (["-af", f"volume={gain}dB,alimiter=limit=0.84:attack=3:release=60:level=false", "-c:a", "aac",
                               "-b:a", "192k", "-ar", "48000"] if abs(gain) > 0.4 else ["-c:a", "copy"])
script = P + "/_review/overlay.ffscript"
open(script, "w", encoding="utf-8").write(";\n".join(lines))
cmd += ["-/filter_complex", script, "-map", "[vo]", *amap, *enc, "-pix_fmt", "yuv420p", "-movflags", "+faststart", out]
r = subprocess.run(cmd, capture_output=True, text=True, cwd=P)
if r.returncode:
    sys.exit(r.stderr[-1500:])
print(f"{len(cues)} cues, film {off:.2f}s -> {out}")
for c in cues:
    print(f"  {c['beat']:02d} {c['at']:7.2f}-{c['to']:7.2f}  [{c['src'][:4]}] {c['text']}")
