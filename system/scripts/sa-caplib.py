"""Shared captions (26 Dec): Tal's reel DgA4TzhRAxr look, but no caption flashes by. Phrases come from shots.SAY: "|" = phrase, "||" = the speaker changes.
Short phrases are joined (one or two rows) until they can be read; two people never share a row."""
import json, os, re, subprocess, sys
from PIL import Image, ImageFont
SYS = "C:/Users/taldo/Downloads/videos to edit/system"; FPS = 30; SIZE, MAXW, CY, YEL = 77, 960, .667, [248, 233, 9]; ROW = 98
_F = ImageFont.truetype(SYS + "/assets-fonts/Montserrat.ttf", SIZE); _F.set_variation_by_axes([800])
LOOSE = set("a an the and or but to of in on at for from with is are was were be my your his her our their that this so if as by not i".split())
wd = lambda ws: _F.getlength(" ".join(w[0] for w in ws).upper())
bare = lambda w: re.sub(r"[^\w']", "", w[0]).lower()
def rows(U):
    """1 or 2 rows for phrases U (list of (words, speaker)) -> (rows, cost) or None"""
    allw = [w for u, _ in U for w in u]; cuts = [k for k in range(1, len(U)) if U[k][1] != U[k - 1][1] or U[k - 1][0][-1][0][-1] in "?."]; talk = any(U[k][1] != U[k - 1][1] for k in cuts)
    if len(cuts) > 1: return None
    if not cuts and wd(allw) <= MAXW - 6: return [allw], 0
    if not cuts and wd(allw) <= 1040: return [allw], 2.5          # drawn a touch smaller (the drawing script fits it)
    best = None; n = 0; edges = []
    for u, _ in U: n += len(u); edges.append(n)
    for q in ([sum(len(u) for u, _ in U[:cuts[0]])] if cuts else range(1, len(allw))):
        a, b = allw[:q], allw[q:]
        if max(wd(a), wd(b)) > 1040: continue
        c = (4 if max(wd(a), wd(b)) > MAXW - 6 else 0) + abs(wd(a) - wd(b)) / 200 + (0 if q in edges else 3) + (5 if not cuts and bare(a[-1]) in LOOSE else 0)
        if best is None or c < best[1]: best = ([a, b], c)
    return best and (best[0], best[1] + 3 + (14 if talk else 17 if cuts else 0))
def split_wide(U):
    out = []
    for ws, s in U:
        st = [ws]
        while st:
            w = st.pop(0)
            if wd(w) <= MAXW - 6 or len(w) < 2: out.append((w, s)); continue
            q = min(range(1, len(w)), key=lambda q: max(wd(w[:q]), wd(w[q:])) + (120 if bare(w[q - 1]) in LOOSE else 0)); st = [w[:q], w[q:]] + st
    return out
def group(L, n):
    """L = [[word, start, end, line, score]] of one shot of n seconds -> [(rows, start, end)]"""
    U, spk, last = [], 0, None
    for w in L:
        if last is None or w[3] != last:
            if last is not None and w[3] - last > 1: spk += 1
            U.append(([], spk)); last = w[3]
        U[-1][0].append(w)
    U = split_wide(U); N = len(U); st = lambda i: max(0, U[i][0][0][1] - .03)
    def end(j):
        le = U[j - 1][0][-1][2]; nx = st(j) if j < N else n; return min(n, nx if nx - le < .7 else le + .6)
    best = [None] * (N + 1); best[0] = (0, None, None)
    for j in range(1, N + 1):
        for i in range(max(0, j - 6), j):
            if best[i] is None: continue
            r = rows(U[i:j]); k = sum(len(u) for u, _ in U[i:j])
            if not r or k > 10: continue
            d = end(j) - st(i); c = r[1] + (0 if k <= 7 else (k - 7) ** 2 * 3) + (((.95 - d) * 10) ** 2 if d < .95 else 0) + (60 if d < .65 else 0) + (max(0, d - 2.4) * 14 if j - i > 1 else 0)
            if j < N and U[j][1] == U[j - 1][1] and bare(U[j - 1][0][-1]) in LOOSE: c += 20
            if U[i][1] != U[j - 1][1] and j < N and U[j][1] == U[j - 1][1]: c += 45          # the second speaker's line must be finished here
            if U[i][1] != U[j - 1][1] and i and U[i - 1][1] == U[i][1] and U[i - 1][0][-1][0][-1] not in "?.": c += 6
            if any(U[q][0][-1][0][-1] in "?." for q in range(i, j - 1)) and j < N and U[j][1] == U[j - 1][1] and U[j - 1][0][-1][0][-1] not in "?.": c += 10
            t = best[i][0] + c + 1.5
            if best[j] is None or t < best[j][0]: best[j] = (t, i, r[0])
    out = []; j = N
    while j: _, i, r = best[j]; out.append((r, st(i), end(j))); j = i
    return out[::-1]
def cues(EP, AT, LEN):
    out = []; no = 0
    for i, L in json.load(open(EP + "/words.json")).items():
        k = f"S{int(i):02d}"
        if k not in AT: continue
        t0, n = AT[k], LEN[k]
        for q, w in enumerate(L):
            if w[1] is None: a = next((x[2] for x in L[q::-1] if x[2] is not None), 0); b = next((x[1] for x in L[q:] if x[1] is not None), a + .3); w[1], w[2] = a, max(b, a + .1)
        for q in range(1, len(L)): L[q][1] = max(L[q][1], L[q - 1][1] + .05)
        for R, a, z in group(L, n):
            ws = [w for r in R for w in r]; s = [a] + [max(a, w[1] - .03) for w in ws[1:]] + [z]
            for m in range(len(ws)):
                f0, f1 = round((t0 + s[m]) * FPS), round((t0 + s[m + 1]) * FPS)
                if f1 > f0: out.append({"rows": [" ".join(w[0] for w in r) for r in R], "text": " ".join(w[0] for w in ws), "key": m, "a": f0, "b": f1, "shot": k, "line": no})
            no += 1
    out.sort(key=lambda c: c["a"])
    for p, c in zip(out, out[1:]): p["b"] = min(p["b"], c["a"])
    return [c for c in out if c["b"] > c["a"]]
def show(C):
    g = {}
    for c in C: g.setdefault(c["line"], [c, c["a"], c["b"]])[2] = c["b"]
    for c, a, b in g.values(): print(f"{c['shot']} {a / 30:6.2f} {(b - a) / 30:4.2f}s {'SHORT ' if b - a < 18 else '      '}{' / '.join(c['rows'])}")
    D = [(b - a) / 30 for _, a, b in g.values()]; print(len(D), "captions, shortest %.2f" % min(D), "under 0.6 s:", sum(d < .6 for d in D))
def main(EP, inp, outp, AT, LEN, TITLE, TITLE_ON, TITLE_Y, full=False):
    C = cues(EP, AT, LEN); R = EP + "/_cues"; os.makedirs(R, exist_ok=True); env = {**os.environ, "PYTHONUTF8": "1"}; items, idx = [], {}
    for c in C:
        k = c["key"]; c["im"] = []
        for r in c["rows"]:
            n = len(r.split()); key = (r, k if 0 <= k < n else -1); k -= n
            if key not in idx: idx[key] = len(items); items.append({"text": r, "style": "karaoke", "key": key[1], "color": YEL, "case": "upper"})
            c["im"].append(idx[key])
    r = subprocess.run([sys.executable, SYS + "/scripts/render-caption.py", R, str(MAXW), str(SIZE)], input=json.dumps(items).encode(), capture_output=True, env=env)
    M = json.loads(r.stdout.decode().strip()); assert len(M) == len(items), r.stderr[-400:]; print("rows smaller than 62:", sorted({t["text"] for m, t in zip(M, items) if m["size"] < 62}))
    r = subprocess.run([sys.executable, SYS + "/scripts/make-title.py", TITLE, EP + "/title.png", "52"], capture_output=True, text=True, env=env); assert r.returncode == 0, r.stderr
    BH = 340; band = round(CY * 1920 - BH / 2); n = int(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=nb_frames", "-of", "csv=p=0", inp], capture_output=True, text=True).stdout.strip().strip(","))
    sys.path.insert(0, EP); import shots; KC = []; DY = {k: max(0, 2 * round((v - CY) * 960)) for k, v in getattr(shots, "CAPY", {}).items()}; BH += max([0, *DY.values()])          # shots.CAPY: lower a shot's captions when his chin is there
    for q, (s0, s1, tx) in enumerate(getattr(shots, "CARDS", [])):
        r = subprocess.run([sys.executable, SYS + "/scripts/make-title.py", tx, f"{EP}/card{q}.png", "56"], capture_output=True, text=True, env=env); assert r.returncode == 0, r.stderr; KC.append((f"{EP}/card{q}.png", AT[f"S{s0:02d}"] + .1, AT[f"S{s1:02d}"] + LEN[f"S{s1:02d}"] - .05))
    pic = {}; blank = Image.new("RGBA", (1080, BH), (0, 0, 0, 0)).tobytes()
    def band_of(j):
        if j not in pic:
            q = Image.new("RGBA", (1080, BH), (0, 0, 0, 0)); im_ = C[j]["im"]
            for v, ii in enumerate(im_):
                m = M[ii]; im = Image.open(m["file"]).convert("RGBA"); cy = 170 + DY.get(C[j]["shot"], 0) + (v - (len(im_) - 1) / 2) * ROW; q.alpha_composite(im, (max(0, (1080 - im.width) // 2), max(0, round(cy - m["cy"]))))
            pic.clear(); pic[j] = q.tobytes()
        return pic[j]
    who = [None] * (n + 1)
    for j, c in enumerate(C):
        for f in range(c["a"], min(n, c["b"])): who[f] = j
    fc = (f"[1:v]setpts=PTS-STARTPTS[c];[0:v][c]overlay=0:{band}:format=yuv420:shortest=0[v1];[v1][2:v]overlay=(W-w)/2:{TITLE_Y}-22:format=yuv420:enable='lt(t,{TITLE_ON})',format=yuv420p[t0]" + "".join(f";[t{q}][{q + 3}:v]overlay=(W-w)/2:{TITLE_Y}-22:format=yuv420:enable='between(t,{a:.3f},{b:.3f})'[t{q + 1}]" for q, (_, a, b) in enumerate(KC)) + f";[t{len(KC)}]format=yuv420p[v]")
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-i", inp, "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"1080x{BH}", "-r", str(FPS), "-i", "-", "-i", EP + "/title.png", *[z for k in KC for z in ("-i", k[0])], "-filter_complex", fc, "-map", "[v]", "-map", "0:a?", "-c:a", "copy", "-c:v", "libx264",
                          "-preset", "medium" if full else "superfast", "-crf", "14" if full else "18", "-color_range", "tv", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", outp], stdin=subprocess.PIPE)
    for f in range(n): p.stdin.write(blank if who[f] is None else band_of(who[f]))
    p.stdin.close(); assert p.wait() == 0; json.dump(C, open(EP + "/cues.json", "w"), indent=0); show(C)
