"""Myron Gaines x the rabbi (FIU livestream, 2 Dec 2026) -> vertical reel.

Source is HIS stream: a 1920x1080 side-by-side (Myron left, the guest right) with a live chat
burned into Myron's top-left corner (slurs in it) and a stats bar top-right. Layout here:
  0-470    black band, white title box (house title, make-title-box.py)
  470-1195 the guest half, cropped clear of the stats bar
  1195-1920 Myron's half, chat painted out per frame from a clean plate (his head is kept:
           a person mask from the blurred difference to the plate, opened so thin text lines drop out)
Captions: "classic" look (render-caption.py), on the seam. Then stamp-logo.py (logo + 1 s outro).

  python build.py            -> out/REEL_RAW.mp4, out/REEL.mp4 (stamped), out/REEL_preview.mp4
"""
import json, os, subprocess, sys, glob
import numpy as np, cv2

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.normpath(os.path.join(HERE, "../carousels/myron-gaines-ucla/src/fiu-16-28.mp4"))
WORDS = os.path.normpath(os.path.join(HERE, "../carousels/myron-gaines-ucla/src/fiu-words.json"))
SCRIPTS = os.path.normpath(os.path.join(HERE, "../../scripts"))
OUT = os.path.join(HERE, "out"); os.makedirs(OUT, exist_ok=True)
TMP = os.path.join(HERE, "tmp"); os.makedirs(TMP, exist_ok=True)

TITLE = "A rabbi invited Myron Gaines\nto Shabbat dinner"
# file seconds (stream time = t + 960). Each beat starts 0.12 s before its first word.
BEATS = [
    (151.46, 168.50),  # one question: Shabbat dinner? no no no / never been / dreidels
    (175.82, 186.88),  # you're more than welcome / why not? / not a fan of the state of Israel
    (187.96, 214.50),  # State of Israel aside: challah, wine, kids, candles / Mossad joke / my wife's cooking / but no
    (221.88, 228.88),  # forget Israel: your experience of Jews, what is it like?
    (243.40, 250.80),  # no issue with the religion, deep respect for Abrahamic religion
    (288.34, 297.60),  # you just said that, which is amazing / Abraham, the forefather
    (379.60, 391.95),  # different politics at my table, Republicans, Democrats / why wouldn't you sit?
    (393.54, 398.52),  # even if you disagreed with me on Zionism?
    (401.32, 409.88),  # I just wouldn't / the invitation's always open / I appreciate that
]
FIX = {"Massad's": "Mossad's", "letting": "lighting", "-bye.": "bye."}

W, BAND, PH = 1080, 468, 726                         # panel 1080x726 from a 952x640 crop (even heights: x264 refuses odd)
TOP_CROP = "952:640:968:120"                         # guest half, below the stats bar
BOT_CROP = "652:438:300:95"                          # Myron half, RIGHT of the chat column (chat never crosses x 295;
                                                     # a painted-out corner leaked: the camera reframes, no plate fits)
RW, RH = 420, 360                                    # chat corner handled per frame
FF = "ffmpeg"


def run(cmd, **kw):
    r = subprocess.run(cmd, capture_output=True, **kw)
    if r.returncode:
        sys.stderr.write(r.stderr.decode("utf-8", "replace")[-3000:]); sys.exit(1)
    return r


# ---------------------------------------------------------------- clean plate of the chat corner
def plate():
    p = os.path.join(HERE, "plate_clean2.png")
    if os.path.exists(p):
        return cv2.imread(p)
    fr = []
    for t in np.arange(150, 410, 2.0):
        r = run([FF, "-v", "error", "-ss", f"{t:.2f}", "-i", SRC, "-frames:v", "1", "-vf", f"crop={RW}:{RH}:0:0",
                 "-f", "rawvideo", "-pix_fmt", "bgr24", "-"])
        fr.append(np.frombuffer(r.stdout, np.uint8).reshape(RH, RW, 3).astype(np.float32))
    a = np.stack(fr)
    med = np.median(a, axis=0)
    for _ in range(2):                                # drop samples far from the median (text, a leaning head), re-median
        dev = np.abs(a - med).max(axis=3, keepdims=True)
        m = np.where(dev < 30, a, np.nan)
        med = np.where(np.isnan(np.nanmedian(m, axis=0)), med, np.nanmedian(m, axis=0))
    out = med.astype(np.uint8)
    cv2.imwrite(p, out)
    return out


def region_mask():
    yy, xx = np.mgrid[0:RH, 0:RW]
    mx = np.clip((350 - xx) / 28.0, 0, 1)             # solid to x 322, gone by x 350
    my = np.clip((330 - yy) / 28.0, 0, 1)             # solid to y 302, gone by y 330
    return np.minimum(mx, my).astype(np.float32)


KER_OPEN = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (45, 45))
KER_DIL = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (31, 31))


def clean_corner(i, a, b, pl, rm):
    """Write tmp/corner_i.mkv: the chat corner of every frame of the beat, text replaced by the plate."""
    out = os.path.join(TMP, f"corner_{a:.2f}_{b:.2f}.mkv")
    if os.path.exists(out):
        return out
    rd = subprocess.Popen([FF, "-v", "error", "-ss", f"{a:.3f}", "-t", f"{b - a:.3f}", "-i", SRC, "-vf",
                           f"crop={RW}:{RH}:0:0", "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], stdout=subprocess.PIPE)
    wr = subprocess.Popen([FF, "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{RW}x{RH}", "-r", "30",
                           "-i", "-", "-c:v", "ffv1", out], stdin=subprocess.PIPE)
    plb = cv2.GaussianBlur(cv2.cvtColor(pl, cv2.COLOR_BGR2GRAY).astype(np.float32), (0, 0), 6)
    plf = pl.astype(np.float32)
    n, people = 0, 0
    while True:
        buf = rd.stdout.read(RW * RH * 3)
        if len(buf) < RW * RH * 3:
            break
        f = np.frombuffer(buf, np.uint8).reshape(RH, RW, 3)
        g = cv2.GaussianBlur(cv2.cvtColor(f, cv2.COLOR_BGR2GRAY).astype(np.float32), (0, 0), 6)
        person = (np.abs(g - plb) > 22).astype(np.uint8)
        person = cv2.morphologyEx(person, cv2.MORPH_OPEN, KER_OPEN)     # thin text lines cannot hold a 45 px disc
        person = cv2.dilate(person, KER_DIL)
        person = cv2.GaussianBlur(person.astype(np.float32), (0, 0), 6)
        m = (rm * (1 - np.clip(person, 0, 1)))[..., None]
        people += int(person.max() > 0.5)
        o = f.astype(np.float32) * (1 - m) + plf * m
        wr.stdin.write(o.astype(np.uint8).tobytes()); n += 1
    wr.stdin.close(); wr.wait(); rd.wait()
    print(f"  corner {i}: {n} frames, person in corner on {people}")
    return out


def beat(i, a, b, corner):
    out = os.path.join(TMP, f"beat_{a:.2f}_{b:.2f}.mp4")
    if os.path.exists(out) and os.path.getsize(out) > 0:
        return out
    d = b - a
    fc = (f"[0:v]setpts=PTS-STARTPTS,split[x][y];"
          f"[x]crop={TOP_CROP},scale={W}:{PH}:flags=lanczos,setsar=1[t];"
          f"[y]crop={BOT_CROP},scale={W}:{PH}:flags=lanczos,setsar=1[m];"
          f"color=c=black:s={W}x{BAND}:r=30:d={d:.3f}[band];"
          f"[band][t][m]vstack=3,format=yuv420p[v];"
          f"[0:a]asetpts=PTS-STARTPTS,afade=t=in:d=0.04,afade=t=out:st={d - 0.08:.3f}:d=0.08,aresample=48000[au]")
    run([FF, "-v", "error", "-y", "-ss", f"{a:.3f}", "-t", f"{d:.3f}", "-i", SRC,
         "-filter_complex", fc, "-map", "[v]", "-map", "[au]", "-r", "30", "-c:v", "libx264", "-crf", "16",
         "-preset", "fast", "-c:a", "aac", "-b:a", "192k", "-ac", "2", out])
    return out


# ---------------------------------------------------------------- captions from the real word timings
def phrases():
    """Clause captions from the real word timings: break at . ? ! always, at a comma once 3+ words, at a pause;
    a clause longer than MAXC is cut into balanced pieces; a piece on screen < 0.8 s joins its neighbour (<= 7 words)."""
    import math
    MAXC = 32
    segs = json.load(open(WORDS, encoding="utf-8"))
    words = [w for s in segs for w in s["words"]]
    pieces, cum = [], 0.0
    for bi, (a, b) in enumerate(BEATS):
        ws = [dict(w=FIX.get(w["w"].strip(), w["w"].strip()), s=w["s"] - a + cum, e=min(w["e"], b) - a + cum)
              for w in words if a - 0.02 <= w["s"] < b - 0.1 and w["w"].strip()]
        ws = [w for w in ws if w["w"] != "-" or True]
        if ws and ws[0]["w"] != "-":
            ws[0]["w"] = ws[0]["w"][0].upper() + ws[0]["w"][1:]
        clauses, cur = [], []
        for w in ws:
            if w["w"] == "-":                          # a cut-off sentence: end the clause, show no dash
                if cur:
                    cur[-1] = dict(cur[-1], w=cur[-1]["w"].rstrip(",") + "...")
                    clauses.append(cur); cur = []
                continue
            if cur and w["s"] - cur[-1]["e"] > 0.55:
                clauses.append(cur); cur = []
            cur.append(w)
            if w["w"][-1] in ".?!" or (w["w"][-1] == "," and len(cur) >= 3):
                clauses.append(cur); cur = []
        if cur:
            clauses.append(cur)
        for cl in clauses:
            txt = " ".join(x["w"] for x in cl)
            n = math.ceil(len(txt) / MAXC)
            if n <= 1 or len(cl) < 4:
                pieces.append(dict(words=cl, beat=bi)); continue
            # balanced cut points by character count
            cuts, acc, tot, k = [], 0, len(txt), 1
            for j, x in enumerate(cl[:-1]):
                acc += len(x["w"]) + 1
                if acc >= tot * k / n:
                    cuts.append(j + 1); k += 1
            prev = 0
            for c in cuts + [len(cl)]:
                if c > prev:
                    pieces.append(dict(words=cl[prev:c], beat=bi)); prev = c
        cum += b - a
    # merge flashes
    dur = lambda p: p["words"][-1]["e"] - p["words"][0]["s"]
    changed = True
    while changed:
        changed = False
        for k, p in enumerate(pieces):
            if dur(p) >= 0.8:
                continue
            order = (k - 1, k + 1) if p["words"][-1]["w"][-1] in ".?!" else (k + 1, k - 1)   # a finished sentence joins the one before
            nb = [q for q in order if 0 <= q < len(pieces) and pieces[q]["beat"] == p["beat"]
                  and len(pieces[q]["words"]) + len(p["words"]) <= 7]
            if not nb:
                continue
            q = nb[0]
            lo, hi = min(k, q), max(k, q)
            pieces[lo]["words"] = pieces[lo]["words"] + pieces[hi]["words"]
            del pieces[hi]; changed = True
            break
    edges, cum = [], 0.0
    for a, b in BEATS:
        cum += b - a; edges.append(cum)
    res = []
    for k, p in enumerate(pieces):
        s = p["words"][0]["s"]; e = p["words"][-1]["e"] + 0.3
        nxt = pieces[k + 1]["words"][0]["s"] if k + 1 < len(pieces) else 1e9
        if nxt - e < 0.5:
            e = nxt
        e = min(e, nxt, edges[p["beat"]])
        res.append({"s": round(max(0, s - 0.03), 3), "e": round(e - 0.03, 3), "text": " ".join(w["w"] for w in p["words"])})
    return res


def main():
    parts = []
    for i, (a, b) in enumerate(BEATS):
        bo = os.path.join(TMP, f"beat_{a:.2f}_{b:.2f}.mp4")
        if not (os.path.exists(bo) and os.path.getsize(bo) > 0):
            beat(i, a, b, None)
        parts.append(bo)
    lst = os.path.join(TMP, "list.txt")
    open(lst, "w").write("".join(f"file '{p.replace(os.sep, '/')}'\n" for p in parts))
    cat = os.path.join(TMP, "cat.mp4")
    run([FF, "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", cat])

    caps = phrases()
    json.dump(caps, open(os.path.join(HERE, "cues.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    capdir = os.path.join(TMP, "caps"); os.makedirs(capdir, exist_ok=True)
    for f in glob.glob(capdir + "/*.png"):
        os.remove(f)
    r = run([sys.executable, os.path.join(SCRIPTS, "render-caption.py"), capdir, "940", "72"],
            input=json.dumps([{"text": c["text"], "style": "classic"} for c in caps]).encode())
    pngs = json.loads(r.stdout.decode())
    tpng = os.path.join(TMP, "title.png")
    tw = json.loads(run([sys.executable, os.path.join(SCRIPTS, "make-title-box.py"), TITLE, tpng, "70"]).stdout.decode())
    ty = BAND - tw["h"] - 34

    inputs = [cat, tpng] + [p["file"] for p in pngs]
    chain, last = [], "[0:v]"
    chain.append(f"{last}[1:v]overlay=(W-w)/2:{ty}[v1]"); last = "[v1]"
    CAPC = 1150                                       # caption centre: lower edge of the guest panel, over the seam
    for k, (c, p) in enumerate(zip(caps, pngs)):
        lab = f"[c{k}]"
        chain.append(f"{last}[{k + 2}:v]overlay=(W-w)/2:{CAPC - p['h'] // 2}:enable='between(t,{c['s']},{c['e']})'{lab}")
        last = lab
    chain.append(f"{last}format=yuv420p[vo]")
    args = [FF, "-v", "error", "-y"]
    for p in inputs:
        args += ["-i", p]
    script = os.path.join(TMP, "fc.txt"); open(script, "w").write(";\n".join(chain))
    raw = os.path.join(OUT, "REEL_RAW.mp4")
    run(args + ["-/filter_complex", script, "-map", "[vo]", "-map", "0:a",
                "-af", "loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000", "-c:v", "libx264", "-crf", "18", "-preset", "medium",
                "-color_range", "tv", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
                "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", raw])
    final = os.path.join(OUT, "REEL.mp4")
    run([sys.executable, os.path.join(SCRIPTS, "stamp-logo.py"), raw, final, "--width", "170", "--y", "190"])
    prev = os.path.join(OUT, "REEL_preview.mp4")
    run([FF, "-v", "error", "-y", "-i", final, "-vf", "scale=720:1280:flags=lanczos", "-c:v", "libx264", "-crf", "26",
         "-preset", "medium", "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", prev])
    print("captions:", len(caps), "title:", tw, "->", final, prev)


if __name__ == "__main__":
    main()
