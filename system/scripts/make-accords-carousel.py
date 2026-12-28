"""Render a Social Accords story carousel (1080x1350 slides) from a JSON spec.

THE look = Tal's own published Frank Meeink carousel (instagram.com/p/DeeX_p9jYwY,
frames in assets/references/social-accords-frank-meeink/). Tal, 2026-11-23: "you need
to do it from what I told you" - not from @jewishbusinessreport.

  photo slides: full-bleed real photo, dark fade at the bottom, white text logo
  THE / SOCIAL / ACCORDS top-left, "1/8" counter pill top-right, optional round
  inset photo (then/now) on the cover, yellow bar + yellow kicker, two-line ALL-CAPS
  headline (line 1 white, line 2 yellow), a rich paragraph, honest photo note at the bottom.
  closer: dark grain, logo + yellow underline, "08 / 08", huge condensed headline,
  paragraphs, yellow bar + HUMANITY OVER HATE.

    python system/scripts/make-accords-carousel.py <spec.json>

spec: {"out": "slides", "slides": [
  {"photo": "photos/a.jpg", "pos": "50% 30%", "inset": "photos/now.jpg",
   "kicker": "A story of transformation", "head": "How a neo-Nazi\\n[became an observant Jew]",
   "body": "...", "credit": "Archival photo · Source"},
  ...,
  {"final": true, "head": "Hatred is\\nlearned.\\n[It can be\\nunlearned.]", "size": 150,
   "body": "Paragraph one.\\n\\nParagraph two."}]}
"""
import html, json, re, subprocess, sys, pathlib

CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
W, H = 1080, 1350
YEL = "#FFC629"
VB = 4            # video box border (px)
VX, VY, VW = 60, 200, 960   # inner video area: left, top, width

FONTS = ('<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800'
         '&family=Anton&display=block" rel="stylesheet">')

LOGO = '<div class="logo">THE<br>SOCIAL<br>ACCORDS</div>'

CSS = f"""
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:{W}px;overflow:hidden;background:#07090e}}
body{{font-family:Inter,Arial,sans-serif;color:#fff}}
.slide{{position:relative;width:{W}px;height:{H}px;overflow:hidden;background:#07090e}}
.logo{{position:absolute;left:60px;top:56px;font:700 32px/1.08 Inter;letter-spacing:.2px;z-index:6;
  text-shadow:0 1px 10px rgba(0,0,0,.55)}}
.count{{position:absolute;right:56px;top:54px;z-index:6;padding:0 22px;height:52px;border-radius:26px;
  background:rgba(8,10,14,.72);font:700 26px/52px Inter;letter-spacing:.5px}}
.photo{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}}
.topshade{{position:absolute;left:0;right:0;top:0;height:300px;
  background:linear-gradient(to bottom,rgba(6,8,12,.55),rgba(6,8,12,0))}}
.fade{{position:absolute;left:0;right:0;bottom:0;height:68%;
  background:linear-gradient(to bottom,rgba(6,8,14,0) 0%,rgba(6,8,14,.62) 30%,rgba(6,8,14,.9) 55%,rgba(6,8,14,.97) 100%)}}
.inset{{position:absolute;right:90px;top:170px;width:310px;height:310px;border-radius:50%;
  object-fit:cover;border:8px solid #F4EFE6;box-shadow:0 10px 40px rgba(0,0,0,.5);z-index:5}}
.panel{{position:absolute;left:60px;right:64px;bottom:70px;z-index:5}}
.bar{{width:90px;height:7px;background:{YEL};margin-bottom:16px}}
.kicker{{font:600 22px/1 Inter;color:{YEL};letter-spacing:.3px;text-transform:uppercase;margin-bottom:22px}}
.head{{font:800 58px/1.1 Inter;letter-spacing:-.6px;text-transform:uppercase;margin-bottom:24px}}
.y{{color:{YEL}}}
.body{{font:400 31px/1.47 Inter;color:#F1F1F1}}
.vbox{{position:absolute;border:{VB}px solid {YEL};border-radius:30px;background:#000;z-index:2}}
.credit{{position:absolute;left:60px;bottom:26px;z-index:5;font:500 15px/1 Inter;color:#C9CBD0;
  letter-spacing:.8px;text-transform:uppercase}}
.readmore{{font:600 25px/1 Inter;color:#fff;margin-top:22px;opacity:.92}}
.lab{{position:absolute;z-index:5;text-align:center}}
.lab span{{display:inline-block;background:#C4122F;color:#fff;font:800 28px/1.1 Inter;padding:13px 18px;border-radius:10px;
  box-shadow:0 6px 20px rgba(0,0,0,.45)}}
.readmore span{{color:{YEL};margin-left:6px}}
.final{{position:absolute;inset:0;background:#0A0A0B}}
.grain{{position:absolute;inset:0;opacity:.2}}
.final-under{{position:absolute;left:60px;top:166px;width:90px;height:6px;background:{YEL};z-index:6}}
.fcount{{position:absolute;right:58px;top:58px;font:400 30px/1 Inter;letter-spacing:1px;color:#EDEDED}}
.fhead{{position:absolute;left:60px;right:50px;top:212px;font:400 150px/0.94 Anton;color:#F4EFE6;
  text-transform:uppercase;letter-spacing:1px}}
.fbody{{position:absolute;left:60px;right:120px;font:400 37px/1.36 Inter;color:#F1F1F1}}
.fbody p+p{{margin-top:30px}}
.fbot{{position:absolute;left:60px;bottom:70px}}
.fbot .bar{{margin-bottom:24px}}
.tag{{font:500 21px/1 Inter;letter-spacing:7px;color:#E4E4E4}}
"""

NOISE = ('<svg class="grain" width="100%" height="100%"><filter id="n">'
         '<feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="3" stitchTiles="stitch"/>'
         '<feColorMatrix values="0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 0 .5 0"/></filter>'
         '<rect width="100%" height="100%" filter="url(#n)"/></svg>')

PLACE_BODY = ('<script>document.fonts.ready.then(()=>{document.querySelectorAll(".slide").forEach(s=>{'
              'const fh=s.querySelector(".fhead"),fb=s.querySelector(".fbody");'
              'if(fh&&fb)fb.style.top=(fh.offsetTop+fh.offsetHeight+48)+"px"})});</script>')


def rich(text):
    t = html.escape(text).replace("\n", "<br>")
    t = re.sub(r"\*(.+?)\*", r"<b><i>\1</i></b>", t, flags=re.S)  # *Name* = bold italic (meaningfulminute)
    return re.sub(r"\[(.+?)\]", r'<span class="y">\1</span>', t, flags=re.S)


def uri(base, p):
    return pathlib.Path(base, p).resolve().as_uri()


def vbox(s):
    """Inner video rectangle (x, y, w, h); height follows the crop's aspect, even."""
    cw, ch = [int(v) for v in s.get("crop", "1080:1920:0:0").split(":")[:2]]
    return VX, VY, VW, int(VW * ch / cw) // 2 * 2


def ass_time(t):
    t = max(0.0, t)
    return f"{int(t // 3600)}:{int(t % 3600 // 60):02d}:{t % 60:05.2f}"


def video_slide(s, base, bg_png, out_mp4):
    """Background PNG + the real clip in the box + subtitles under it -> H.264 MP4."""
    x, y, w, h = vbox(s)
    t0, t1 = float(s["from"]), float(s["to"])
    dur = t1 - t0
    work = bg_png.parent
    mask = work / f"{out_mp4.stem}_mask.png"
    from PIL import Image, ImageDraw
    m = Image.new("L", (w, h), 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, w - 1, h - 1), radius=26, fill=255)
    m.save(mask)
    ass = work / f"{out_mp4.stem}.ass"
    lines = ["[Script Info]", "ScriptType: v4.00+", f"PlayResX: {W}", f"PlayResY: {H}", "",
             "[V4+ Styles]",
             "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, "
             "Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, "
             "Alignment, MarginL, MarginR, MarginV, Encoding",
             f"Style: Cap,Segoe UI,44,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,-1,0,0,0,100,100,0,0,1,0,0,"
             f"8,70,70,{y + h + 34},1", "", "[Events]",
             "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text"]
    for a, b, text in s.get("caps", []):
        a, b = max(float(a), t0) - t0, min(float(b), t1) - t0
        if b > a:
            t = re.sub(r"\[(.+?)\]", r"{\\c&H29C6FF&}\1{\\c&HFFFFFF&}", text)  # [word] = yellow
            lines.append(f"Dialogue: 0,{ass_time(a)},{ass_time(b)},Cap,,0,0,0,,{t}")
    ass.write_text("\n".join(lines) + "\n", encoding="utf-8")
    src = str(pathlib.Path(base, s["video"]).resolve())
    # setpts: after -ss the first decoded frame can land one frame late, and the overlay
    # then shows an empty black box on frame 0 (Myron slide 2, 2026-12-04)
    fc = (f"[1:v]setpts=PTS-STARTPTS,crop={s.get('crop', '1080:1920:0:0')},scale={w}:{h},setsar=1,format=yuva420p[v];"
          f"[2:v]format=gray[m];[v][m]alphamerge[vm];"
          f"[0:v][vm]overlay={x}:{y}:shortest=1,subtitles={ass.name},"
          f"scale=in_range=full:out_range=tv,format=yuv420p[o];"
          f"[1:a]afade=t=in:d=0.08,afade=t=out:st={max(0, dur - 0.15):.2f}:d=0.15,"
          f"loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[a]")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-framerate", "30", "-i", bg_png.name,
                    "-ss", f"{t0:.3f}", "-t", f"{dur:.3f}", "-i", src, "-i", mask.name,
                    "-filter_complex", fc, "-map", "[o]", "-map", "[a]", "-t", f"{dur:.3f}", "-r", "30",
                    "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p",
                    "-color_range", "tv", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart",
                    str(out_mp4.resolve())], check=True, cwd=work)
    mask.unlink()
    ass.unlink()


def slide_html(s, base, idx, n):
    if s.get("final"):
        paras = "".join(f"<p>{rich(p)}</p>" for p in s["body"].split("\n\n"))
        return (f'<div class="final">{NOISE}</div>{LOGO}<div class="final-under"></div>'
                
                f'<div class="fhead" style="font-size:{s.get("size", 150)}px">{rich(s["head"])}</div>'
                f'<div class="fbody">{paras}</div>'
                f'<div class="fbot"><div class="bar"></div><div class="tag">HUMANITY OVER HATE</div></div>')
    inset = f'<img class="inset" src="{uri(base, s["inset"])}">' if s.get("inset") else ""
    # optional name tags across a multi-face cover: "labels": ["White Christmas", ...], "labels_y": 700
    L = s.get("labels", [])
    labels = "".join(f'<div class="lab" style="left:{W * i // len(L)}px;width:{W // len(L)}px;top:{s.get("labels_y", 700)}px">'
                     f'<span>{html.escape(x)}</span></div>' for i, x in enumerate(L))
    body = f'<div class="body">{rich(s["body"])}</div>' if s.get("body") else ""
    if idx == 0:  # Tal 2026-11-23: "swipe to read more on the bottom ... that would be nice" (cover only)
        body += f'<div class="readmore">{html.escape(s.get("readmore", "Swipe to read more"))} <span>&#8594;</span></div>'
    if s.get("video"):
        # VIDEO slide (Tal 2026-12-04, ref @buildersofmideast): dark slide, the real clip in a
        # rounded yellow-bordered box under the logo, live subtitles under the box, the
        # story text at the bottom. The PNG drawn here is the background; video_slide()
        # puts the clip into the box and burns the subtitles.
        x, y, w, h = vbox(s)
        return (f'<div class="vbox" style="left:{x - VB}px;top:{y - VB}px;width:{w + 2 * VB}px;'
                f'height:{h + 2 * VB}px"></div>{LOGO}'
                f'<div class="panel"><div class="bar"></div><div class="kicker">{html.escape(s.get("kicker", ""))}</div>'
                f'<div class="head">{rich(s["head"])}</div>{body}</div>'
                f'<div class="credit">{html.escape(s.get("credit", ""))}</div>')
    if s.get("fit") == "group":
        # a wide group photo that a portrait crop would cut to one face: show the whole
        # frame across the top over a blurred, darkened copy of itself
        u = uri(base, s["photo"])
        pic = (f'<img class="photo" src="{u}" style="filter:blur(28px) brightness(.55);transform:scale(1.15)">'
               f'<img class="photo" src="{u}" style="object-fit:contain;object-position:50% {s.get("top", "14%")}">')
    else:
        pic = f'<img class="photo" src="{uri(base, s["photo"])}" style="object-position:{s.get("pos", "50% 30%")}">'
    return (f'{pic}'
            f'<div class="topshade"></div><div class="fade"></div>{LOGO}'
            f'{inset}{labels}'
            f'<div class="panel"><div class="bar"></div><div class="kicker">{html.escape(s.get("kicker", ""))}</div>'
            f'<div class="head">{rich(s["head"])}</div>{body}</div>'
            f'<div class="credit">{html.escape(s.get("credit", ""))}</div>')


def main():
    spec_path = pathlib.Path(sys.argv[1]).resolve()
    spec = json.loads(spec_path.read_text(encoding="utf8"))
    base = spec_path.parent
    out = pathlib.Path(base, spec.get("out", "slides"))
    out.mkdir(parents=True, exist_ok=True)
    photos = [s["photo"] for s in spec["slides"] if "photo" in s]
    if len(photos) != len(set(photos)):
        sys.exit("same photo used twice - every slide needs its own picture")
    # Tal 2026-11-23: "never the same picture" - two FILES of the same shot count too
    # (Anila Ali had one Western Wall photo on slides 1 and 2). Difference hash per photo.
    from PIL import Image as _I
    def dhash(p):
        im = _I.open(pathlib.Path(base, p)).convert("L").resize((17, 16))
        px = list(im.getdata())
        return [px[r * 17 + c] > px[r * 17 + c + 1] for r in range(16) for c in range(16)]
    hs = [(p, dhash(p)) for p in photos]
    for i in range(len(hs)):
        for j in range(i + 1, len(hs)):
            d = sum(a != b for a, b in zip(hs[i][1], hs[j][1]))
            if d < 60:
                sys.exit(f"near-identical photos ({d}/256 bits differ): {hs[i][0]} and {hs[j][0]}")
    n = len(spec["slides"])
    # ONE Chrome launch for the whole carousel: every slide stacked in one
    # tall page, then sliced. A launch per slide cost ~35 s each.
    body = "".join(f'<div class="slide">{slide_html(s, base, i, n)}</div>'
                   for i, s in enumerate(spec["slides"]))
    page = out / "_all.html"
    page.write_text(f'<!doctype html><html><head><meta charset="utf-8">{FONTS}<style>{CSS}</style>'
                    f'</head><body>{body}{PLACE_BODY}</body></html>', encoding="utf8")
    tall = out / "_all.png"
    # own throwaway profile: without it headless Chrome attaches to Tal's
    # open Chrome and never returns (hung 3 min on 2026-11-22)
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars",
                    f"--user-data-dir={out / '_chrome'}", "--no-first-run",
                    "--allow-file-access-from-files", f"--window-size={W},{H * n}",
                    "--virtual-time-budget=8000", "--force-device-scale-factor=1",
                    f"--screenshot={tall}", page.as_uri()], check=True, timeout=240,
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    from PIL import Image
    im = Image.open(tall)
    for f in list(out.glob("[0-9][0-9].png")) + list(out.glob("[0-9][0-9].mp4")):
        f.unlink()
    vids = []
    for i, s in enumerate(spec["slides"]):
        png = out / f"{i + 1:02d}.png"
        im.crop((0, i * H, W, (i + 1) * H)).save(png)
        if s.get("video"):
            vids.append((s, png))
        else:
            print(png)
    im.close()
    page.unlink()
    tall.unlink()
    for s, png in vids:  # a video slide ships as NN.mp4 only; its PNG was just the background
        mp4 = png.with_suffix(".mp4")
        video_slide(s, base, png, mp4)
        png.unlink()
        print(mp4)


if __name__ == "__main__":
    main()
