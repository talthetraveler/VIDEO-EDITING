"""Myron Gaines x the rabbi, V2 - the split-screen debate look Tal pointed at (2026-12-04):
@taliayoseph's Dfzp3JcqWK3 + Dghqs0VKheP (assets/references/pov-zoom-emoji-pops/).

  - full stacked split: guest half on top (1080x960), Myron's half below (1080x960), no band
  - hard cuts to ONE speaker full-screen on the big lines ("sometimes it zooms in"), a short whoosh on each
  - emoji pops: a star of David by the rabbi, a star and crescent by Myron, each with a pop sound
  - title card 0-3 s in HIS plain Montserrat look (white lines + gold last line), make-title.py
  - captions: condensed caps on the seam (Anton, white, dark outline), like both references
  - Social Accords logo top right + the 1 s outro (stamp-logo.py)
Myron's crops all start at x 300: the stream's chat (slurs) never crosses x 295 (LESSONS, 2026-12-04).

  python build2.py   -> out/V3_RAW.mp4, out/V3.mp4 (stamped), out/V3_preview.mp4
"""
import json, os, subprocess, sys, glob, math, hashlib
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "../../.."))
SRC = os.path.normpath(os.path.join(HERE, "../carousels/myron-gaines-ucla/src/fiu-16-28.mp4"))
WORDS = os.path.normpath(os.path.join(HERE, "../carousels/myron-gaines-ucla/src/fiu-words.json"))
SCRIPTS = os.path.join(ROOT, "system/scripts")
SFX = os.path.join(ROOT, "skills/tal-video-editor/assets/sfx")
ANTON = os.path.join(ROOT, "assets/brand/fonts/Anton-Regular.ttf")
EMOJI = "C:/Windows/Fonts/seguiemj.ttf"
OUT = os.path.join(HERE, "out"); os.makedirs(OUT, exist_ok=True)
TMP = os.path.join(HERE, "tmp2"); os.makedirs(TMP, exist_ok=True)
FF = "ffmpeg"

TITLE = "A Rabbi Invited Myron Gaines\nTo Shabbat\n*And This Happened...*"
TITLE_HOLD = 3.0
# V3 (Tal, 2026-12-04): "take out the Muslim and Jew emoji" / the title card "doesn't look so good there, take out that"
# / captions "similar to my style that we do" -> classic captions, no title, no pops
TITLE_ON, POPS_ON, CAPSTYLE = False, False, "classic"
BEATS = [
    (151.46, 168.50), (175.82, 186.88), (187.96, 214.50), (221.88, 228.88), (243.40, 250.80),
    (288.34, 297.60), (379.60, 391.95), (393.54, 398.52), (401.32, 409.88),
]
# words whisper places inside a beat that the audio check shows are not heard there (cut off at the out-point)
DROP = {228.84, 398.44}
FIX = {"Massad's": "Mossad's", "letting": "lighting", "Bye": "But", "-bye.": "why?"}   # "But why?": 2 of 3 transcribers
# one speaker full-screen (source seconds)
FULLS = [
    ("bot", 155.70, 157.50),   # "No, no, no, no, thank you. Bye-bye."
    ("bot", 165.60, 168.50),   # "...spinning dreidels."
    ("top", 193.70, 200.10),   # challah, wine, conversations, good laughs
    ("bot", 207.50, 209.80),   # Mossad joke, laughing
    ("top", 209.80, 212.30),   # "It's just me and my wife. It's my wife's cooking."
    ("bot", 246.95, 250.80),   # "deep amount of respect for anyone from Abrahamic religion"
    ("top", 295.75, 297.60),   # "Abraham, I would consider him the forefather."
    ("top", 382.50, 384.25),   # Republicans, Democrats
    ("bot", 401.32, 404.00),   # "No, I just probably wouldn't."
    ("top", 406.45, 408.45),   # "Well, the invitation's always open."
    ("bot", 408.45, 409.88),   # "I appreciate that, I appreciate that."
]
TOP = "952:846:968:64"        # guest half, under the stats bar -> 1080x960
BOT = "652:580:300:60"        # Myron, right of the chat -> 1080x960
FULL = {"top": "568:1010:1146:66", "bot": "500:889:300:40"}   # -> 1080x1920
CAP_Y = 960                   # caption centre: the seam


def run(cmd, **kw):
    r = subprocess.run(cmd, capture_output=True, **kw)
    if r.returncode:
        sys.stderr.write(" ".join(map(str, cmd))[:600] + "\n" + r.stderr.decode("utf-8", "replace")[-3000:])
        sys.exit(1)
    return r


def to_out(t_src):
    """source second -> output second (inside a beat)"""
    cum = 0.0
    for a, b in BEATS:
        if a - 1e-6 <= t_src <= b + 1e-6:
            return cum + t_src - a
        cum += b - a
    raise ValueError(t_src)


def beat(i, a, b):
    rng = [(w, max(s, a) - a, min(e, b) - a) for w, s, e in FULLS if s < b and e > a]
    key = hashlib.md5(json.dumps([a, b, rng, TOP, BOT, FULL]).encode()).hexdigest()[:8]
    out = os.path.join(TMP, f"beat_{i}_{key}.mp4")
    if os.path.exists(out) and os.path.getsize(out) > 0:
        return out
    d = b - a
    en = lambda w: "+".join(f"between(t,{s:.3f},{e:.3f})" for ww, s, e in rng if ww == w) or "0"
    fc = (f"[0:v]setpts=PTS-STARTPTS,split=4[a][b][c][d];"
          f"[a]crop={TOP},scale=1080:960:flags=lanczos,setsar=1[t];"
          f"[b]crop={BOT},scale=1080:960:flags=lanczos,setsar=1[m];[t][m]vstack[st];"
          f"[c]crop={FULL['top']},scale=1080:1920:flags=lanczos,setsar=1[ft];"
          f"[d]crop={FULL['bot']},scale=1080:1920:flags=lanczos,setsar=1[fb];"
          f"[st][ft]overlay=0:0:enable='{en('top')}'[s1];[s1][fb]overlay=0:0:enable='{en('bot')}',format=yuv420p[v];"
          f"[0:a]asetpts=PTS-STARTPTS,afade=t=in:d=0.04,afade=t=out:st={d - 0.08:.3f}:d=0.08,aresample=48000[au]")
    run([FF, "-v", "error", "-y", "-ss", f"{a:.3f}", "-t", f"{d:.3f}", "-i", SRC, "-filter_complex", fc,
         "-map", "[v]", "-map", "[au]", "-r", "30", "-c:v", "libx264", "-crf", "16", "-preset", "fast",
         "-c:a", "aac", "-b:a", "192k", "-ac", "2", out])
    return out


# ---------------------------------------------------------------- captions
def phrases(MAXC=26, MAXW=7):
    segs = json.load(open(WORDS, encoding="utf-8"))
    words = [w for s in segs for w in s["words"]]
    pieces, cum = [], 0.0
    for bi, (a, b) in enumerate(BEATS):
        ws = [dict(w=FIX.get(w["w"].strip(), w["w"].strip()), s=w["s"] - a + cum, e=min(w["e"], b) - a + cum)
              for w in words if a - 0.02 <= w["s"] < b - 0.01 and w["w"].strip() and round(w["s"], 2) not in DROP]
        clauses, cur = [], []
        for w in ws:
            if w["w"] == "-":
                if cur:
                    cur[-1] = dict(cur[-1], w=cur[-1]["w"].rstrip(",") + "...")
                    clauses.append(cur); cur = []
                continue
            if cur and w["s"] - cur[-1]["e"] > 0.55:
                clauses.append(cur); cur = []
            cur.append(w)
            if w["w"][-1] in ".?!" or (w["w"][-1] == "," and len(cur) >= 2):
                clauses.append(cur); cur = []
        if cur:
            clauses.append(cur)
        for cl in clauses:
            txt = " ".join(x["w"] for x in cl)
            n = max(math.ceil(len(txt) / MAXC), math.ceil(len(cl) / 4))
            if n <= 1 or len(cl) < 3:
                pieces.append(dict(words=cl, beat=bi)); continue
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
    dur = lambda p: p["words"][-1]["e"] - p["words"][0]["s"]
    changed = True
    while changed:
        changed = False
        for k, p in enumerate(pieces):
            if dur(p) >= 0.8:
                continue
            ends = lambda q: pieces[q]["words"][-1]["w"][-1] in ".?!"
            # join only inside one sentence; across a sentence end only if it would flash (< 0.4 s)
            ok = lambda q: (0 <= q < len(pieces) and pieces[q]["beat"] == p["beat"]
                            and len(pieces[q]["words"]) + len(p["words"]) <= MAXW + (4 if dur(p) < 0.4 else 0)
                            and (dur(p) < 0.4 or not ends(min(k, q))))
            nb = [q for q in ((k - 1, k + 1) if ends(k) else (k + 1, k - 1)) if ok(q)]   # a sentence's last piece joins backward
            if not nb:
                continue
            lo, hi = min(k, nb[0]), max(k, nb[0])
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
        res.append({"t0": round(max(0, s - 0.03), 3), "t1": round(e - 0.03, 3),
                    "text": (lambda t: t.upper() if CAPSTYLE == "anton" else t)(" ".join(w["w"] for w in p["words"])), "lang": "en"})
    return res


def cap_png(text, path, size=96, maxw=940):
    words = text.split()
    while True:
        f = ImageFont.truetype(ANTON, size)
        sp = f.getlength(" ")
        full = f.getlength(text)
        if full <= maxw * 0.8 or len(words) == 1:
            lines = [text]
        else:
            best = None
            for k in range(1, len(words)):
                m = max(f.getlength(" ".join(words[:k])), f.getlength(" ".join(words[k:])))
                if best is None or m < best[0]:
                    best = (m, k)
            lines = [" ".join(words[:best[1]]), " ".join(words[best[1]:])]
        if max(f.getlength(l) for l in lines) <= maxw or size <= 60:
            break
        size -= 4
    lh = int(size * 1.08); stroke = max(5, round(size * 0.075)); pad = 30
    Wd = int(max(f.getlength(l) for l in lines)) + 2 * pad; Ht = lh * len(lines) + 2 * pad
    txt = Image.new("RGBA", (Wd, Ht), (0, 0, 0, 0)); d = ImageDraw.Draw(txt)
    for i, l in enumerate(lines):
        d.text(((Wd - f.getlength(l)) / 2, pad + i * lh), l, font=f, fill=(255, 255, 255, 255),
               stroke_width=stroke, stroke_fill=(0, 0, 0, 255))
    sh = Image.new("RGBA", (Wd, Ht), (0, 0, 0, 0))
    sh.putalpha(txt.getchannel("A").point(lambda v: int(v * 0.6)))
    sh = sh.filter(ImageFilter.GaussianBlur(8))
    img = Image.new("RGBA", (Wd, Ht), (0, 0, 0, 0)); img.alpha_composite(sh, (0, 6)); img.alpha_composite(txt)
    img = img.crop(img.getbbox()); img.save(path)
    return img.size


# ---------------------------------------------------------------- emoji pop (frame sequence, fixed canvas)
def emoji_seq(ch, name, hold, size=190, C=320):
    d = os.path.join(TMP, f"emo_{name}"); os.makedirs(d, exist_ok=True)
    for f in glob.glob(d + "/*.png"):
        os.remove(f)
    f = ImageFont.truetype(EMOJI, 109)
    g = Image.new("RGBA", (220, 220), (0, 0, 0, 0))
    ImageDraw.Draw(g).text((110, 110), ch, font=f, embedded_color=True, anchor="mm")
    g = g.crop(g.getbbox())
    g = g.resize((size, int(size * g.height / g.width)), Image.LANCZOS)
    sh = Image.new("RGBA", g.size, (0, 0, 0, 0)); sh.putalpha(g.getchannel("A").point(lambda v: int(v * 0.5)))
    base = Image.new("RGBA", (g.width + 40, g.height + 40), (0, 0, 0, 0))
    base.alpha_composite(sh.filter(ImageFilter.GaussianBlur(6)), (20, 26)); base.alpha_composite(g, (20, 20))
    fps, n = 30, int((hold + 0.2) * 30)

    def scale(t):   # pop: 0 -> 1.18 (0.12 s) -> 0.96 (0.2 s) -> 1.0 (0.26 s); out over the last 0.15 s
        if t < 0.12: return 1.18 * (t / 0.12) ** 0.8
        if t < 0.20: return 1.18 - 0.22 * (t - 0.12) / 0.08
        if t < 0.26: return 0.96 + 0.04 * (t - 0.20) / 0.06
        end = hold + 0.2
        if t > end - 0.15: return max(0.01, (end - t) / 0.15)
        return 1.0
    for i in range(n):
        s = scale(i / fps)
        fr = Image.new("RGBA", (C, C), (0, 0, 0, 0))
        w, h = max(2, int(base.width * s)), max(2, int(base.height * s))
        fr.alpha_composite(base.resize((w, h), Image.LANCZOS), ((C - w) // 2, (C - h) // 2))
        fr.save(os.path.join(d, f"f{i:04d}.png"))
    return d, C, n / fps


def main():
    parts = [beat(i, a, b) for i, (a, b) in enumerate(BEATS)]
    lst = os.path.join(TMP, "list.txt")
    open(lst, "w").write("".join(f"file '{p.replace(os.sep, '/')}'\n" for p in parts))
    cat = os.path.join(TMP, "cat.mp4")
    run([FF, "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", cat])
    total = sum(b - a for a, b in BEATS)

    cues = phrases()
    json.dump(cues, open(os.path.join(HERE, "cues-v3.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    capdir = os.path.join(TMP, "caps"); os.makedirs(capdir, exist_ok=True)
    for f in glob.glob(capdir + "/*.png"):
        os.remove(f)
    caps = []
    if CAPSTYLE == "classic":     # his classic look: render-caption.py (Segoe UI Black, sentence case, soft shadow)
        r = run([sys.executable, os.path.join(SCRIPTS, "render-caption.py"), capdir, "940", "84"],
                input=json.dumps([{"text": c["text"], "style": "classic"} for c in cues]).encode())
        caps = [(p["file"], p["w"], p["h"]) for p in json.loads(r.stdout.decode())]
    else:
        for k, c in enumerate(cues):
            p = os.path.join(capdir, f"c{k:03d}.png"); w, h = cap_png(c["text"], p); caps.append((p, w, h))

    tpng = os.path.join(TMP, "title.png")
    run([sys.executable, os.path.join(SCRIPTS, "make-title.py"), TITLE, tpng, "62", "montserrat", "plain"])
    tw, th = Image.open(tpng).size
    ty = 560

    # emoji pops: (char, name, output start, hold, centre x, centre y)
    t_star = to_out(158.95)          # rabbi: "Wait, no, for real."
    t_moon = to_out(155.76) + 0.05   # Myron, full screen: "No, no, no, no"
    pops = [("\u2721\ufe0f", "star", t_star, 2.2, 850, 480), ("\u262a\ufe0f", "moon", t_moon, 1.6, 840, 760)]
    seqs = [(emoji_seq(ch, nm, hold), t0, x, y) for ch, nm, t0, hold, x, y in pops] if POPS_ON else []

    # whoosh on every cut to full screen, peak on the cut; pop on every emoji
    sfx = [("whoosh-short", to_out(s) - 0.22, -9.0) for w, s, e in FULLS if abs(to_out(s) - 0) > 0.01]
    sfx += [("pop", t0, -1.0) for (_, t0, _, _) in seqs]
    sfx = [(n, max(0.0, t), g) for n, t, g in sfx]

    args = [FF, "-v", "error", "-y", "-i", cat, "-i", tpng]
    for p, _, _ in caps:
        args += ["-i", p]
    base_em = len(args) // 2   # placeholder, recomputed below
    idx = 2 + len(caps)
    em_in = []
    for (d, C, dur), t0, x, y in seqs:
        args += ["-framerate", "30", "-i", os.path.join(d, "f%04d.png")]; em_in.append((idx, C, dur, t0, x, y)); idx += 1
    sfx_in = []
    for n, t, g in sfx:
        args += ["-i", os.path.join(SFX, n + ".mp3")]; sfx_in.append((idx, t, g)); idx += 1

    ch, last = [], "[0:v]"
    if TITLE_ON:
        ch.append(f"{last}[1:v]overlay=(W-w)/2:{ty}:enable='lt(t,{TITLE_HOLD})'[v1]"); last = "[v1]"
    for k, ((p, w, h), c) in enumerate(zip(caps, cues)):
        ch.append(f"{last}[{k + 2}:v]overlay=(W-w)/2:{CAP_Y - h // 2}:enable='between(t,{c['t0']},{c['t1']})'[c{k}]")
        last = f"[c{k}]"
    for j, (i, C, dur, t0, x, y) in enumerate(em_in):
        ch.append(f"[{i}:v]setpts=PTS+{t0:.3f}/TB,format=rgba[e{j}]")
        ch.append(f"{last}[e{j}]overlay={x - C // 2}:{y - C // 2}:eof_action=pass:enable='between(t,{t0:.3f},{t0 + dur:.3f})'[ev{j}]")
        last = f"[ev{j}]"
    ch.append(f"{last}format=yuv420p[vo]")
    amix = ["[0:a]loudnorm=I=-14:TP=-2:LRA=11,aresample=48000[dia]"]
    labs = ["[dia]"]
    for j, (i, t, g) in enumerate(sfx_in):
        ms = int(t * 1000)
        amix.append(f"[{i}:a]aresample=48000,aformat=channel_layouts=stereo,volume={g}dB,adelay={ms}|{ms}[s{j}]")
        labs.append(f"[s{j}]")
    amix.append(f"{''.join(labs)}amix=inputs={len(labs)}:duration=first:normalize=0,alimiter=limit=0.89[ao]")
    script = os.path.join(TMP, "fc.txt"); open(script, "w", encoding="utf-8").write(";\n".join(ch + amix))
    raw = os.path.join(OUT, "V3_RAW.mp4")
    run(args + ["-/filter_complex", script, "-map", "[vo]", "-map", "[ao]", "-t", f"{total:.3f}",
                "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-color_range", "tv", "-colorspace", "bt709",
                "-color_primaries", "bt709", "-color_trc", "bt709", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", raw])
    final = os.path.join(OUT, "V3.mp4")
    run([sys.executable, os.path.join(SCRIPTS, "stamp-logo.py"), raw, final, "--width", "170", "--y", "190"])
    prev = os.path.join(OUT, "V3_preview.mp4")
    run([FF, "-v", "error", "-y", "-i", final, "-vf", "scale=720:1280:flags=lanczos", "-c:v", "libx264", "-crf", "26",
         "-preset", "medium", "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", prev])
    print("cues", len(cues), "sfx", len(sfx), "pops", [(round(t0, 2)) for _, t0, _, _ in seqs], "->", prev)


if __name__ == "__main__":
    main()
