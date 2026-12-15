# PODCAST CLIP engine: a real person's own words, cut from a long interview, in the DiploAct look.
# Built 2026-11-23 from the 25-reel re-study (formats/podcast-clip.md section 0, LESSONS 250). Tal: "some videos will be
# similar to DiploAct ... no AI voice, just their actual voice from their podcast, with B-rolls and nice word effects,
# with the captions, how it taps, and VFX."
#
# Run inside a folder that holds clip.py:   PYTHONUTF8=1 python ../../ai-story-kit/podcast.py
# then:  npx --yes hyperframes@0.8.133 render -q draft -o draft.mp4   and   bash ../../ai-story-kit/blackcheck.sh draft.mp4
#
# clip.py:
#   SRC    = "A:/.../src.mp4"                      the long interview (16:9)
#   CROPS  = {"w": "crop=516:918:817:0"}           a 9:16 crop per camera angle: FULL-BLEED, never a window or a band
#   PIECES = [(a, b, "w"), (a, b, "w", 0.9), ...]  source seconds in story order; a 4th value adds that much silence after it
#   NAME   = (at_out_seconds, "DR. PHIL McGRAW", "THE REAL STORY")        the name tag, shown once
#   KEYS   = {"jew", "israel"}                     words that turn gold (one per caption at most)
#   OVER   = [(src_a, src_b, kind, args), ...]     cover the speaker's picture (source seconds; captions keep running unless kind hides them)
#        ("photo",  {"img": "raw/x.jpg", "tag": "ARCH OF TITUS, ROME", "pos": "50% 50%"})
#        ("still",  {"img": "raw/x.jpg", "pos": "50% 30%"})               a still with no tag (e.g. a frame of the source's own photo)
#        ("map",    {"label": "ISRAEL", "big": False})                       world map zooming in on Israel (NASA Blue Marble, public domain)
#        ("kinetic",{"head": "THE JEWISH PEOPLE SURVIVED", "items": [(src_t, "ROME", "raw/rome.jpg", "TAG"), ...]})
#        ("punch",  {"img": "raw/x.jpg" or None (over the live face), "words": [(src_t, "NOT"), ...], "tag": "..."})      the yellow punch block over a photo
#   FLASH  = (src_t_after, ["raw/a.jpg", ...])     a 4-frame flash montage in the silence after that source time, then a light leak
#   HEADLINE = "LINE ONE|LINE TWO"           optional: the premise held at the top for the whole clip (BJEA look)
#   HLDUR = 3.0                               optional (2026-12-16, Tal on will.i.am): show the headline only for the first N seconds
#   FIX    = [(about_out_s, "Pugrams,", "pogroms,")]   caption spelling fixes, read as English
#   MUSIC  = [(out_t, gain_db), ...]               music bed keyframes (sfx/music_lo.wav); [] = no bed
#   LEVEL  = True        2026-11-26 "the level" (assets/references/podcast-level-refs + podcast-edit-refs STUDY.md): an automatic
#                        zoom track on the speaker (every jump cut hidden by a framing change, a punch-in on a long word about
#                        every 1.8 s), the open zooms OUT 1.3 -> 1.0 over 6 frames with a boom, a big key word every ~1.6 s
#                        (was 3.5) blurring in over 2 frames, sized to ~41% of the frame width.
#   CAPTOP = 1290 / HLTOP = 200 / BIGGAP = 3.5 / KWDMAX = 220 / EXTRA_CSS = ".headl {...}"   (2026-12-15, optional) caption block top, headline top, seconds between
#                        big key words, biggest key-word size. Use with a "tall window" CROPS chain when the face fills the crop.
#        ("video",  {"src": "raw/x.mp4", "ss": 12.0, "pos": "50% 50%", "tag": "..."})   moving B-roll, full-bleed (cut from ss)
#        ("card",   {"key": "JUDAISM", "bg": "#DEDCDD"})     a paper card, the spoken words one at a time, the key word big
#        ("count",  {"to": 3500000, "suffix": "", "at": src_t, "label": "VIEWS"})   a number counting up on a dark card
import sys, os, re, json, subprocess, hashlib
sys.path.insert(0, os.getcwd())
import clip as C
KIT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(KIT, "../../tools"))
from mapgen import WORLD
from geomap import geo_zoom, GEO_CSS
GOLD = "#FACC27"
FPS = 30
# the flag of Israel, drawn (official proportions 160 x 220: stripes 25 from each edge, 25 wide; star from two triangles)
ISRAEL_FLAG = ('<svg viewBox="0 0 220 160" width="560" height="407"><rect width="220" height="160" fill="#fff"/>'
               '<rect y="15" width="220" height="25" fill="#0038b8"/><rect y="120" width="220" height="25" fill="#0038b8"/>'
               '<g fill="none" stroke="#0038b8" stroke-width="5.5"><polygon points="110,47.5 131.65,85 88.35,85"/>'
               '<polygon points="110,112.5 131.65,75 88.35,75"/></g></svg>')


def run(a):
    r = subprocess.run(a, capture_output=True, text=True)
    if r.returncode:
        raise SystemExit(r.stderr[-1500:])
    return r


def dur(p):
    return float(run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p]).stdout)


# ---- 1. the cut: every piece cropped full-bleed, joined, with a 10 ms fade at each join (no clicks) ----------------
P = [tuple(p) + ((0.0,) if len(p) == 3 else ()) for p in C.PIECES]
P = [(a, a + round((b - a) * FPS) / FPS, cr, round(g * FPS) / FPS) for a, b, cr, g in P]          # whole frames: 14 pieces rounding up drifted the cut 0.46 s from the overlay times (2026-11-23)
OFF, t = [], 0.0
for a, b, cr, gap in P:
    OFF.append(t)
    t += (b - a) + gap
CUT_DUR = round(t, 3)
FLASH = getattr(C, "FLASH", None)


def out_t(s):
    for (a, b, cr, gap), o in zip(P, OFF):
        if a - 0.02 <= s <= b + gap + 0.02:          # pieces are rounded to whole frames, so allow a frame either side
            return round(o + min(max(s, a), b + gap) - a, 3)
    raise SystemExit(f"source time {s} is not inside any piece")


sig = hashlib.md5(json.dumps([C.SRC, C.CROPS, P, "v2"]).encode()).hexdigest()[:10]
if not os.path.exists("cut.mp4") or open("cut.sig").read() != sig if os.path.exists("cut.sig") else True:
    # each piece is cut on its own first (one decoder at a time), then the small H.264 pieces are joined: a single ffmpeg with
    # 24 AV1 inputs sat at 0 bytes for 35 min under memory pressure (will.i.am v2, 2026-11-23)
    ins, fc, cat = [], [], ""
    for i, (a, b, cr, gap) in enumerate(P):
        d = b - a
        run(["ffmpeg", "-v", "error", "-y", "-ss", f"{a:.3f}", "-t", f"{d + 0.2:.3f}", "-i", C.SRC, "-filter_complex",
             f"[0:v]{C.CROPS[cr]},scale=1080:1920:flags=lanczos,setsar=1,fps={FPS},trim=duration={d:.4f},setpts=PTS-STARTPTS,tpad=stop_mode=clone:stop_duration={gap:.4f},format=yuv420p[v];"
             f"[0:a]aresample=48000,aformat=channel_layouts=mono,atrim=duration={d:.4f},asetpts=PTS-STARTPTS,afade=t=in:d=0.01,afade=t=out:st={max(0, d - 0.012):.4f}:d=0.012,apad=whole_dur={d + gap:.4f}[a]",
             "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-crf", "15", "-preset", "fast", "-c:a", "pcm_s16le", f"_p{i:02d}.mkv"])
        ins += ["-i", f"_p{i:02d}.mkv"]
        cat += f"[{i}:v][{i}:a]"
    fc.append(f"{cat}concat=n={len(P)}:v=1:a=1[v][a]")
    run(["ffmpeg", "-v", "error", "-y"] + ins + ["-filter_complex", ";".join(fc), "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-crf", "16", "-preset", "fast", "-c:a", "pcm_s16le", "-ar", "48000", "cut.mkv"])
    for i in range(len(P)):
        os.remove(f"_p{i:02d}.mkv")
    run(["ffmpeg", "-v", "error", "-y", "-i", "cut.mkv", "-an", "-c:v", "copy", "cut.mp4"])
    run(["ffmpeg", "-v", "error", "-y", "-i", "cut.mkv", "-vn", "-c:a", "pcm_s16le", "voice.wav"])
    os.remove("cut.mkv")
    open("cut.sig", "w").write(sig)
    got = dur("cut.mp4")
    if abs(got - CUT_DUR) > 0.05:
        raise SystemExit(f"cut.mp4 is {got:.3f}s but the pieces add to {CUT_DUR:.3f}s: overlays would drift")
    if os.path.exists("words.json"):
        os.remove("words.json")

# ---- 2. word timings, measured on the CUT audio itself (never mapped from the source transcript) ------------------
if not os.path.exists("words.json"):
    run(["ffmpeg", "-v", "error", "-y", "-i", "voice.wav", "-ac", "1", "-ar", "16000", "-b:a", "64k", "_w.mp3"])
    out = run(["curl", "-s", "https://api.groq.com/openai/v1/audio/transcriptions", "-H", f"Authorization: Bearer {os.environ['GROQ_API_KEY']}",
               "-F", "file=@_w.mp3", "-F", "model=whisper-large-v3", "-F", "language=en", "-F", "response_format=verbose_json", "-F", "timestamp_granularities[]=word"]).stdout
    os.remove("_w.mp3")
    W = [{"w": x["word"].strip(), "s": round(x["start"], 3), "e": round(x["end"], 3)} for x in json.loads(out)["words"]]
    json.dump(W, open("words.json", "w", encoding="utf-8"), indent=0)
W = json.load(open("words.json", encoding="utf-8"))
for t_, old, new in getattr(C, "FIX", []):          # FIX = [(about_out_seconds, "Pugrams,", "pogroms,")]: a spelling, read as English
    w_ = min((w for w in W if w["w"] == old), key=lambda w: abs(w["s"] - t_), default=None)
    if w_ is None or abs(w_["s"] - t_) > 3:
        raise SystemExit(f"FIX: no '{old}' near {t_}s")
    w_["w"] = new
for i, w in enumerate(W):          # Whisper lets a word swallow the pause after it: clamp it to the next word and to 1.0 s
    nxt = W[i + 1]["s"] if i + 1 < len(W) else CUT_DUR
    w["e"] = round(min(w["e"], nxt, w["s"] + 1.0), 3)

esc = lambda x: x.replace(chr(39), "&rsquo;")
LEVEL = getattr(C, "LEVEL", False)
# ---- 3. what covers the speaker ----------------------------------------------------------------------------------------
h, tl, sfx, hide, cov = [], [], [], [], []
os.makedirs("img", exist_ok=True)


def link(src):          # media must sit inside the project folder for the renderer
    dst = "img/" + os.path.basename(src)
    if os.path.exists(dst.rsplit(".", 1)[0] + ".jpg"):          # already linked (a .png is stored as .jpg): no need for the source (A: offline, 2026-11-26)
        return dst.rsplit(".", 1)[0] + ".jpg"
    if not os.path.exists(dst):
        run(["ffmpeg", "-v", "error", "-y", "-i", src, "-vf", "scale='min(2000,iw)':-2", "-q:v", "2", dst if dst.endswith(".jpg") else dst.rsplit(".", 1)[0] + ".jpg"])
    return dst if dst.endswith(".jpg") else dst.rsplit(".", 1)[0] + ".jpg"


def wash(t0, track=7):          # a 4-frame cream paper-burn wash at a picture change (DiploAct 2025: 3-5 frames)
    if not getattr(C, "WASH", False):          # OFF by default: Tal 2026-11-23 called it "a little flash" between shots (Dr. Phil 7-8 s)
        return
    n = len(h)
    h.append(f'      <div id="wa{n}" class="clip" data-start="{max(0, t0 - 0.03):.3f}" data-duration="0.17" data-track-index="{track}"><div class="solid washc" id="was{n}"></div></div>')
    tl.append(f'tl.fromTo("#was{n}", {{opacity:0.85}}, {{opacity:0, duration:0.15, ease:"power1.out"}}, {max(0, t0 - 0.03):.3f});')


def photo(i, a, b, img, pos="50% 50%", tag="", push=(1.0, 1.08), track=3):          # NB the halftone div shares the track: it is a sibling clip on the same time span
    h.append(f'      <img id="ph{i}" class="clip full" src="{img}" data-start="{a:.3f}" data-duration="{b - a:.3f}" data-track-index="{track}" style="object-position:{pos}" />')
    tl.append(f'tl.fromTo("#ph{i}", {{scale:{push[0]}}}, {{scale:{push[1]}, duration:{b - a:.3f}, ease:"none"}}, {a:.3f});')
    h.append(f'      <div id="ht{i}" class="clip" data-start="{a:.3f}" data-duration="{b - a:.3f}" data-track-index="{track}"><div class="halftone"></div></div>')          # house: faint 45-degree halftone on B-roll (Oasis)
    if tag:
        h.append(f'      <div id="pt{i}" class="clip" data-start="{a:.3f}" data-duration="{b - a:.3f}" data-track-index="{track + 1}"><div class="srctag">{tag}</div></div>')


LEAKS_AT, WHIPS_AT = [], []


def leak(t0, riser=True):          # house light leak (Oasis, 9 per film at act changes): white burn + orange/rainbow fringe from the top right, 0.36 s, peak on the cut
    n = len(LEAKS_AT)
    LEAKS_AT.append(t0)
    a_ = max(0, t0 - 0.18)
    h.append(f'      <div id="lk{n}" class="clip" data-start="{a_:.3f}" data-duration="0.40" data-track-index="18"><div class="leakh" id="lkh{n}"></div></div>')
    tl.append(f'tl.fromTo("#lkh{n}", {{opacity:0, xPercent:12}}, {{opacity:1, xPercent:0, duration:0.17, ease:"power2.in"}}, {a_:.3f}); tl.to("#lkh{n}", {{opacity:0, xPercent:-10, duration:0.2, ease:"power2.out"}}, {a_ + 0.18:.3f});')
    if riser and t0 > 1.3:
        sfx.append((t0 - 1.25, "riser", 0.3))          # a riser that ends dead on the leak
    sfx.append((t0 - 0.05, "whoosh", 0.4))


def whip(t0):          # house whip (Oasis, on location changes): 0.24 s directional smear across the cut + a whoosh
    n = len(WHIPS_AT)
    WHIPS_AT.append(t0)
    a_ = max(0, t0 - 0.12)
    h.append(f'      <div id="wp{n}" class="clip" data-start="{a_:.3f}" data-duration="0.24" data-track-index="17"><div class="whipx" id="wpx{n}"></div></div>')
    tl.append(f'tl.fromTo("#wpx{n}", {{opacity:0, xPercent:-40}}, {{opacity:1, xPercent:0, duration:0.12, ease:"power2.in"}}, {a_:.3f}); tl.to("#wpx{n}", {{opacity:0, xPercent:40, duration:0.12, ease:"power2.out"}}, {a_ + 0.12:.3f});')
    sfx.append((t0 - 0.1, "whoosh-short", 0.45))


MAPS = 0
for i, (sa, sb, kind, ar) in enumerate(getattr(C, "OVER", [])):
    a, b = out_t(sa), out_t(sb)
    b_spoken = b          # the words an overlay may pick (card) end HERE, even when its picture runs on through the pause
    # 2026-11-26 (Dr Phil C3 17.7 s / 29.6 s, Dalia A2 4.0 s): a piece's pause FREEZES its last source frame. An overlay that ends with
    # the piece used to stop before the pause, so the frozen frame (the show's own B-roll, or a face between two photos) flashed
    # for 3-5 frames. It now runs through the pause.
    for (pa_, pb_, _cr, gap_), o_ in zip(P, OFF):
        if gap_ and abs(sb - pb_) < 0.07:
            b = round(o_ + pb_ - pa_ + gap_, 3)
    cov.append((a, b))
    wash(a)
    wash(b)
    if kind == "photo" and b - a > 0.6 and not any(abs(a - x) < 0.5 for x in WHIPS_AT + LEAKS_AT):
        whip(a)
    if kind in ("geo", "kinetic", "sides") and not any(abs(a - x) < 0.5 for x in LEAKS_AT):
        leak(a)
    if kind in ("photo", "still"):
        photo(i, a, b, link(ar["img"]), ar.get("pos", "50% 50%"), ar.get("tag", ""))
    elif kind == "map":          # world map -> Israel: "couldn't have found it on a globe"
        from PIL import Image
        Image.MAX_IMAGE_PIXELS = None
        lon0, lon1, lat0, lat1 = -25.0, 95.0, -5.0, 62.0
        if not os.path.exists("img/_map.jpg"):
            w = Image.open(WORLD)
            Wd, Hd = w.size
            box = (int((lon0 + 180) / 360 * Wd), int((90 - lat1) / 180 * Hd), int((lon1 + 180) / 360 * Wd), int((90 - lat0) / 180 * Hd))
            w.crop(box).resize((2400, int(2400 * (box[3] - box[1]) / (box[2] - box[0]))), Image.LANCZOS).save("img/_map.jpg", quality=90)
        mw, mh = Image.open("img/_map.jpg").size
        px, py = (35.0 - lon0) / (lon1 - lon0) * mw, (lat1 - 31.4) / (lat1 - lat0) * mh          # Israel
        s0 = 1920 / mh * 1.02
        z = 3.6
        x0, y0 = 540 - px * s0, 960 - py * s0
        x1, y1 = 540 - px * s0 * z, 860 - py * s0 * z
        big = ar.get("big")
        lab = ar.get("label", "ISRAEL")
        h.append(f'''      <div id="mp{i}" class="clip" data-start="{a:.3f}" data-duration="{b - a:.3f}" data-track-index="3"><div class="solid" style="background:#06121f"></div>
        <img id="mpi{i}" src="img/_map.jpg" style="position:absolute;left:0;top:0;width:{mw}px;height:{mh}px;transform-origin:0 0;filter:saturate(.85) brightness(.8) contrast(1.1)" />
        <div class="mring" id="mr{i}" style="left:{540 - 70}px;top:{860 - 70}px"></div><div class="mlabel{" big" if big else ""}" id="ml{i}">{lab}</div></div>''')
        d = b - a
        tl.append(f'tl.fromTo("#mpi{i}", {{x:{x0:.0f}, y:{y0:.0f}, scale:{s0:.4f}}}, {{x:{x1:.0f}, y:{y1:.0f}, scale:{s0 * z:.4f}, duration:{d * 0.72:.3f}, ease:"power2.inOut"}}, {a:.3f});')
        tl.append(f'tl.fromTo("#mr{i}", {{scale:2.6, opacity:0}}, {{scale:1, opacity:1, duration:0.22, ease:"back.out(2)"}}, {a + d * 0.70:.3f});')
        tl.append(f'tl.fromTo("#ml{i}", {{scale:1.8, opacity:0}}, {{scale:1, opacity:1, duration:0.16, ease:"power4.out"}}, {a + d * 0.76:.3f});')
        sfx.append((a + 0.02, "swish", 0.35))
        sfx.append((a + d * 0.70, "marker", 0.5))
    elif kind == "kinetic":          # a fixed headline that builds word by word, then each item slams in over its own picture
        hide.append((a, b - 0.45))          # the last item hands back to the face: its next words caption again
        items = [(out_t(st), txt, img, tg) for st, txt, img, tg in ar["items"]]
        edges = [a] + [x[0] for x in items[1:]] + [b]
        for j, (st, txt, img, tg) in enumerate(items):
            photo(f"{i}_{j}", edges[j], edges[j + 1], link(img), "50% 40%", tg, (1.06, 1.0) if j % 2 else (1.0, 1.06))
            if j:
                wash(edges[j])
        hw = ar["head"].split()
        hs = [w for w in W if a - 0.05 <= w["s"] < items[0][0] - 0.02]          # the spoken words of the headline
        h.append(f'      <div id="kd{i}" class="clip" data-start="{a:.3f}" data-duration="{b - a:.3f}" data-track-index="5"><div class="solid" style="background:linear-gradient(180deg,rgba(0,0,0,.55),rgba(0,0,0,.15) 45%,rgba(0,0,0,.55))"></div>'
                 f'<div class="khead" id="kh{i}">' + " ".join(f'<span id="kw{i}_{q}" style="opacity:0">{x}</span>' for q, x in enumerate(hw)) + "</div>"
                 + "".join(f'<div class="kitem" id="ki{i}_{j}" style="opacity:0;font-size:{min(190, int(1550 / max(1, len(txt))))}px">{txt}</div>' for j, (st, txt, img, tg) in enumerate(items)) + "</div></div>")
        for q in range(len(hw)):
            ts = hs[q]["s"] if q < len(hs) else a + 0.1 + q * 0.18
            tl.append(f'tl.fromTo("#kw{i}_{q}", {{opacity:0, filter:"blur(12px)"}}, {{opacity:1, filter:"blur(0px)", duration:0.12}}, {ts:.3f});')
        for j, (st, txt, img, tg) in enumerate(items):
            tl.append(f'tl.fromTo("#ki{i}_{j}", {{opacity:0, filter:"blur(12px)"}}, {{opacity:1, filter:"blur(0px)", duration:0.12}}, {st:.3f});')
            if j + 1 < len(items):
                tl.append(f'tl.set("#ki{i}_{j}", {{opacity:0}}, {items[j + 1][0]:.3f});')
            sfx.append((st - 0.06, "whoosh-short", 0.3))          # house: a soft swoosh on each title word
            sfx.append((st, "thud", 0.25))
    elif kind == "punch":          # the yellow punch block (DiploAct R1/R2): words stack as they are said
        hide.append((a, b))
        if ar.get("img"):          # no img = the block sits over the speaker's own face
            photo(i, a, b, link(ar["img"]), ar.get("pos", "50% 40%"), ar.get("tag", ""))
        else:
            cov.pop()
        ws = [(out_t(st), x) for st, x in ar["words"]]
        h.append(f'      <div id="pd{i}" class="clip" data-start="{a:.3f}" data-duration="{b - a:.3f}" data-track-index="5"><div class="solid" style="background:rgba(0,0,0,.35)"></div><div class="punch">'
                 + "".join(f'<div id="pw{i}_{q}" class="pl{" pbig" if q == len(ws) - 1 else ""}" style="opacity:0;font-size:{min(250 if q == len(ws) - 1 else 158, int(1500 / max(1, len(re.sub(r"&[#a-z0-9]+;", "x", re.sub(r"<[^>]+>", "", x))))))}px">{x}</div>' for q, (st, x) in enumerate(ws)) + "</div></div>")
        for q, (st, x) in enumerate(ws):
            tl.append(f'tl.fromTo("#pw{i}_{q}", {{opacity:0, filter:"blur(12px)"}}, {{opacity:1, filter:"blur(0px)", duration:0.12}}, {st:.3f});')
            sfx.append((st - 0.06, "whoosh-short", 0.3))

    elif kind == "geo":          # a vector map that flies in and lights the place in gold (tools/geomap.py)
        _h, _t, _s = geo_zoom(f"gm{i}", a, b - a, ar, f"img/_geo{i}", track=3)
        h.append(_h); tl += _t; sfx += _s
        if ar.get("hidecaps"):
            hide.append((a, b))
    elif kind == "inset":          # "put a little picture" (Tal 2026-11-23): a framed photo pops in over a blurred backdrop
        bg = link(ar["bg"]) if ar.get("bg") else link(ar["img"])
        h.append(f'      <img id="ib{i}" class="clip full" src="{bg}" data-start="{a:.3f}" data-duration="{b - a:.3f}" data-track-index="3" style="object-position:{ar.get("bgpos", "50% 40%")};filter:blur(26px) brightness(.42) saturate(.8)" />')
        tl.append(f'tl.fromTo("#ib{i}", {{scale:1.18}}, {{scale:1.26, duration:{b - a:.3f}, ease:"none"}}, {a:.3f});')
        at = out_t(ar["at"]) if ar.get("at") else a + 0.05
        w_ = ar.get("w", 600)
        h.append(f'      <div id="iw{i}" class="clip" data-start="{a:.3f}" data-duration="{b - a:.3f}" data-track-index="4"><div class="polar" id="ip{i}" style="width:{w_}px;left:{540 - w_ / 2 - 22:.0f}px;top:{ar.get("top", 330)}px;opacity:0">'
                 f'<img src="{link(ar["img"])}" style="width:{w_}px;height:{int(w_ * ar.get("ratio", 1.25))}px;object-fit:cover;object-position:{ar.get("pos", "50% 30%")}" />'
                 + (f'<div class="ptag">{ar["cap"]}</div>' if ar.get("cap") else "") + "</div>"
                 + (f'<div class="srctag">{ar["tag"]}</div>' if ar.get("tag") else "") + "</div></div>")
        tl.append(f'tl.fromTo("#ip{i}", {{opacity:0, scale:0.4, rotation:-14, y:120}}, {{opacity:1, scale:1, rotation:-3, y:0, duration:0.32, ease:"back.out(1.8)"}}, {at:.3f});')
        tl.append(f'tl.to("#ip{i}", {{scale:1.05, rotation:-1.5, duration:{max(0.2, b - at - 0.35):.3f}, ease:"none"}}, {at + 0.33:.3f});')
        sfx += [(at - 0.12, "whoosh-short", 0.5), (at + 0.05, "pop", 0.45)]
    elif kind == "sides":          # "which side of history": hate and violence on the left, light and hope on the right (Tal 2026-11-23)
        (li, lt), (ri, rt) = ar["left"], ar["right"]
        tL, tR = out_t(ar["at_left"]), out_t(ar["at_right"])
        tS = out_t(ar["at_light"]) if ar.get("at_light") else None
        a = max(a, tL - 0.12)          # 2026-11-26: start when the left half slides in - before that the card was an empty black screen (Dr Phil V4 39.6 s)
        h.append(f'      <div id="sd{i}" class="clip" data-start="{a:.3f}" data-duration="{b - a:.3f}" data-track-index="3"><div class="solid" style="background:#07070a"></div>'
                 f'<div class="side sl" id="sl{i}"><img src="{link(li)}" style="object-position:{ar.get("lpos", "50% 50%")}" /><div class="stint sl2"></div><div class="slab" id="slt{i}">{lt}</div></div>'
                 f'<div class="side sr" id="sr{i}"><img src="{link(ri)}" style="object-position:{ar.get("rpos", "50% 50%")}" /><div class="stint sr2" id="srg{i}"></div><div class="slab gold" id="srt{i}">{rt}</div></div>'
                 f'<div class="sdiv" id="sdv{i}"></div></div>')
        tl.append(f'tl.fromTo("#sl{i}", {{xPercent:-100}}, {{xPercent:0, duration:0.28, ease:"power3.out"}}, {tL - 0.12:.3f});')
        tl.append(f'tl.fromTo("#sr{i}", {{xPercent:100}}, {{xPercent:0, duration:0.28, ease:"power3.out"}}, {tR - 0.12:.3f});')
        tl.append(f'tl.fromTo("#sdv{i}", {{scaleY:0}}, {{scaleY:1, duration:0.3, ease:"power2.out"}}, {tR + 0.1:.3f});')
        tl.append(f'tl.fromTo("#slt{i}", {{opacity:0, scale:1.6}}, {{opacity:1, scale:1, duration:0.14, ease:"power4.out"}}, {tL + 0.1:.3f});')
        tl.append(f'tl.fromTo("#srt{i}", {{opacity:0, scale:1.6}}, {{opacity:1, scale:1, duration:0.14, ease:"power4.out"}}, {tR + 0.1:.3f});')
        if tS:          # on the word that answers it, the light side wins: it brightens and the dark side sinks
            tl.append(f'tl.to("#sl{i}", {{filter:"brightness(.5) grayscale(1)", duration:0.4}}, {tS:.3f}); tl.to("#srg{i}", {{opacity:0.65, duration:0.4}}, {tS:.3f}); tl.to("#sr{i} img", {{scale:1.08, duration:{max(0.2, b - tS):.3f}, ease:"none"}}, {tS:.3f});')
            sfx.append((tS, "shimmer", 0.35))
        sfx += [(tL - 0.12, "whoosh-short", 0.45), (tR - 0.12, "whoosh-short", 0.45)]
        if ar.get("tagL") or ar.get("tagR"):
            h.append(f'      <div id="sdt{i}" class="clip" data-start="{a:.3f}" data-duration="{b - a:.3f}" data-track-index="4"><div class="srctag">{ar.get("tagL", "")}{" &middot; " if ar.get("tagL") and ar.get("tagR") else ""}{ar.get("tagR", "")}</div></div>')
    elif kind == "flag":          # "Israel is my home -> pop an Israel flag" (Tal 2026-11-23): over the live picture, the speaker stays visible
        cov.pop()
        at = out_t(ar["at"]) if ar.get("at") else a
        h.append(f'      <div id="fg{i}" class="clip" data-start="{a:.3f}" data-duration="{b - a:.3f}" data-track-index="5"><div class="flagw" id="fw{i}" style="top:{ar.get("top", 330)}px;opacity:0">{ISRAEL_FLAG}</div></div>')
        tl.append(f'tl.fromTo("#fw{i}", {{opacity:0, scale:0.2, rotation:-12}}, {{opacity:1, scale:1, rotation:-3, duration:0.3, ease:"back.out(2.4)"}}, {at:.3f});')
        tl.append(f'tl.to("#fw{i}", {{rotation:2, skewY:2, duration:0.6, ease:"sine.inOut", yoyo:true, repeat:{max(0, int((b - at - 0.3) / 0.6) - 1)}}}, {at + 0.3:.3f});')
        tl.append(f'tl.to("#fw{i}", {{opacity:0, scale:0.9, duration:0.15}}, {b - 0.15:.3f});')
        sfx += [(at - 0.1, "whoosh-short", 0.45), (at + 0.02, "pop", 0.55)]

    if kind == "video":          # moving B-roll (the level: ~70% of R1 is moving footage, not stills)
        vs = f"img/v{i}.mp4"
        if not os.path.exists(vs):
            run(["ffmpeg", "-v", "error", "-y", "-ss", str(ar.get("ss", 0)), "-t", f"{b - a + 0.3:.3f}", "-i", ar["src"], "-an", "-vf",
                 f"scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps={FPS},setsar=1", "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p", vs])
        h.append(f'      <video id="vb{i}" class="clip full" src="{vs}" data-start="{a:.3f}" data-duration="{b - a:.3f}" data-media-start="0" data-track-index="3" muted playsinline style="object-position:{ar.get("pos", "50% 50%")}"></video>')
        tl.append(f'tl.fromTo("#vb{i}", {{scale:1.0}}, {{scale:1.06, duration:{b - a:.3f}, ease:"none"}}, {a:.3f});')
        if ar.get("tag"):
            h.append(f'      <div id="vt{i}" class="clip" data-start="{a:.3f}" data-duration="{b - a:.3f}" data-track-index="4"><div class="srctag">{ar["tag"]}</div></div>')
        if b - a > 0.6 and not any(abs(a - x) < 0.5 for x in WHIPS_AT + LEAKS_AT):
            whip(a)
    elif kind == "card":          # the paper card (R1: #DEDCDD, one dark word at a time, the key word huge)
        hide.append((a, b))
        key = ar.get("key", "").upper()
        _cw = lambda w: re.sub(r"[^A-Za-z0-9]", "", w["w"])
        ws = [w for w in W if a - 0.03 <= w["s"] < b_spoken - 0.05 and (len(_cw(w)) >= 4 or _cw(w).upper() == key or _cw(w).isdigit())]          # content words only: "AT", "FOR", "BEEN" one at a time was dull (Dr Phil C2, 2026-11-26)
        parts = []
        for q, w in enumerate(ws):
            plain = re.sub(r"[^A-Za-z0-9]", "", w["w"])
            fs_ = min(330, int(1700 / max(1, len(plain)))) if plain.upper() == key else min(220, int(1500 / max(1, len(plain))))
            parts.append(f'<div class="cword" id="cw{i}_{q}" style="opacity:0;font-size:{fs_}px;color:{ar.get('fg', '#141414')}">{esc(re.sub(r"[,.;:!?]+$", "", w["w"]))}</div>')
        h.append(f'      <div id="cd{i}" class="clip" data-start="{a:.3f}" data-duration="{b - a:.3f}" data-track-index="5"><div class="solid" style="background:{ar.get("bg", "#DEDCDD")}"></div><div class="papern"></div>' + "".join(parts) + "</div>")
        for q, w in enumerate(ws):
            nx_ = ws[q + 1]["s"] if q + 1 < len(ws) else b
            dur_ = max(0.02, min(0.07, nx_ - w["s"] - 0.015))          # a fade that outlasted its word re-showed it under the next one (Dr Phil C2 "JUST" under "TODAY", 2026-11-26)
            t_in = a if q == 0 else w["s"]          # 2026-11-26 (Dalia A2 18.8 s): the card sat EMPTY until its first content word - now that word is up from frame one
            tl.append(f'tl.fromTo("#cw{i}_{q}", {{opacity:0, filter:"blur(10px)", scale:1.08}}, {{opacity:1, filter:"blur(0px)", scale:1, duration:{dur_:.3f}}}, {t_in:.3f});')
            if q + 1 < len(ws):
                tl.append(f'tl.set("#cw{i}_{q}", {{opacity:0}}, {ws[q + 1]["s"]:.3f});')
        sfx.append((a - 0.06, "whoosh-short", 0.35))
    elif kind == "count":          # a number counting up on a dark card (counters for numbers)
        hide.append((a, b))
        at = out_t(ar["at"]) if ar.get("at") else a + 0.05
        cd_ = min(1.1, max(0.4, b - at - 0.3))
        h.append(f'      <div id="ct{i}" class="clip" data-start="{a:.3f}" data-duration="{b - a:.3f}" data-track-index="5"><div class="solid" style="background:radial-gradient(90% 60% at 50% 45%,#2a2418,#0b0a08)"></div>'
                 f'<div class="cnum" id="cn{i}">0</div><div class="clab">{ar.get("label", "")}</div></div>')
        tl.append('(function(){var o={v:0};tl.to(o,{v:%s,duration:%.2f,ease:"power2.out",onUpdate:function(){document.getElementById("cn%s").textContent=Math.round(o.v).toLocaleString("en-US")+"%s";}},%.3f);})();' % (ar["to"], cd_, i, ar.get("suffix", ""), at))
        sfx += [(at, "riserfast", 0.35), (at + cd_, "impact2", 0.5)]

if FLASH:          # the DiploAct R4 hook: 4-frame flashes that preview the pictures still to come, then a light leak
    t0 = out_t(FLASH[0])
    for j, img in enumerate(FLASH[1]):
        img = link(img) if not img.startswith("img/") else img
        a = t0 + j * 4 / FPS
        h.append(f'      <img id="fl{j}" class="clip full" src="{img}" data-start="{a:.3f}" data-duration="{4 / FPS:.3f}" data-track-index="6" style="object-position:50% 40%;filter:contrast(1.15) saturate(.9)" />')
        sfx.append((a, "shutter", 0.25))
    lk = t0 + len(FLASH[1]) * 4 / FPS - 0.05
    h.append(f'      <div id="leak" class="clip" data-start="{lk:.3f}" data-duration="0.45" data-track-index="8"><div class="leakx" id="lkx"></div></div>')
    tl.append(f'tl.fromTo("#lkx", {{opacity:0, xPercent:-30}}, {{opacity:1, xPercent:0, duration:0.16, ease:"power2.in"}}, {lk:.3f}); tl.to("#lkx", {{opacity:0, xPercent:25, duration:0.26, ease:"power2.out"}}, {lk + 0.17:.3f});')
    sfx.append((lk - 0.25, "whoosh", 0.57))
    hide.append((t0, lk + 0.3))

# ---- 4. the speaker (full-bleed) + name tag + logo ----------------------------------------------------------------------
h.insert(0, f'      <video id="base" class="clip full" src="cut.mp4" data-start="0" data-duration="{CUT_DUR:.3f}" data-media-start="0" data-track-index="0" muted playsinline style="transform-origin:{getattr(C, "FACE", "50% 30%")}"></video>')
if LEVEL:          # the zoom track (podcast-edit-refs R3, 42K likes): every join gets a framing change; a punch-in on a long
    # word about every 1.8 s of plain A-roll (5 frames, eased); the open zooms OUT 1.30 -> 1.00 over 6 frames with a boom
    joins = [round(o, 3) for o in OFF[1:]]
    z = [(0.0, 1.0)]
    tl.append(f'tl.fromTo("#base", {{scale:1.30}}, {{scale:1.0, duration:{6 / FPS:.3f}, ease:"power2.out"}}, 0.0);')
    sfx += [(0.0, "boom", 0.55), (0.0, "whoosh-short", 0.4)]
    cur_ = 1.0
    for jn in joins:          # alternate the framing at each jump cut: a hard cut 1.00 <-> 1.12 hides the jump
        cur_ = round(1.0 + getattr(C, "ZOOM", 0.12), 3) if cur_ == 1.0 else 1.0          # ZOOM: smaller for an already-tight crop
        tl.append(f'tl.set("#base", {{scale:{cur_}}}, {jn:.3f});')
        z.append((jn, cur_))
    edges_ = [0.0] + joins + [CUT_DUR]
    covered_ = lambda t: any(x - 0.1 <= t <= y + 0.1 for x, y in cov)
    for e0, e1 in zip(edges_, edges_[1:]):
        base_ = next(v for t_, v in reversed(z) if t_ <= e0 + 0.001)
        tt = e0 + 1.6
        while tt < e1 - 1.0:
            w_ = next((w for w in W if tt <= w["s"] < e1 - 0.9 and len(re.sub(r"[^A-Za-z]", "", w["w"])) >= 5), None)
            if not w_:
                break
            if not covered_(w_["s"]):
                _zp = getattr(C, "ZOOM", 0.12) - 0.02
                tgt = round(base_ + _zp if base_ < 1.0 + _zp / 2 else base_ - _zp, 3)
                tl.append(f'tl.to("#base", {{scale:{tgt}, duration:{5 / FPS:.3f}, ease:"power2.out"}}, {w_["s"] - 0.03:.3f});')
                sfx.append((w_["s"] - 0.03, "tick", 0.18))
                base_ = tgt
            tt = w_["s"] + 1.8
OPEN = None if LEVEL else getattr(C, "OPEN", None)          # Tal 2026-11-23 (will.i.am): "start with him actually speaking and zoom in on him, with SFX, VFX"
if OPEN:          # OPEN = (zoom, until_out_seconds): a flash, a fast push into the face, held until a cut, where it drops back
    z_, until_ = OPEN
    tl.append(f'tl.fromTo("#base", {{scale:1.0}}, {{scale:{z_}, duration:0.38, ease:"power3.out"}}, 0.0); tl.set("#base", {{scale:1.0}}, {until_:.3f});')
    h.append(f'      <div id="ofl" class="clip" data-start="0" data-duration="0.3" data-track-index="8"><div class="solid" id="oflx" style="background:#fff"></div></div>')
    tl.append('tl.fromTo("#oflx", {opacity:0.9}, {opacity:0, duration:0.28, ease:"power2.out"}, 0.0);')
    sfx += [(0.0, "impact", 0.55), (0.02, "whoosh-short", 0.5)]
h.append(f'      <div id="shade" class="clip" data-start="0" data-duration="{CUT_DUR:.3f}" data-track-index="2"><div class="shade2"></div></div>')
na, nm, role = C.NAME
h.append(f'      <div id="nt" class="clip" data-start="{na:.3f}" data-duration="2.6" data-track-index="9"><div class="ntag" id="ntg"><i class="nsq"></i><b>{nm}</b><span>{role}</span></div></div>')
tl.append(f'tl.fromTo("#ntg", {{clipPath:"inset(0 100% 0 0)"}}, {{clipPath:"inset(0 0% 0 0)", duration:0.2, ease:"power2.out"}}, {na:.3f}); tl.to("#ntg", {{opacity:0, duration:0.15}}, {na + 2.42:.3f});')
HL = getattr(C, "HEADLINE", "")          # BJEA (will.i.am reference, 73K): the premise stays on screen the whole time, two lines, top
if HL:
    h.append(f'      <div id="hl" class="clip" data-start="0" data-duration="{min(CUT_DUR, getattr(C, 'HLDUR', 0) or CUT_DUR):.3f}" data-track-index="19"><div class="headl">' + "".join(f"<span>{x}</span>" for x in HL.split("|")) + "</div></div>")
    for ha, hb in hide:          # the premise steps aside while a title block is up (they share the top of the frame)
        tl.append(f'tl.set("#hl .headl", {{opacity:0}}, {max(0, ha - 0.05):.3f}); tl.set("#hl .headl", {{opacity:1}}, {hb:.3f});')
h.append(f'      <div id="logo" class="clip" data-start="0" data-duration="{CUT_DUR:.3f}" data-track-index="20"><div class="wordmark"><span class="w1">THE</span><span class="w2">SOCIAL</span><span class="w3">ACCORDS</span></div></div>')

# ---- 5. captions, the HOUSE look (Tal's own Oasis of Peace + Dr. Yahunda V3, measured 2026-11-23, ANALYSIS-house-style.md):
# a small white sentence-case phrase that cuts on in one frame, centred on the chest; a KEY word becomes one big white Anton word
# stacked under it (Yahunda: "I was a dedicated / GANGSTER"), cut on its own spoken word with a low hit. At most one big word per 3.5 s.
KEYS = {k.lower() for k in getattr(C, "KEYS", set())}
CAPDY = getattr(C, "CAPTOP", 1150) - 1150          # CAPTOP (2026-12-15): the caption block lower, below the chin, when the face sits low (nothing covers a face)
groups, cur = [], []
for i, w in enumerate(W):
    cur.append(w)
    end_ = w["w"][-1:] in ",.?!;:" or len(cur) == 4 or (i + 1 < len(W) and W[i + 1]["s"] - w["e"] > 0.35)
    end_ |= re.sub(r"[^a-z0-9']", "", w["w"].lower()) in KEYS          # a phrase ends ON its key word, so the big word reads last ("I was a dedicated / GANGSTER")
    if end_:
        groups.append(cur)
        cur = []
if cur:
    groups.append(cur)
caps, last_big = 0, -9.0
STOP = {"because", "about", "there", "their", "these", "those", "which", "where", "would", "could", "should", "never", "always", "really", "after", "before", "being", "other", "every", "something", "everything", "anything", "nothing", "people", "think", "going", "things", "thing", "today", "right", "maybe", "doing", "while", "still", "actually", "basically", "trying", "society", "happening", "literally", "something", "started", "decided", "joined", "years", "months", "point", "whole", "thought", "talking", "saying", "since", "until", "though"}
# 2026-11-26 Mosab V5: the auto picker put MUSLIM alone on screen out of "the chaos the Muslim Brotherhood ...". A people or a faith
# is never a big word on its own unless the clip asks for it in KEYS (where it was read in context); NOBIG adds more per clip.
GROUPS = {"muslim", "muslims", "islam", "islamic", "jewish", "christian", "christians", "christianity", "arabs", "arabic",
          "palestinian", "palestinians", "israelis", "egyptians", "iranians", "yemeni", "catholic", "zionist", "zionists"} - KEYS
GROUPS |= {k.lower() for k in getattr(C, "NOBIG", set())}
for g in groups:
    a = g[0]["s"]
    nxt = next((x[0]["s"] for x in groups if x[0]["s"] > a), CUT_DUR)
    b = min([nxt - 0.02, g[-1]["e"] + 0.3] + [ha - 0.02 for ha, hb in hide if ha > a])
    if any(ha - 0.05 <= a < hb for ha, hb in hide):
        continue
    kq = next((q for q, w in enumerate(g) if re.sub(r"[^a-z0-9']", "", w["w"].lower()) in KEYS), None)
    if kq is None and LEVEL:          # the level: a key word on (almost) every phrase - the longest content word
        def _ok(w):
            t_ = re.sub(r"[^a-z']", "", w["w"].lower())
            return len(t_) >= 5 and t_ not in STOP and t_ not in GROUPS and "'" not in t_ and not t_.endswith(("ly", "ing", "ed"))
        soon = any(re.sub(r"[^a-z0-9']", "", w["w"].lower()) in KEYS for w in W if g[-1]["s"] < w["s"] < g[-1]["s"] + 2.5)
        cand = [] if soon else [q for q, w in enumerate(g) if _ok(w)]
        kq = max(cand, key=lambda q: len(g[q]["w"])) if cand and len(g) > 1 else None
    if kq is not None and g[kq]["s"] - last_big < getattr(C, "BIGGAP", 1.6 if LEVEL else 3.5):          # BIGGAP (2026-12-15, Montana on Dr Phil: "text needs to be cleaned up"): fewer big words
        kq = None
    small = " ".join(esc(w["w"]) for q, w in enumerate(g) if q != kq)
    body = f'<div class="capd">{small}</div>' if small else ""
    if kq is not None:
        last_big = g[kq]["s"]
        bw = re.sub(r"&([A-Za-z]+);", lambda e: "&" + e.group(1).lower() + ";", re.sub(r"[,.;:!?]+$", "", g[kq]["w"]).upper())          # keep HTML entities lower-case (2026-11-24)
        fs = min(getattr(C, "KWDMAX", 300 if LEVEL else 230), int((1900 if LEVEL else 1650) / max(1, len(bw))))
        body += f'<div class="kwd" id="kb{caps}" style="font-size:{fs}px;top:{(1262 if small else 1170) + CAPDY}px;opacity:0">{esc(bw)}</div>'
        if LEVEL:          # in over 2 frames with a blur (R1: 1-3 frames), a soft swoosh on every other big word
            tl.append(f'tl.fromTo("#kb{caps}", {{opacity:0, filter:"blur(14px)", scale:1.12}}, {{opacity:1, filter:"blur(0px)", scale:1, duration:{2 / FPS:.3f}}}, {g[kq]["s"] - 0.02:.3f});')
            if caps % 2 == 0:
                sfx.append((g[kq]["s"] - 0.05, "whoosh-short", 0.22))
        else:
            tl.append(f'tl.set("#kb{caps}", {{opacity:1}}, {g[kq]["s"]:.3f});')
            sfx.append((g[kq]["s"], "thud", 0.3))
    h.append(f'      <div id="cp{caps}" class="clip" data-start="{a:.3f}" data-duration="{max(0.2, b - a):.3f}" data-track-index="10">{body}</div>')
    caps += 1

# ---- 6. sound: the real voice, a bed that follows the story, a few transitions ----------------------------------------
MUSIC = getattr(C, "MUSIC", [])
if MUSIC == "house":          # house levels (Oasis/Yahunda): ~12 dB under the voice in the hook, ~19 under in the story, SILENT for ~0.8 s
    # before each punch line and under the last line ("you can choose LOVE" plays dry). "-1" here is ~9 dB under the voice.
    hook_end = min(6.0, CUT_DUR / 6)
    dips = sorted(out_t(o[0]) for o in getattr(C, "OVER", []) if o[2] == "punch")
    last = W[-1]["s"] - 1.2 if W else CUT_DUR
    MUSIC = [(0, -4), (hook_end, -4), (hook_end + 0.6, -11)]
    for d_ in dips:
        if d_ - 1.0 > MUSIC[-1][0] + 0.2 and d_ < last:
            MUSIC += [(d_ - 1.0, -11), (d_ - 0.8, -60), (d_ + 0.05, -60), (d_ + 0.35, -11)]
    MUSIC += [(max(MUSIC[-1][0] + 0.1, last - 0.3), -11), (last, -60), (CUT_DUR, -60)]
ins = ["-i", "voice.wav"]
fc = ["[0]aformat=channel_layouts=stereo,loudnorm=I=-16:TP=-1.5:LRA=11[v]"]
mix = "[v]"
n = 1
if MUSIC:
    expr = f"{MUSIC[0][1]}"
    for (t0, g0), (t1, g1) in zip(MUSIC, MUSIC[1:]):
        expr = f"if(between(t,{t0},{t1}),{g0}+({g1}-{g0})*(t-{t0})/({t1}-{t0}+0.0001),{expr})"
    ins += ["-stream_loop", "-1", "-i", os.path.join(KIT, "../ai-story-dalia-ziada/v1/sfx/music_lo.wav")]
    fc.append(f"[1]atrim=0:{CUT_DUR},aformat=channel_layouts=stereo,volume='pow(10,({expr})/20)':eval=frame[m]")
    mix += "[m]"
    n += 1
SFXDIR = os.path.join(KIT, "../ai-story-dalia-ziada/v1/sfx")
for t_, name, g_ in sorted(sfx):
    ins += ["-i", os.path.join(SFXDIR, name + ".wav")]
    fc.append(f"[{n}]aformat=channel_layouts=stereo,volume={g_},adelay={int(max(0, t_) * 1000)}:all=1[s{n}]")
    mix += f"[s{n}]"
    n += 1
fc.append(f"{mix}amix=inputs={n}:normalize=0:duration=first,alimiter=limit=0.95[o]")
run(["ffmpeg", "-v", "error", "-y"] + ins + ["-filter_complex", ";".join(fc), "-map", "[o]", "-ar", "48000", "-t", f"{CUT_DUR:.3f}", "mix.wav"])
h.append(f'      <audio id="aud" data-start="0" data-duration="{CUT_DUR:.3f}" data-track-index="30" src="mix.wav"></audio>')

import shutil
os.makedirs("fonts", exist_ok=True)
_bf = os.path.join(KIT, "../../../assets/brand/fonts/BarlowCondensed-BlackItalic.ttf")          # the brand font (Social Accords)
for _f in ("BarlowCondensed-BlackItalic.ttf", "Anton-Regular.ttf"):          # Anton = the condensed title face of his own Oasis video
    if not os.path.exists("fonts/" + _f):
        shutil.copy(os.path.join(os.path.dirname(_bf), _f), "fonts/")
css = open(os.path.join(KIT, "base.css"), encoding="utf-8").read() + GEO_CSS + '''
      @font-face { font-family: "Anton"; src: url("fonts/Anton-Regular.ttf"); font-weight: 400; }
      @font-face { font-family: "Barlow Condensed"; src: url("fonts/BarlowCondensed-BlackItalic.ttf"); font-weight: 900; font-style: italic; }
      .full { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; object-fit: cover; }
      .shade2 { position: absolute; inset: 0; background: linear-gradient(180deg, rgba(0,0,0,.30) 0%, rgba(0,0,0,0) 16%, rgba(0,0,0,0) 50%, rgba(0,0,0,.35) 78%, rgba(0,0,0,.45) 100%); }
      .washc { background: radial-gradient(120% 90% at 50% 100%, #fff4dc 0%, #f1d9a8 45%, #d98a3a 100%); mix-blend-mode: screen; }
      .leakx { position: absolute; inset: -20%; background: radial-gradient(55% 70% at 40% 55%, #fffbe8 0%, #ffd35a 30%, #ff6a2a 62%, rgba(200,40,60,0) 85%); mix-blend-mode: screen; }
      .capd { position: absolute; left: 40px; top: 1150px; width: 1000px; text-align: center; font: 400 80px/1.05 "Helvetica Neue", Arial, sans-serif; color: #fff; text-shadow: 0 2px 6px rgba(0,0,0,.6), 0 3px 18px rgba(0,0,0,.45); }
      .kwd { position: absolute; left: 0; width: 1080px; text-align: center; font: 400 230px/0.9 "Anton", sans-serif; color: #fff; text-transform: uppercase; text-shadow: 0 4px 14px rgba(0,0,0,.6); white-space: nowrap; }
      .halftone { position: absolute; inset: -40%; background-image: radial-gradient(circle, rgba(0,0,0,.95) 30%, transparent 33%); background-size: 7px 7px; transform: rotate(45deg); mix-blend-mode: multiply; opacity: .13; }
      .leakh { position: absolute; inset: -10%; mix-blend-mode: screen; background: linear-gradient(225deg, rgba(255,255,255,1) 0%, rgba(255,248,225,.95) 18%, rgba(255,196,110,.85) 32%, rgba(255,110,60,.55) 46%, rgba(220,60,160,.28) 58%, rgba(80,120,255,.12) 68%, rgba(0,0,0,0) 80%); }
      .whipx { position: absolute; inset: 0; backdrop-filter: blur(22px); -webkit-backdrop-filter: blur(22px); background: linear-gradient(90deg, rgba(255,255,255,0), rgba(255,240,200,.35) 50%, rgba(255,255,255,0)); }
      .cw { display: inline-block; transform-origin: 50% 70%; }
      .cw.k { color: #FACC27; }
      .ntag { position: absolute; left: 110px; top: 1560px; background: #f4f1ea; padding: 22px 34px 20px 34px; display: flex; flex-direction: column; gap: 8px; box-shadow: 0 14px 40px rgba(0,0,0,.45); }
      .ntag .nsq { position: absolute; left: -14px; top: -14px; width: 34px; height: 34px; background: ''' + GOLD + '''; }
      .ntag b { font: 800 50px/1 "Montserrat", Arial, sans-serif; color: #111; letter-spacing: -0.01em; }
      .ntag span { font: 600 26px/1 "Inter", Arial, sans-serif; letter-spacing: .12em; color: #666; }
      .srctag { position: absolute; left: 40px; bottom: 130px; font: 600 20px/1 "Inter", sans-serif; letter-spacing: .12em; color: #fff; text-shadow: 0 2px 6px rgba(0,0,0,.9); opacity: .85; }
      .khead { position: absolute; left: 150px; width: 880px; top: 360px; text-align: left; font: 400 74px/1.0 "Anton", "Montserrat", sans-serif; letter-spacing: 0.01em; color: #fff; text-shadow: 4px 4px 0 #D2AE6E, 0 8px 24px rgba(0,0,0,.5); padding: 0; }
      .khead span { display: inline-block; margin: 0 8px; }
      .kitem { position: absolute; left: 150px; width: 930px; top: 560px; text-align: left; font: 400 128px/1.0 "Anton", "Montserrat", sans-serif; letter-spacing: 0.005em; color: #fff; text-shadow: 6px 6px 0 #D2AE6E, 0 10px 30px rgba(0,0,0,.45); white-space: nowrap; }
      .punch { position: absolute; left: 150px; width: 900px; top: 360px; display: flex; flex-direction: column; align-items: flex-start; }
      .punch .pl { font: 400 118px/1.0 "Anton", "Montserrat", sans-serif; letter-spacing: 0.005em; color: #fff; text-transform: uppercase; text-shadow: 6px 6px 0 #D2AE6E, 0 10px 30px rgba(0,0,0,.45); transform-origin: 0 50%; margin-bottom: 14px; }
      .punch .pbig { font-size: 250px; margin-top: 18px; }
      .mring { position: absolute; width: 140px; height: 140px; border-radius: 50%; border: 8px solid ''' + GOLD + '''; box-shadow: 0 0 30px rgba(250,204,39,.6); }
      .mlabel { position: absolute; left: 0; width: 1080px; top: 1010px; text-align: center; font: 900 64px/1 "Montserrat", Arial, sans-serif; letter-spacing: .3em; color: #fff; text-shadow: 0 4px 18px rgba(0,0,0,.8); }
      .headl { position: absolute; left: 0; width: 1080px; top: 250px; display: flex; flex-direction: column; align-items: center; gap: 10px; }
      .headl span { font: 900 46px/1 "Montserrat", Arial, sans-serif; letter-spacing: .01em; color: #0b0b0d; background: #fff; padding: 10px 18px 8px; text-transform: uppercase; }
      .headl span:nth-child(2) { background: #FACC27; }
      .polar { position: absolute; background: #f6f2ea; padding: 22px 22px 70px 22px; box-shadow: 0 24px 60px rgba(0,0,0,.6); transform-origin: 50% 60%; }
      .polar img { display: block; }
      .ptag { position: absolute; left: 0; right: 0; bottom: 16px; text-align: center; font: italic 900 40px/1 "Barlow Condensed", sans-serif; color: #222; letter-spacing: .04em; text-transform: uppercase; }
      .side { position: absolute; top: 0; width: 540px; height: 1920px; overflow: hidden; }
      .side img { position: absolute; left: 0; top: 0; width: 540px; height: 1920px; object-fit: cover; }
      .sl { left: 0; } .sr { left: 540px; }
      .sl img { filter: grayscale(.7) contrast(1.1) brightness(.85); }
      .stint { position: absolute; inset: 0; }
      .sl2 { background: linear-gradient(180deg, rgba(140,0,0,.28), rgba(0,0,0,.3)); }
      .sr2 { background: radial-gradient(70% 50% at 50% 45%, rgba(255,220,120,.55), rgba(255,180,60,0) 70%); mix-blend-mode: screen; opacity: .25; }
      .slab { position: absolute; left: 0; width: 540px; top: 300px; text-align: center; font: 400 92px/1.0 "Anton", "Montserrat", sans-serif; color: #fff; text-transform: uppercase; -webkit-text-stroke: 6px rgba(0,0,0,.8); paint-order: stroke fill; text-shadow: 0 6px 20px rgba(0,0,0,.6); }
      .slab.gold { color: #FACC27; }
      .sdiv { position: absolute; left: 536px; top: 0; width: 8px; height: 1920px; background: #FACC27; box-shadow: 0 0 30px rgba(250,204,39,.8); transform-origin: 50% 0; }
      .flagw { position: absolute; left: 260px; width: 560px; filter: drop-shadow(0 18px 40px rgba(0,0,0,.6)); transform-origin: 50% 50%; }
      .flagw svg { display: block; border-radius: 6px; }
      .mlabel.big { font-size: 150px; letter-spacing: .08em; top: 980px; }
      .papern { position: absolute; inset: 0; background-image: radial-gradient(rgba(0,0,0,.05) 1px, transparent 1px); background-size: 5px 5px; }
      .cword { position: absolute; left: 0; width: 1080px; top: 50%; transform: translateY(-50%); text-align: center; font: 400 120px/1 "Anton", sans-serif; color: #141414; text-transform: uppercase; white-space: nowrap; }
      .cnum { position: absolute; left: 0; width: 1080px; top: 760px; text-align: center; font: 400 210px/1 "Anton", sans-serif; color: #FACC27; text-shadow: 0 8px 30px rgba(0,0,0,.6); }
      .clab { position: absolute; left: 0; width: 1080px; top: 1010px; text-align: center; font: 800 58px/1 "Montserrat", Arial, sans-serif; letter-spacing: .25em; color: #fff; }
'''
if getattr(C, "CAPTOP", None):
    css += f"      .capd {{ top: {C.CAPTOP}px; }}\n"
if getattr(C, "HLTOP", None):          # HLTOP: the premise headline higher/lower than 250 px
    css += f"      .headl {{ top: {C.HLTOP}px; }}\n"
css += getattr(C, "EXTRA_CSS", "")          # EXTRA_CSS (2026-12-15): per-clip CSS overrides, e.g. a headline moved off the speaker's head
html = f'''<!doctype html>
<html lang="en" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.14.2/dist/gsap.min.js"></script>
    <style>{css}</style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{CUT_DUR}" data-width="1080" data-height="1920">
{chr(10).join(h)}
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      const tl = gsap.timeline({{ paused: true }});
      {chr(10).join("      " + x for x in tl).strip()}
      tl.to({{}}, {{ duration: 0.01 }}, {CUT_DUR - 0.01});
      window.__timelines["main"] = tl;
      tl.seek(0);
    </script>
  </body>
</html>
'''
open("index.html", "w", encoding="utf-8", newline="").write(html)
covered = sum(b - a for a, b in cov)
print(f"{CUT_DUR:.2f}s, {len(P)} pieces, {len(W)} words, {caps} captions, {len(getattr(C, 'OVER', []))} overlays covering {covered:.1f}s ({covered / CUT_DUR:.0%}), {len(sfx)} sfx")
for (a, b, cr, gap), o in zip(P, OFF):
    print(f"  out {o:6.2f}-{o + b - a:6.2f}  src {a:7.2f}-{b:7.2f} {cr}" + (f" +{gap}s" if gap else ""))
