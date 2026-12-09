#!/usr/bin/env python3
"""Save a Child's Heart / Dr. Ami Cohen - cut-out host story (the @sherisesinabundance look, formats/cutout-host-story.md).

Writes A:/_work/cutout-sach/hf/index.html (HyperFrames). Every time below is SOURCE time in her take (IMG_3031.mov);
pauses longer than GAP are cut out (jump cuts, like hers) and src() maps a source time onto the output timeline.
Prep (once): aroll_cut.mp4 (her video + DPDFNet-cleaned voice) and host_cut.webm (her cut-out) are trimmed with the same
SEGMENTS by `python build.py --trim`.

  python build.py --trim      cut aroll_cut.mp4 + host_cut.webm from aroll_v.mp4 / host.webm / voice_clean.wav
  python build.py             write index.html
  python build.py --safe      same + Instagram safe-zone guide (stills only)
"""
import json, os, subprocess, sys

HF = "A:/_work/cutout-sach/hf"
WORK = "A:/_work/cutout-sach"
TR = "C:/Users/taldo/Downloads/videos to edit/system/projects/_frameio/cache/transcripts/local-5963e3c22cae8976.json"
SAFE = "--safe" in sys.argv
W = [dict(w, word=w["word"].strip()) for w in json.load(open(TR, encoding="utf-8"))["words"]]
FIX = {"Amin": "Ami", "Amie": "Ami", "trade": "treat"}

# ---------------------------------------------------------------- segments: speech runs, pauses > GAP cut out
GAP, PRE, POST = 0.42, 0.12, 0.30
runs, cur = [], [W[0]]
for a, b in zip(W, W[1:]):
    if b["start"] - a["end"] > GAP:
        runs.append(cur); cur = [b]
    else:
        cur.append(b)
runs.append(cur)
SEG = []
for i, r in enumerate(runs):
    s = max(0.0, r[0]["start"] - PRE)
    e = r[-1]["end"] + POST
    if i + 1 < len(runs):
        e = min(e, runs[i + 1][0]["start"] - PRE)
    SEG.append((round(s * 30) / 30, round(e * 30) / 30))     # whole frames, so video, cut-out and voice stay locked
merged = [SEG[0]]
for s_, e_ in SEG[1:]:
    if s_ - merged[-1][1] < 0.1:          # a join with nothing cut out is only a jump in framing: one segment
        merged[-1] = (merged[-1][0], e_)
    else:
        merged.append((s_, e_))
SEG = merged
OUT0, acc = [], 0.0
for s, e in SEG:
    OUT0.append(acc); acc += e - s
DUR = acc


def src(t):
    """source time -> output time (a time inside a cut pause lands on the next segment's first frame)"""
    for (s, e), o in zip(SEG, OUT0):
        if t < s:
            return o
        if t <= e:
            return o + (t - s)
    return DUR


def trim():
    n = len(SEG)
    fr = [(round(s * 30), round(e * 30)) for s, e in SEG]
    v = "".join(f"[0:v]trim=start_frame={a}:end_frame={b},setpts=PTS-STARTPTS[v{i}];" for i, (a, b) in enumerate(fr))         + "".join(f"[v{i}]" for i in range(n)) + f"concat=n={n}:v=1:a=0[v]"
    a = "".join(f"[1:a]atrim=start_sample={a * 1600}:end_sample={b * 1600},asetpts=PTS-STARTPTS,afade=t=in:d=0.012,"
                f"afade=t=out:st={(b - a) / 30 - 0.012:.4f}:d=0.012[a{i}];" for i, (a, b) in enumerate(fr))         + "".join(f"[a{i}]" for i in range(n)) + f"concat=n={n}:v=0:a=1[ac]"
    os.makedirs(f"{HF}/assets", exist_ok=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{WORK}/aroll_v.mp4", "-i", f"{WORK}/voice_clean.wav",
                    "-filter_complex", f"{v};{a};[ac]loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000[a]",
                    "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-crf", "17", "-preset", "veryfast",
                    "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", f"{HF}/assets/aroll_cut.mp4"], check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-c:v", "libvpx-vp9", "-i", f"{WORK}/host.webm", "-filter_complex", v, "-map", "[v]",
                    "-c:v", "libvpx-vp9", "-pix_fmt", "yuva420p", "-b:v", "0", "-crf", "28", "-row-mt", "1",
                    "-deadline", "realtime", "-cpu-used", "8", "-an", f"{HF}/assets/host_cut.webm"], check=True)
    for f in ("aroll_cut.mp4", "host_cut.webm"):
        n = subprocess.run(["ffprobe", "-v", "error", "-count_frames", "-select_streams", "v:0", "-show_entries",
                            "stream=nb_read_frames", "-of", "csv=p=0", f"{HF}/assets/{f}"], capture_output=True, text=True).stdout.strip()
        print(f, n, "frames")
    print(f"expected {round(DUR * 30)} frames ({DUR:.2f}s)")


if "--trim" in sys.argv:
    trim(); sys.exit()

# ---------------------------------------------------------------- the edit, beat by beat (source times)
SCENES = [  # (src start, kind, source, options)   each runs until the next scene
    (0.00,  "own",   None, {}),
    (5.20,  "video", "broll/kind_nurse.mp4", {"ms": 0.0}),
    (8.43,  "video", "broll/kind_doctor.mp4", {"ms": 0.0}),
    (11.00, "video", "broll/kind_hug.mp4", {"ms": 0.0}),
    (14.38, "page",  None, {}),
    (17.72, "full",  "img/ami_kids.jpg", {"kb": (1.0, 1.12), "y": "20%"}),
    (20.87, "img",   "img/Flag_of_Israel.png", {"kb": (1.15, 1.3), "dim": .15}),
    (23.44, "video", "broll/kind_wave.mp4", {"ms": 0.0}),
    (26.76, "video", "broll/sach_hands.mp4", {"ms": 0.0}),
    (30.00, "blue",  None, {}),
    (34.96, "fullv", "broll/pal_mom.mp4", {"ms": 0.3}),
    (39.11, "fullv", "broll/sach_kids.mp4", {"ms": 0.0}),
    (43.30, "full",  "img/ami_mother.jpg", {"kb": (1.05, 1.18), "x": "70%", "bw_until": 46.23}),
    (48.22, "fullv", "broll/surgery.mp4", {"ms": 0.0}),
    (50.61, "fullv", "broll/training.mp4", {"ms": 0.0}),
    (53.56, "img",   "img/Flag_of_Ethiopia.png", {"kb": (1.15, 1.32), "dim": .1}),
    (63.14, "video", "broll/sach_heart.mp4", {"ms": 0.0}),
    (68.80, "own",   None, {}),
]
CARDS = [  # (src in, src out, video/img, left, top, width, label)  - photo/video card on the top half, host in front
    (8.43, 11.00, "broll/ap_ami.mp4", 90, 250, 900, "Dr. Ami Cohen, 1990s  ·  AP"),
    (11.00, 13.95, "broll/ap_icu.mp4", 90, 250, 900, "Wolfson Medical Center  ·  AP"),
    (20.87, 23.44, "broll/ap_plane.mp4", 90, 250, 900, "AP"),
    (23.44, 26.70, "broll/ap_ami_kids.mp4", 90, 250, 900, "AP"),
    (30.00, 34.90, "broll/map_counter.mp4", 40, 300, 1000, "Save a Child's Heart"),
]
MAP_MS = 7.5            # map counter clip: 9,000 lands ~2.6 s after the scene starts, on "9,000"
ARTICLE = (14.38, 17.70)  # white page + the SACH "How it began" text, highlighter on the 1995 sentence
# Hook geometry measured on her reels (DfMrqjyALy_ 0.6-3.6 s, 10 fps): head-and-shoulder cut-outs peek from BEHIND the
# host's head at her head height (their heads ~0.17 W), the first rises from below behind her shoulder (0.3 s), the next
# slides in from the frame edge, a globe (~0.6 W) rises behind them 0.3 s later, and the subject rises on top of the
# globe on the mirrored line. All stay until the cut. Host is framed to face ~0.30 W, eyes ~0.31 H (FRAME below).
STICKERS = [  # (src in, src out, image, css position, from, width, behind_head, z)
    (1.06, 2.60, "img/tate.png",       "left:-70px;top:300px",  "rise",  440, True, 30, "out"),
    (1.41, 2.60, "img/clavicular.png", "left:770px;top:260px",  "right", 470, True, 30, "out"),
    (1.81, 2.60, "img/myron.png",      "left:770px;top:70px",   "right", 330, True, 28, "out"),
    (3.60, 5.20, "img/ami_kids_card.png", "left:40px;top:300px", "pop",  420, False, 61),
    (3.84, 5.20, "img/ami2.png",       "left:640px;top:560px",  "pop",   400, False, 62),
    (5.94, 8.43, "img/ami-solo.png",   "left:-30px;top:960px", "bottom", 380, False),
    (17.08, 17.70, "img/Flag_of_Ethiopia.png", "left:700px;top:180px", "pop", 300, False),
    # no Palestinian flag (Tal 2026-12-01: "don't use a Palestinian flag, take that out")
    (36.88, 39.11, "img/Flag_of_Ethiopia.png",  "left:180px;top:1060px", "pop", 220, False),
    (37.55, 39.11, "img/Flag_of_Nigeria.png",   "left:430px;top:1060px", "pop", 220, False),
    (38.45, 39.11, "img/Flag_of_Iraq.png",      "left:680px;top:1060px", "pop", 220, False),
]
NAME = (5.94, 8.43, "Dr. Ami Cohen")
PILL = (3.54, 5.20, "when kindness goes viral")
GOLD = [  # (first word src start, n words)
    (1.06, 2), (9.44, 4), (14.76, 1), (19.61, 2), (25.52, 2), (28.79, 3), (32.37, 2), (45.33, 1),
    (47.12, 5), (51.11, 2), (61.37, 3), (67.39, 2), (69.19, 3)]
LEAKS = [5.20, 26.76, 46.23, 53.56]
# measured on the rendered audio (whisperx on the final, 2026-11-29): "2001" is said 0.48 s after the take's word time
CAP_SHIFT = {"In": 0.36, "1995": 0.22}   # re-measure on the render before adding any: segment changes move these (2026-11-29)

# ---------------------------------------------------------------- music on the beat (Tal: "make the music on point")
BEATS = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "music_beats.json")))
MUSIC_VOL, SNAP = 0.06, 0.17
EVENTS = sorted(set([src(sc[0]) for sc in SCENES[1:]] + [src(st[0]) for st in STICKERS] + [src(t) for t in LEAKS]
                    + [src(c[0]) for c in CARDS] + [src(ARTICLE[0])]))
best = None
for k in range(1601, 4001):          # in-points 16.01-40.00 s: the track's full section starts at 16 s
    m = k / 100
    bo = [b - m for b in BEATS if m <= b <= m + DUR + 1]
    err = sum(min(min(abs(e - x) for x in bo), SNAP) for e in EVENTS)
    if best is None or err < best[0]:
        best = (err, m)
MUSIC_IN = best[1]
BOUT = [b - MUSIC_IN for b in BEATS if MUSIC_IN <= b <= MUSIC_IN + DUR + 1]


def snap(t):
    x = min(BOUT, key=lambda b: abs(b - t))
    return x if abs(x - t) <= SNAP else t


ON = sum(abs(snap(e) - min(BOUT, key=lambda b: abs(b - e))) < 1e-6 for e in EVENTS)
print(f"music in-point {MUSIC_IN:.2f}s: {ON}/{len(EVENTS)} picture changes on a beat")

# ---------------------------------------------------------------- captions: 1-3 words, gold words on their own line
def fixw(w):
    core = w.rstrip(",.?!")
    if core == "Dr":
        return "Dr."
    return FIX.get(core, core) + ("?" if w.endswith("?") else "")
ends = lambda w: w[-1:] in ",.?!" and w != "Dr."
gold_idx = {}
for t, n in GOLD:
    i = min(range(len(W)), key=lambda k: abs(W[k]["start"] - t))
    for k in range(i, i + n):
        gold_idx[k] = i
pill_words = set(k for k, w in enumerate(W) if PILL[0] - .01 <= w["start"] < PILL[1])
phrases, cur = [], []
for k, w in enumerate(W):
    if k in pill_words:
        continue
    g = k in gold_idx
    if cur and (g != cur[-1][1] or (g and gold_idx[k] != gold_idx[cur[-1][0]]) or (not g and len(cur) >= 3)
                or ends(W[cur[-1][0]]["word"]) or W[k]["start"] - W[cur[-1][0]]["end"] > GAP):
        phrases.append(cur); cur = []
    cur.append((k, g))
if cur:
    phrases.append(cur)
CAPS = []
for p in phrases:
    ks = [k for k, _ in p]
    txt = " ".join(fixw(W[k]["word"]) for k in ks)
    CAPS.append({"g": p[0][1], "a": src(W[ks[0]]["start"]) - .04 + CAP_SHIFT.get(txt, 0), "text": txt})
for i, c in enumerate(CAPS):
    nxt = CAPS[i + 1]["a"] if i + 1 < len(CAPS) else DUR
    last = [p for p in phrases][i][-1][0]
    c["b"] = min(nxt, src(W[last]["end"]) + 0.6)
    if c["g"] and i > 0 and not CAPS[i - 1]["g"] and CAPS[i - 1]["b"] >= c["a"] - .05:
        CAPS[i - 1]["b"] = c["b"]           # the white line above stays while its gold words show under it
        CAPS[i - 1]["above"] = True

# ---------------------------------------------------------------- HTML
html, tw, sfx = [], [], []
def T(x): return f"{x:.3f}"
# Sounds: whoosh-short / pop / sparkle / click-soft (.mp3, Pixabay Content License: use inside videos allowed).
# Levels set to hers: hits 5-9 dB under the voice (2026-11-30: my .32 whoosh drowned "train doctors").
def whoosh(t, v=.22): sfx.append(("whoosh-short", t, v))
def pop(t, v=.38): sfx.append(("pop", t, v))
def sparkle(t, v=.14): sfx.append(("sparkle", t, v))
def click(t, v=.5): sfx.append(("click-soft", t, v))

starts = [s[0] for s in SCENES] + [W[-1]["end"] + 5]
for i, (s0, kind, f, o) in enumerate(SCENES):
    a, b = snap(src(s0)) if i else 0.0, (DUR if i + 1 == len(SCENES) else min(DUR, snap(src(starts[i + 1]))))
    if b - a < .02:
        continue
    sid = f"sc{i}"
    full = kind in ("full", "fullv")
    z = 50 if full else 1
    if kind == "own":
        html.append(f'<video id="{sid}" class="bgv framed" src="assets/aroll_cut.mp4" muted playsinline data-start="{T(a)}" '
                    f'data-media-start="{T(a)}" data-duration="{T(b - a)}" data-track-index="1" style="z-index:{z}"></video>')
    elif kind in ("video", "fullv"):
        html.append(f'<video id="{sid}" class="bgv" src="assets/{f}" muted playsinline data-start="{T(a)}" '
                    f'data-media-start="{o.get("ms", 0)}" data-duration="{T(b - a)}" data-track-index="2" style="z-index:{z}"></video>')
    elif kind in ("img", "full"):
        pos = f'object-position:{o.get("x", "50%")} {o.get("y", "50%")}'
        html.append(f'<div id="{sid}" class="clip bg" data-start="{T(a)}" data-duration="{T(b - a)}" data-track-index="2" '
                    f'style="z-index:{z}"><img id="{sid}i" src="assets/{f}" style="{pos}"/>'
                    + (f'<div class="dim" style="opacity:{o["dim"]}"></div>' if o.get("dim") else "") + '</div>')
        k0, k1 = o.get("kb", (1.05, 1.15))
        tw.append(f"tl.fromTo('#{sid}i',{{scale:{k0}}},{{scale:{k1},duration:{T(b - a)},ease:'none',immediateRender:false}},{T(a)});")
        if o.get("bw_until"):
            c = src(o["bw_until"])
            tw.append(f"tl.set('#{sid}i',{{filter:'grayscale(1) contrast(1.05)'}},{T(a)});")
            tw.append(f"tl.fromTo('#{sid}i',{{filter:'grayscale(1) contrast(1.05)'}},{{filter:'grayscale(0) contrast(1)',duration:.9,ease:'power1.inOut',immediateRender:false}},{T(c)});")
    elif kind == "page":
        html.append(f'<div id="{sid}" class="clip page" data-start="{T(a)}" data-duration="{T(b - a)}" data-track-index="2"></div>')
    elif kind == "blue":
        html.append(f'<div id="{sid}" class="clip blue" data-start="{T(a)}" data-duration="{T(b - a)}" data-track-index="2"></div>')
    if i:
        whoosh(a - .05)
        tw.append(f"tl.fromTo('#{sid}',{{scale:1.12,filter:'blur(12px)'}},{{scale:1,filter:'blur(0px)',duration:.3,ease:'power3.out',immediateRender:false}},{T(a)});")
        tw.append(f"tl.set('#{sid}',{{filter:'none'}},{T(a + .31)});")

# article: the white page and the real text, a yellow highlighter sweeps the 1995 sentence
a, b = snap(src(ARTICLE[0])), snap(src(ARTICLE[1]))
html.append(f'<div id="art" class="clip page" data-start="{T(a)}" data-duration="{T(b - a)}" data-track-index="3" style="z-index:2">'
            f'<div id="artc" class="artcard"><img src="assets/img/article_began.png"/>'
            f'<div id="hl1" class="hl" style="left:24px;top:500px;width:820px;height:44px"></div>'
            f'<div id="hl2" class="hl" style="left:24px;top:546px;width:470px;height:44px"></div>'
            f'<div class="src">saveachildsheart.org</div></div></div>')
tw += [f"tl.fromTo('#artc',{{y:120,autoAlpha:0}},{{y:0,autoAlpha:1,duration:.35,ease:'back.out(1.4)',immediateRender:false}},{T(a)});",
       f"tl.fromTo('#artc',{{x:0}},{{x:-40,duration:{T(b - a)},ease:'none',immediateRender:false}},{T(a)});",
       f"gsap.set(['#hl1','#hl2'],{{scaleX:0}});",
       f"tl.to('#hl1',{{scaleX:1,duration:.45,ease:'power2.out'}},{T(src(14.76))});",
       f"tl.to('#hl2',{{scaleX:1,duration:.35,ease:'power2.out'}},{T(src(16.47))});"]
whoosh(a - .05)
click(src(14.76) - .02)

for j, (s0, s1, f, left, top, wid, label) in enumerate(CARDS):
    a, b = snap(src(s0)), snap(src(s1))
    ms = MAP_MS if "map_counter" in f else 0
    html.append(f'<div id="cd{j}" class="cardw" '
                f'style="left:{left}px;top:{top}px;width:{wid}px"><div id="cd{j}in" class="card">'
                f'<video id="cv{j}" src="assets/{f}" muted playsinline data-start="{T(a)}" data-media-start="{ms}" '
                f'data-duration="{T(b - a)}" data-track-index="5"></video></div>'
                + (f'<div class="tag">{label}</div>' if label else "") + '</div>')
    tw += [f"gsap.set('#cd{j}',{{autoAlpha:0}});", f"tl.set('#cd{j}',{{autoAlpha:1}},{T(a)});", f"tl.set('#cd{j}',{{autoAlpha:0}},{T(b)});"]
    tw += [f"tl.fromTo('#cd{j}in',{{y:90,scale:.92,autoAlpha:0}},{{y:0,scale:1,autoAlpha:1,duration:.38,ease:'back.out(1.5)',immediateRender:false}},{T(a)});",
           f"tl.fromTo('#cd{j}in',{{x:0}},{{x:-24,duration:{T(b - a)},ease:'none',immediateRender:false}},{T(a)});"]
    whoosh(a - .04, .16)

FROM = {"left": "x:-520", "right": "x:560", "top": "y:-420", "bottom": "y:700", "pop": "scale:0", "rise": "y:420"}
for j, (s0, s1, f, pos, frm, wid, behind, *zz) in enumerate(STICKERS):
    ex = len(zz) > 1 and zz[1] == "out"
    a, b = snap(src(s0)) - .02, snap(src(s1))
    html.append(f'<div id="st{j}" class="clip st" data-start="{T(a)}" data-duration="{T(b - a)}" data-track-index="6" '
                f'style="{pos};width:{wid}px;z-index:{zz[0] if zz else (30 if behind else 60)}"><img id="st{j}i" src="assets/{f}"/></div>')
    ease = "back.out(2.2)" if frm == "pop" else "back.out(1.3)"
    tw += [f"tl.fromTo('#st{j}i',{{{FROM[frm]},autoAlpha:{0 if frm == 'pop' else 1}}},{{x:0,y:0,scale:1,autoAlpha:1,duration:{.3 if frm == 'pop' else .38},ease:'{ease}',immediateRender:false}},{T(a)});",
           f"tl.to('#st{j}i',{{y:-14,duration:{T(max(.1, b - a - .62))},ease:'sine.inOut'}},{T(a + .4)});"]
    if ex:
        tw.append(f"tl.to('#st{j}i',{{y:520,autoAlpha:0,duration:.22,ease:'power2.in'}},{T(b - .22)});")
    (pop if frm == "pop" else whoosh)(a - .03)
    if frm == "pop":
        html.append(f'<div id="bu{j}" class="clip burst" data-start="{T(a)}" data-duration=".45" data-track-index="6" '
                    f'style="{pos};width:{wid}px;height:{wid}px;z-index:{(zz[0] if zz else 60) - 1}"></div>')
        tw.append(f"tl.fromTo('#bu{j}',{{scale:.2,opacity:.9}},{{scale:1.5,opacity:0,duration:.42,ease:'power2.out',immediateRender:false}},{T(a)});")
    if "ami2" in f:
        sparkle(a - .05)
        for q, (dx, dy, sz) in enumerate([(-30, 40, 64), (wid - 40, 10, 46), (wid - 90, wid * .9, 38)]):
            html.append(f'<div id="sp{j}_{q}" class="clip spark" data-start="{T(a + .08 * q)}" data-duration="{T(b - a - .08 * q)}" '
                        f'data-track-index="6" style="{pos};margin-left:{dx}px;margin-top:{dy}px;font-size:{sz}px">&#10022;</div>')
            tw += [f"tl.fromTo('#sp{j}_{q}',{{scale:0,rotation:-40}},{{scale:1,rotation:0,duration:.3,ease:'back.out(2.6)',immediateRender:false}},{T(a + .08 * q)});",
                   f"tl.to('#sp{j}_{q}',{{scale:.65,duration:.45,yoyo:true,repeat:1,ease:'sine.inOut'}},{T(a + .4 + .08 * q)});"]

# name sticker: torn white paper strip, grey sans, centre-right at ~0.60 H
a, b = src(NAME[0]), src(NAME[1])
html.append(f'<div id="nm" class="clip nmw" data-start="{T(a)}" data-duration="{T(b - a)}" data-track-index="7">'
            f'<div id="nmi" class="paper">{NAME[2]}</div></div>')
tw.append(f"tl.fromTo('#nmi',{{scale:.6,autoAlpha:0,rotation:-8}},{{scale:1,autoAlpha:1,rotation:-3,duration:.32,ease:'back.out(2)',immediateRender:false}},{T(a + .1)});")
pop(a + .08, .3)

# the one white pill line
a, b = src(PILL[0]), src(PILL[1])
html.append(f'<div id="pl" class="clip capw" data-start="{T(a)}" data-duration="{T(b - a)}" data-track-index="8">'
            f'<div id="pli" class="pill">{PILL[2]}</div></div>')
tw.append(f"tl.fromTo('#pli',{{scale:.7,autoAlpha:0}},{{scale:1,autoAlpha:1,duration:.22,ease:'back.out(2.4)',immediateRender:false}},{T(a)});")
pop(a - .02, .3)

for j, c in enumerate(CAPS):
    if c["b"] - c["a"] < .05:
        continue
    cls = "gold" if c["g"] else ("cap above" if c.get("above") else "cap")
    html.append(f'<div id="c{j}" class="clip capw" data-start="{T(c["a"])}" data-duration="{T(c["b"] - c["a"])}" data-track-index="9">'
                f'<div id="c{j}i" class="{cls}">{c["text"]}</div></div>')
    if c["g"]:
        tw.append(f"tl.fromTo('#c{j}i',{{y:16,autoAlpha:0}},{{y:0,autoAlpha:1,duration:.2,ease:'power2.out',immediateRender:false}},{T(c['a'])});")
        tw.append(f"tl.fromTo('#c{j}i',{{backgroundPosition:'130% 0'}},{{backgroundPosition:'-30% 0',duration:.7,ease:'power1.inOut',immediateRender:false}},{T(c['a'] + .15)});")

for j, t in enumerate(LEAKS):
    a = snap(src(t)) - .12
    html.append(f'<div id="lk{j}" class="clip leak" data-start="{T(a)}" data-duration=".42" data-track-index="10"></div>')
    tw += [f"tl.fromTo('#lk{j}',{{opacity:0,x:-200}},{{opacity:.95,x:0,duration:.14,ease:'power1.out',immediateRender:false}},{T(a)});",
           f"tl.to('#lk{j}',{{opacity:0,x:200,duration:.24,ease:'power1.in'}},{T(a + .16)});"]

SFX_LEN = {"whoosh-short": .57, "pop": .72, "sparkle": 1.8, "click-soft": .37}
# music bed: hers sits 16-18 dB under the voice. Voice is -16 LUFS, the track measures -7.8 LUFS -> -25 dB = 0.056
# MUSIC_IN / MUSIC_VOL are chosen above (music on the beat)
# FRAME: punch in on her so the face is ~0.30 W with the eyes at ~0.31 H (hers), per segment, never below scale 1
FACES = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "faces.json")))
LOWER = [(8.43, 17.70), (20.87, 26.70), (30.00, 34.90)]     # source spans where the host sits on the lower half
lows = [(snap(src(a)), snap(src(b))) for a, b in LOWER]
marks = sorted(set([snap(src(sc[0])) for sc in SCENES[1:]] + [x for ab in lows for x in ab] + [0.0]))
marks = [m for m in marks if m < DUR - .05]
first = True
for mi, t0 in enumerate(marks):
    t1 = marks[mi + 1] if mi + 1 < len(marks) else DUR
    ov = [(min(t1, f["out"] + f["dur"]) - max(t0, f["out"]), f) for f in FACES if f.get("w")]
    ov = [(d, f) for d, f in ov if d > 0]
    tot = sum(d for d, _ in ov)
    fc = {k: sum(d * f[k] for d, f in ov) / tot for k in ("cx", "w", "eyeY")}
    low = any(a - 1e-6 <= t0 < b - 1e-6 for a, b in lows)
    if low:        # face stays its own size, eyes moved to 0.60 H, body runs off the bottom (no scale, no side shift)
        sc, tx, ty = 1.0, 0.0, 0.60 * 1920 - fc["eyeY"] * 1920
    else:
        sc = max(1.0, min(1.7, 0.30 / fc["w"]))
        tx = min(0.0, max(1080 * (1 - sc), 540 - sc * fc["cx"] * 1080))
        ty = min(0.0, max(1920 * (1 - sc), 0.31 * 1920 - sc * fc["eyeY"] * 1920))
    if first:
        tw.append(f"gsap.set('.framed',{{x:{tx:.1f},y:{ty:.1f},scale:{sc:.3f}}});"); first = False
    tw.append(f"tl.set('.framed',{{x:{tx:.1f},y:{ty:.1f},scale:{sc:.3f}}},{T(max(.001, t0))});")
lanes, aud = [], []
for k, (n, t, v) in enumerate(sorted(sfx, key=lambda x: x[1])):
    t = max(0, t)
    lane = next((i for i, e in enumerate(lanes) if e <= t), None)
    if lane is None:
        lanes.append(0); lane = len(lanes) - 1
    lanes[lane] = t + SFX_LEN[n]
    aud.append(f'<audio id="sfx{k}" src="assets/sfx/{n}.mp3" data-start="{T(t)}" data-duration="{SFX_LEN[n]}" '
               f'data-track-index="{20 + lane}" data-volume="{v}"></audio>')

CSS = """
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden;background:#000}
#root{position:relative;width:1080px;height:1920px;overflow:hidden;background:#000}
.bgv{position:absolute;inset:0;width:1080px;height:1920px;object-fit:cover}
.framed{transform-origin:0 0}
.bg{position:absolute;inset:0;overflow:hidden}
.bg img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;transform-origin:50% 45%}
.bg .dim{position:absolute;inset:0;background:#000}
.page{position:absolute;inset:0;background:#f7f5f1}
.blue{position:absolute;inset:0;background:linear-gradient(180deg,#1f4a8a,#16386c)}
#hostw{position:absolute;inset:0;z-index:40;pointer-events:none}
#host{position:absolute;inset:0;width:1080px;height:1920px;object-fit:cover}
.artcard{position:absolute;left:70px;top:240px;width:900px;background:#fff;border-radius:6px;overflow:hidden;
  box-shadow:0 24px 60px rgba(0,0,0,.18)}
.artcard img{display:block;width:900px}
.hl{position:absolute;background:rgba(237,212,0,.62);mix-blend-mode:multiply;transform-origin:0 50%}
.src{position:absolute;right:18px;bottom:12px;font:600 26px Inter;color:#8a8a8a}
.cardw{position:absolute;z-index:45}
.card{border-radius:22px;overflow:hidden;background:#111;border:6px solid #fff;box-shadow:0 30px 70px rgba(0,0,0,.45)}
.card video{display:block;width:100%}
.tag{margin:14px 0 0 6px;display:inline-block;padding:6px 14px;border-radius:8px;background:rgba(0,0,0,.55);color:#fff;font:600 24px Inter}
.st{position:absolute}
.st img{display:block;width:100%;filter:drop-shadow(0 14px 30px rgba(0,0,0,.45))}
.nmw{position:absolute;left:0;top:0;width:1080px;height:1920px;z-index:61}
.paper{position:absolute;left:430px;top:1100px;padding:22px 46px 26px;background:#fbfbf8;color:#6b6b6b;font:500 56px Inter;
  clip-path:polygon(0 8%,4% 0,9% 7%,15% 1%,22% 6%,30% 0,38% 5%,46% 1%,55% 7%,63% 0,72% 6%,80% 1%,88% 7%,95% 2%,100% 9%,99% 30%,100% 55%,
  98% 78%,100% 94%,93% 100%,86% 94%,78% 100%,70% 95%,61% 100%,52% 94%,43% 100%,34% 95%,25% 100%,17% 94%,9% 100%,2% 95%,0 80%,1% 55%,0 30%);
  filter:drop-shadow(0 8px 18px rgba(0,0,0,.3));white-space:nowrap}
.capw{position:absolute;left:0;top:0;width:1080px;height:1920px;z-index:80;pointer-events:none}
.cap,.gold,.pill{position:absolute;left:60px;right:60px;text-align:center}
.cap{top:1388px;color:#fff;font:800 56px 'Inter Tight';letter-spacing:-.5px;text-shadow:0 3px 14px rgba(0,0,0,.65),0 1px 3px rgba(0,0,0,.6)}
.cap.above{top:1352px}
.gold{top:1416px;font:italic 400 92px 'DM Serif Display';line-height:1;color:#e4eb47;
  background:linear-gradient(105deg,#edd400 0%,#eef25a 38%,#fffbe0 50%,#eef25a 62%,#edd400 100%);background-size:250% 100%;background-position:-30% 0;-webkit-background-clip:text;background-clip:text;-webkit-text-fill-color:transparent;
  filter:drop-shadow(0 0 16px rgba(237,212,0,.55)) drop-shadow(0 2px 3px rgba(0,0,0,.95)) drop-shadow(0 4px 14px rgba(0,0,0,.7))}
.pill{left:50%;top:1376px;right:auto;transform-origin:50% 50%;margin-left:-330px;width:660px;padding:16px 0 18px;border-radius:999px;background:#fff;
  color:#111;font:800 52px 'Inter Tight';letter-spacing:-.5px;box-shadow:0 10px 30px rgba(0,0,0,.35)}
.burst{position:absolute;border-radius:50%;background:radial-gradient(circle,rgba(255,255,255,.95) 0%,rgba(255,245,200,.55) 35%,rgba(255,255,255,0) 68%);pointer-events:none}
.spark{position:absolute;z-index:63;color:#ffe066;line-height:1;text-shadow:0 0 18px rgba(255,224,102,.8)}
.leak{position:absolute;inset:-200px;z-index:90;mix-blend-mode:screen;
  background:radial-gradient(60% 45% at 30% 40%,rgba(255,170,40,.95),rgba(255,90,20,.55) 45%,rgba(255,60,0,0) 75%)}
"""

SAFE_GUIDE = ('<div style="position:absolute;inset:0;z-index:999;pointer-events:none">'
              '<div style="position:absolute;left:0;right:0;top:0;height:220px;background:rgba(255,0,0,.28)"></div>'
              '<div style="position:absolute;left:0;right:0;top:1470px;bottom:0;background:rgba(255,0,0,.28)"></div></div>')
nl = "\n"
page = f"""<!doctype html>
<html lang="en" data-resolution="portrait">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=1080, height=1920" />
<link rel="stylesheet" href="assets/fonts/fonts.css" />
<script src="https://cdn.jsdelivr.net/npm/gsap@3.14.2/dist/gsap.min.js"></script>
<style>{CSS}</style>
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{T(DUR)}" data-width="1080" data-height="1920" data-fps="30">
<audio id="voice" src="assets/aroll_cut.mp4" data-start="0" data-media-start="0" data-duration="{T(DUR)}" data-track-index="0" data-volume="1"></audio>
{nl.join(aud)}
<audio id="music" src="assets/music.mp3" data-start="0" data-media-start="{MUSIC_IN}" data-duration="{T(DUR)}" data-track-index="19" data-volume="{MUSIC_VOL}"></audio>
{nl.join(html)}
<div id="hostw" class="framed"><video id="host" src="assets/host_clean.webm" muted playsinline data-start="0" data-media-start="0" data-duration="{T(DUR)}" data-track-index="3"></video></div>
{SAFE_GUIDE if SAFE else ''}
</div>
<script>
const tl = gsap.timeline({{ paused: true }});
{nl.join(tw)}
tl.set({{}}, {{}}, {T(DUR)});
window.__timelines["main"] = tl;
</script>
</body>
</html>
"""
open(f"{HF}/index.html", "w", encoding="utf-8", newline="\n").write(page)
json.dump({"segments": SEG, "duration": DUR, "captions": [{k: c[k] for k in ("a", "b", "text", "g")} for c in CAPS]},
          open(f"{HF}/timeline.json", "w", encoding="utf-8"), indent=1)
print(f"wrote index.html {DUR:.2f}s, {len(SEG)} segments, {len(CAPS)} captions, {len(aud)} sfx")
