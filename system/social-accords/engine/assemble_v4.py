# THE EDITABLE TIMELINE -> ROUGH CUT.   python assemble.py <project_dir>/Edit_Project/timeline.json [--review|--clean]
#
# timeline.json is the edit. Every beat is one shot on screen, in order:
#   {"id": "B07", "src": "Proxies/x.mp4", "in": 12.3, "out": 14.1,     source seconds (ORIGINAL file time)
#    "kind": "video" | "photo" | "card",                                     card = a generated graphic (see "card")
#    "audio": "sync" | "bed" | "none" | {"src": "...", "in": 3.2},          sync = its own sound; bed = its own sound low
#                                                                            under a voiceover; dict = sound from another clip
#    "gain": 1.0, "zoom": [1.0, 1.08], "cx": 0.5, "cy": 0.45,               push from zoom[0] to zoom[1] centred on cx,cy
#    "fill": "crop" | "blur",                                                for a horizontal source: crop 9:16 at cx, or
#                                                                            the whole frame on a blurred copy of itself
#    "dur": 2.0 (photos/cards), "speed": 1.0, "note": "why this shot"}
# "vo": [{"id": "VO01", "at": "B03", "offset": 0.0, "text": "...", "dur": 2.4}]
#    A voiceover slot starts at beat B03 (+offset). Its picture is whatever beats follow; dur is the estimate
#    (words / 2.7 + 0.3 s). Put the real recording at <project>/Voiceover/VO01.wav and run again - it is placed
#    at the same moment and replaces the on-screen placeholder text. Nothing is generated or cloned.
# "overlays": [{"type": "logo"|"title"|"label", "file": "...", "text": "...", "at": "B05", "offset": 0.2,
#               "dur": 1.6, "y": 0.42, "w": 560, "sfx": "pop"}]
# "emphasis": {"lawyer": "CRIMINAL DEFENSE LAWYER"} - caption lines containing the key word are drawn big and gold
# "music": {"bpm": 96, "key": "D", "sections": [{"at": "B01", "mood": "bright"}, ...], "under_voice": 0.18}
#
# Writes <project>/<name>.mp4, <name>.srt (English), <project>/Voiceover/VO_slots.csv, Edit_Project/build/*.
import json, os, sys, subprocess, csv, re, math, hashlib
import numpy as np

def smooth(x, k):
    """moving average, O(n) (np.convolve with a 0.3 s kernel over minutes of 48 kHz audio took hours)"""
    c = np.cumsum(np.concatenate([np.zeros(k // 2 + 1), x, np.full(k, x[-1] if len(x) else 0)]))
    return ((c[k:k + len(x)] - c[:len(x)]) / k)

TL = os.path.abspath(sys.argv[1])
# Light warm grade (Tal 2026-12-21 asked for one): curves keep black at 0 and white at 255, a touch of contrast,
# a little warmth in mids/highlights, saturation +8%. Off unless timeline.json says "grade": true.
GRADE = ("curves=master='0/0 0.08/0.06 0.5/0.51 0.92/0.95 1/1',"
         "colorbalance=rm=0.025:gm=0.005:bm=-0.025:rh=0.02:bh=-0.02,eq=saturation=1.08"); REVIEW = "--clean" not in sys.argv
EP = os.path.dirname(TL); PRJ = os.path.dirname(EP); BUILD = os.path.join(EP, "build"); os.makedirs(BUILD, exist_ok=True)
TOOLS = "A:/CLAUDE WORK/The_Social_Accords/_tools"   # own copy, so an edit to the shared tool mid-render cannot change this film
cfg = json.load(open(TL, encoding="utf-8"))
FPS, W, H, SR = 30, 1080, 1920, 48000
P = lambda p: p if os.path.isabs(p) else os.path.join(PRJ, p)

def run(a):
    r = subprocess.run(a, capture_output=True, text=True)
    if r.returncode: raise SystemExit("ffmpeg failed:\n" + " ".join(a) + "\n" + r.stderr[-2500:])

def probe(p):
    s = json.loads(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
        "stream=width,height,field_order:stream_side_data=rotation", "-of", "json", p], capture_output=True, text=True).stdout)["streams"][0]
    return s

# ---------- 1. picture, one file per beat ----------
beats = cfg["beats"]; t = 0.0
for i, b in enumerate(beats):
    b["_i"] = i
    b["_len"] = round(b.get("dur") if b.get("kind") in ("photo", "card") else (b["out"] - b["in"]) / b.get("speed", 1.0), 3)
    b["_len"] = round(round(b["_len"] * FPS) / FPS, 4); b["_at"] = round(t, 4); t += b["_len"]
TOTAL = round(t, 4)
start_of = {b["id"]: b["_at"] for b in beats}

def vf_for(b, src):
    z0, z1 = b.get("zoom", [1.0, 1.0]); cx, cy = b.get("cx", 0.5), b.get("cy", 0.5); L = b["_len"]
    zexp = f"({z0}+({z1}-{z0})*min(1\\,t/{L}))"
    if b.get("punch"):                      # {"at": s, "to": extra zoom, "dur": .3}: a fast eased push on a word
        u = b["punch"]; q = f"max(0\\,min(1\\,(t-{u['at']})/{u.get('dur', .3)}))"; zexp = f"({zexp}+{u['to']}*{q}*{q}*(3-2*{q}))"
    lin = lambda v: f"({v[0]}+({v[1]}-{v[0]})*min(1\\,t/{L}))" if isinstance(v, (list, tuple)) else v   # [a, b] = pan from a to b
    cx, cy = lin(cx), lin(cy)
    pre = []
    if b.get("kind") == "photo":
        pre = []
    else:
        s = probe(src)
        if s.get("field_order") in ("tt", "bb", "tb", "bt"): pre.append("bwdif=mode=send_frame:parity=auto")
        if b.get("rotate") == "ccw": pre.append("transpose=2")
        if b.get("rotate") == "cw": pre.append("transpose=1")
        sp = b.get("speed", 1.0)
        pre.append(f"setpts=(PTS-STARTPTS)/{sp}" if sp != 1.0 else "setpts=PTS-STARTPTS")
        pre.append(f"fps={FPS}")
    return pre, zexp, cx, cy

def render_beat(b):
    # cached by CONTENT, not by position: inserting a shot no longer re-renders everything after it
    key = json.dumps({k: v for k, v in b.items() if not k.startswith("_") and k not in ("note", "id", "capY", "nocap", "gain", "audio", "in", "out")}, sort_keys=True) + f"|{b.get('in', 0):.3f}|{b['_len']}" + ("|z2" if cfg.get("zoomFix") and len(set(b.get("zoom", [1]))) > 1 else "")
    out = os.path.join(BUILD, f"v_{hashlib.md5(key.encode()).hexdigest()[:12]}.mp4")
    stamp = out + ".key"
    if os.path.exists(out) and os.path.exists(stamp) and open(stamp).read() == key: return out
    L = b["_len"]; frames = int(round(L * FPS))
    if b.get("kind") == "card" and b["card"].get("count"):   # a number that counts up (e.g. 0 -> 1,000+), the card pushing in
        from PIL import Image, ImageDraw
        png = make_card(b, out + ".png"); base = Image.open(png).convert("RGB"); cn = b["card"]["count"]
        fdir = out + ".frames"; os.makedirs(fdir, exist_ok=True)
        f = font(cn.get("size", 330), cn.get("face", "impact.ttf")); fin = f"{cn['to']:,}{cn.get('suffix', '')}"
        tw = ImageDraw.Draw(base).textlength(fin, font=f); x = W / 2 - tw / 2; y = cn["y"]
        if cn.get("hl"):
            bb = ImageDraw.Draw(base).textbbox((x, y), fin, font=f); pad = 18
            ImageDraw.Draw(base).rounded_rectangle([bb[0] - pad, bb[1] - pad / 2, bb[2] + pad, bb[3] + pad / 2], radius=6, fill=tuple(cn["hl"]))
        cf = int(round(cn.get("dur", 1.6) * FPS))
        for k in range(frames):
            q = min(1.0, k / max(1, cf)); q = 1 - (1 - q) ** 3                      # ease-out: fast, then settling on the number
            v = int(round(cn["to"] * q)); s_ = f"{v:,}" + (cn.get("suffix", "") if k >= cf else "")
            im = base.copy(); dd = ImageDraw.Draw(im); w_ = dd.textlength(s_, font=f)
            dd.text((W / 2 - w_ / 2, y), s_, font=f, fill=tuple(cn.get("color", (24, 24, 24)))); im.save(os.path.join(fdir, f"{k:04d}.png"))
        run(["ffmpeg", "-v", "error", "-y", "-framerate", str(FPS), "-i", os.path.join(fdir, "%04d.png"), "-frames:v", str(frames),
             "-vf", card_motion(b), "-c:v", "libx264", "-preset", "fast", "-crf", "16", "-pix_fmt", "yuv420p", out])
        import shutil; shutil.rmtree(fdir, ignore_errors=True)
    elif b.get("kind") == "card":
        png = make_card(b, out + ".png")
        run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-framerate", str(FPS), "-i", png, "-frames:v", str(frames),
             "-vf", card_motion(b), "-c:v", "libx264", "-preset", "fast", "-crf", "16", "-pix_fmt", "yuv420p", out])
    elif b.get("kind") == "photo" and b.get("anim") == "swipe":
        swipe_photo(b, out, frames)
    elif b.get("kind") == "photo" and b.get("anim") == "collage":
        collage_photo(b, out, frames)
    elif b.get("kind") == "photo":
        src = P(b["src"]); z0, z1 = b.get("zoom", [1.0, 1.12]); cx, cy = b.get("cx", 0.5), b.get("cy", 0.5)
        from PIL import Image, ImageFilter, ImageOps
        im = ImageOps.exif_transpose(Image.open(src)).convert("RGB")
        # vertical canvas: the photo full-width over a blurred, darkened fill of itself
        bg = im.resize((max(1, int(im.width * H / im.height)), H)); bx = (bg.width - W) // 2
        bg = bg.crop((bx, 0, bx + W, H)).filter(ImageFilter.GaussianBlur(40)).point(lambda v: int(v * .55))
        fg = im.resize((W, int(im.height * W / im.width)))
        if b.get("fill") == "crop":            # crop the photo itself to 9:16 around cx,cy (portrait framing)
            sc = max(W / im.width, H / im.height) * 1.0
            big = im.resize((int(im.width * sc), int(im.height * sc)))
            x0 = int(min(max(cx * big.width - W / 2, 0), big.width - W)); y0 = int(min(max(cy * big.height - H / 2, 0), big.height - H))
            canvas = big.crop((x0, y0, x0 + W, y0 + H))
        else:
            canvas = bg.copy(); canvas.paste(fg, (0, (H - fg.height) // 2))
        big = canvas.resize((W * 2, H * 2), Image.LANCZOS); png = out + ".png"; big.save(png)
        # push-in toward cx,cy (in canvas coordinates) from z0 to z1, eased
        ccx = b.get("ccx", 0.5); ccy = b.get("ccy", 0.5)
        e = f"(0.5-0.5*cos(PI*min(1\\,n/{frames})))"
        zz = f"({z0}+({z1}-{z0})*{e})"
        vf = (f"scale=w='trunc({W*2}*{zz}/2)*2':h='trunc({H*2}*{zz}/2)*2':eval=frame,"
              f"crop={W*2}:{H*2}:x='min(max(({ccx})*iw-{W},0),iw-{W*2})':y='min(max(({ccy})*ih-{H},0),ih-{H*2})',scale={W}:{H},format=yuv420p")
        run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-framerate", str(FPS), "-i", png, "-frames:v", str(frames),
             "-vf", vf, "-c:v", "libx264", "-preset", "fast", "-crf", "16", out])
    else:
        src = P(b["src"]); pre, zexp, cx, cy = vf_for(b, src)
        s = probe(src); w, h = s["width"], s["height"]
        rot = b.get("rotate") in ("ccw", "cw") or any(abs(d.get("rotation", 0)) == 90 for d in s.get("side_data_list", []))
        if rot: w, h = h, w
        chain = list(pre)
        if w / h > 0.6:                          # horizontal source -> vertical
            if b.get("fill") == "blur":
                chain.append(f"split[a][b];[a]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},boxblur=30:2,eq=brightness=-0.12[bg];"
                             f"[b]scale={W}:-2[fg];[bg][fg]overlay=0:(H-h)/2")
            else:
                cw = int(h * 9 / 16) // 2 * 2
                chain.append(f"crop={cw}:{h}:x='min(max({cx}*iw-{cw}/2\\,0)\\,iw-{cw})':y=0,scale={W}:{H}")
        else:
            chain.append(f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H}")
        z0, z1 = b.get("zoom", [1.0, 1.0])
        if z0 != 1.0 or z1 != 1.0 or b.get("punch"):
            # "zoomFix": crop's own iw/ih stay at the FIRST frame's size, so a zoom used to slide to the top left instead of onto cx,cy (2026-12-25)
            IW, IH = (f"({W}*{zexp})", f"({H}*{zexp})") if cfg.get("zoomFix") else ("iw", "ih")
            chain.append(f"scale=w='trunc({W}*{zexp}/2)*2':h='trunc({H}*{zexp}/2)*2':eval=frame,"
                         f"crop={W}:{H}:x='min(max({cx}*{IW}-{W}/2\\,0)\\,{IW}-{W})':y='min(max({cy}*{IH}-{H}/2\\,0)\\,{IH}-{H})'")
        if cfg.get("grade") and b.get("grade", True): chain.append(GRADE)
        if b.get("look") == "bw": chain.append("hue=s=0,eq=contrast=1.06:brightness=-0.02")   # "30 years ago": the past
        if b.get("flash"): chain += [f"drawbox=c=0xFFEBC8@{al}:t=fill:enable='eq(n,{k})'" for k, al in enumerate((.55, .42, .30, .18, .08))]   # soft warm flash on a section change, never a blank frame
        chain.append("setsar=1,format=yuv420p")
        vf = ",".join(chain)
        run(["ffmpeg", "-v", "error", "-y", "-ss", f"{b['in']:.3f}", "-t", f"{b['_len']*b.get('speed', 1.0)+0.6:.3f}", "-i", src,
             "-filter_complex", f"[0:v]{vf}[v]", "-map", "[v]", "-frames:v", str(frames),
             "-c:v", "libx264", "-preset", "fast", "-crf", "16", "-r", str(FPS), out])
        if b.get("stab"):                         # two-pass vidstab on the finished shot, small zoom to hide the edges
            trf = out + ".trf"; tmp = out + ".stab.mp4"
            run(["ffmpeg", "-v", "error", "-y", "-i", out, "-vf", f"vidstabdetect=shakiness=6:accuracy=12:result='{trf.replace(os.sep,'/').replace(':', chr(92)+':')}'", "-f", "null", "-"])
            run(["ffmpeg", "-v", "error", "-y", "-i", out, "-vf", f"vidstabtransform=input='{trf.replace(os.sep,'/').replace(':', chr(92)+':')}':smoothing={b.get('stab_smooth', 18)}:zoom=4:optzoom=0:interpol=bicubic,unsharp=5:5:0.4,format=yuv420p",
                 "-c:v", "libx264", "-preset", "fast", "-crf", "16", tmp])
            os.replace(tmp, out)
    if b.get("cards"): pop_cards(b, out, frames)
    if b.get("snap"): snap_pic(b, out, frames)
    open(stamp, "w").write(key)
    return out

def pop_cards(b, out, frames):
    """Pictures with their titles underneath that spring in OVER a live shot and fly out again.
    b["cards"] = [{"src","at","out","x","y","w","rot","title","ar"}] (seconds from the beat start, canvas pixels)."""
    from PIL import Image, ImageOps, ImageDraw, ImageFilter, ImageFont
    spr = []
    for c in b["cards"]:
        im = ImageOps.exif_transpose(Image.open(P(c["src"]))).convert("RGB")
        if c.get("ar"):                               # crop to an aspect ratio, anchored at `ay` (0 = top)
            w, h = im.size; nh = min(h, int(w / c["ar"])); nw = min(w, int(h * c["ar"])); y0 = int((h - nh) * c.get("ay", .5)); x0 = int((w - nw) * c.get("ax", .5))
            im = im.crop((x0, y0, x0 + nw, y0 + nh))
        cw = c["w"]; ch = int(im.height * cw / im.width); bd = 10; f = ImageFont.truetype("C:/Windows/Fonts/seguibl.ttf", c.get("size", 40))
        tw = int(f.getlength(c["title"])); lab = 64; k = 2
        card = Image.new("RGBA", (cw + 2 * bd, ch + 2 * bd + lab), (252, 252, 250, 255)); card.paste(im.resize((cw, ch), Image.LANCZOS), (bd, bd))
        ImageDraw.Draw(card).text(((card.width - tw) / 2, ch + bd + 6), c["title"], font=f, fill=(18, 18, 20, 255))
        sh = Image.new("RGBA", (card.width + 100, card.height + 100), (0, 0, 0, 0)); ImageDraw.Draw(sh).rectangle([50, 62, 50 + card.width, 62 + card.height], fill=(0, 0, 0, 150))
        sh = sh.filter(ImageFilter.GaussianBlur(16)); sh.alpha_composite(card, (50, 50)); spr.append(sh.rotate(c.get("rot", 0), resample=Image.BICUBIC, expand=True))
    rd = subprocess.Popen(["ffmpeg", "-v", "error", "-i", out, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE); tmp = out + ".cards.mp4"
    wr = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-vf", "scale=out_color_matrix=bt709:out_range=tv",
                           "-c:v", "libx264", "-preset", "fast", "-crf", "16", "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
    for n in range(frames):
        raw_ = rd.stdout.read(W * H * 3)
        if len(raw_) < W * H * 3: break
        fr = Image.frombuffer("RGB", (W, H), raw_).copy(); t = n / FPS
        for c, sp in zip(b["cards"], spr):
            if t < c["at"] or t > c["out"] + .3: continue
            u = t - c["at"] + 1 / FPS; s_ = 1 - math.exp(-11 * u) * math.cos(21 * u); x, y, ro = c["x"], c["y"], 0       # spring: 0 -> overshoot -> 1
            if t > c["out"]: q = (t - c["out"]) / .3; x += (1 if c["x"] > W / 2 else -1) * 1100 * q * q; ro = -25 * q * (1 if c["x"] > W / 2 else -1)
            else: y += 6 * math.sin(2.2 * u)                                                      # a small float while it is held
            im = sp.resize((max(2, int(sp.width * s_)), max(2, int(sp.height * s_))), Image.BICUBIC)
            if ro: im = im.rotate(ro, resample=Image.BICUBIC, expand=True)
            fr.paste(im, (int(x - im.width / 2), int(y - im.height / 2)), im)
        wr.stdin.write(fr.tobytes())
    wr.stdin.close(); wr.wait(); rd.stdout.close(); rd.wait(); os.replace(tmp, out)

def snap_pic(b, out, frames):
    """The person keeps talking and a picture snaps in ABOVE them (Tal 2026-12-25, from reel DhI0HOqSODg): the live shot slides down by
    `shift` px while the photo drops into the top half. b["snap"] = {"src", "at" (s), "cx", "cy", "w" (part of the photo shown, 0-1), "shift", "out"}."""
    from PIL import Image, ImageOps
    c = b["snap"]; im = ImageOps.exif_transpose(Image.open(P(c["src"]))).convert("RGB"); PH = c.get("h", 960); iw, ih = im.size; cw = iw * c.get("w", 1.0); ch = cw * PH / W
    x0 = min(max(iw * c.get("cx", .5) - cw / 2, 0), iw - cw); y0 = min(max(ih * c.get("cy", .5) - ch / 2, 0), ih - ch); big = im.crop((int(x0), int(y0), int(x0 + cw), int(y0 + ch))).resize((int(W * 1.1), int(PH * 1.1)), Image.LANCZOS)
    big2 = None; th = c.get("then")               # "then": a second photo drops over the first while the person keeps talking 
    if th:
        i2 = ImageOps.exif_transpose(Image.open(P(th["src"]))).convert("RGB"); cw2 = i2.width * th.get("w", 1.0); ch2 = min(i2.height, cw2 * PH / W)
        x2 = min(max(i2.width * th.get("cx", .5) - cw2 / 2, 0), i2.width - cw2); y2 = min(max(i2.height * th.get("cy", .5) - ch2 / 2, 0), i2.height - ch2); big2 = i2.crop((int(x2), int(y2), int(x2 + cw2), int(y2 + ch2))).resize((int(W * 1.1), int(PH * 1.1)), Image.LANCZOS)
    rd = subprocess.Popen(["ffmpeg", "-v", "error", "-i", out, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE); tmp = out + ".snap.mp4"
    wr = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-vf", "scale=out_color_matrix=bt709:out_range=tv",
                           "-c:v", "libx264", "-preset", "fast", "-crf", "16", "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
    ease = lambda k: 1 - (1 - min(1, max(0, k))) ** 3; o_ = c.get("out", 1e9)
    for n in range(frames):
        raw_ = rd.stdout.read(W * H * 3)
        if len(raw_) < W * H * 3: break
        t = n / FPS; e = ease((t - c.get("at", 0) + 1 / FPS) / .2) * (1 - ease((t - o_) / .2))
        fr = Image.frombuffer("RGB", (W, H), raw_)
        if e > .001:
            q = 1 + .06 * t / max(.1, frames / FPS); vw, vh = big.width / q, big.height / q; l, u = (big.width - vw) / 2, (big.height - vh) / 2
            ph = big.resize((W, PH), Image.BICUBIC, box=(l, u, l + vw, u + vh)); f2 = Image.new("RGB", (W, H)); f2.paste(fr, (0, int(c.get("shift", 440) * e))); f2.paste(ph, (0, int(-PH * (1 - e))))
            if big2 is not None and t >= th["at"]:
                e2 = ease((t - th["at"] + 1 / FPS) / .2); q2 = 1 + .06 * (t - th["at"]) / max(.1, frames / FPS); vw, vh = big2.width / q2, big2.height / q2; l, u = (big2.width - vw) / 2, (big2.height - vh) / 2
                f2.paste(big2.resize((W, PH), Image.BICUBIC, box=(l, u, l + vw, u + vh)), (0, int(-PH * (1 - e2))))
            fr = f2
        wr.stdin.write(fr.tobytes())
    wr.stdin.close(); wr.wait(); rd.stdout.close(); rd.wait(); os.replace(tmp, out)

def swipe_photo(b, out, frames):
    """A photo as a white-bordered card that swipes in over a blurred copy of itself, then pushes in toward
    b["face"] (x,y as fractions of the photo). Drawn frame by frame (PIL) and piped to ffmpeg."""
    from PIL import Image, ImageFilter, ImageOps, ImageDraw
    im = ImageOps.exif_transpose(Image.open(P(b["src"]))).convert("RGB")
    bg = im.resize((max(1, int(im.width * H / im.height)), H)); bx = (bg.width - W) // 2
    bg = bg.crop((bx, 0, bx + W, H)).filter(ImageFilter.GaussianBlur(45)).point(lambda v: int(v * .45))
    cw = b.get("cardW", 960); chh = int(im.height * cw / im.width); bd = 14
    card = Image.new("RGB", (cw + 2 * bd, chh + 2 * bd), (250, 250, 248)); card.paste(im.resize((cw, chh), Image.LANCZOS), (bd, bd))
    rot = b.get("rot", -2.5)
    sh = Image.new("RGBA", (card.width + 120, card.height + 120), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rectangle([60, 72, 60 + card.width, 72 + card.height], fill=(0, 0, 0, 150)); sh = sh.filter(ImageFilter.GaussianBlur(22))
    sh.paste(card, (60, 60)); sh = sh.rotate(rot, resample=Image.BICUBIC, expand=True)
    cx0, cy0 = W // 2, int(H * b.get("cardY", 0.47))
    fx, fy = b.get("face", [0.5, 0.5])
    ang = math.radians(-rot)                                  # where the face lands on the canvas once the card is centred
    dx, dy = (fx - .5) * cw, (fy - .5) * chh
    tx, ty = cx0 + dx * math.cos(ang) - dy * math.sin(ang), cy0 + dx * math.sin(ang) + dy * math.cos(ang)
    z0, z1 = b.get("zoom", [1.0, 1.15]); frm = b.get("from", "right"); sw = int(.24 * FPS)
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-preset", "fast", "-crf", "16", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
    for n in range(frames):
        k = min(1, n / sw); e = 1 - (1 - k) ** 3                # ease-out cubic
        off = (1 - e) * (W * 1.1)
        x = cx0 - sh.width // 2 + (int(off) if frm == "right" else -int(off)); y = cy0 - sh.height // 2 + (int((1 - e) * 60))
        fr = bg.copy(); fr.paste(sh, (x, y), sh)
        q = max(0, (n - sw) / max(1, frames - sw)); q = .5 - .5 * math.cos(math.pi * q)
        z = z0 + (z1 - z0) * q
        if z > 1.001:
            # zoom toward the face: keep the face drifting to frame centre as z grows
            ox = tx + (W / 2 - tx) * (1 - 1 / z) * 0 ; vw, vh = W / z, H / z
            fx_ = min(max(tx - vw / 2 * (1 - q) - (vw / 2) * q + (W / 2 - W / 2), 0), W - vw)
            cxv = W / 2 + (tx - W / 2) * q; cyv = H / 2 + (ty - H / 2) * q
            l = min(max(cxv - vw / 2, 0), W - vw); t_ = min(max(cyv - vh / 2, 0), H - vh)
            fr = fr.crop((int(l), int(t_), int(l + vw), int(t_ + vh))).resize((W, H), Image.BICUBIC)
        p.stdin.write(fr.tobytes())
    p.stdin.close(); p.wait()

def collage_photo(b, out, frames):
    """Several photos pop onto ONE screen and stay (Tal 2026-12-21: "you might recognize me from the shows, and then
    they'll pop in all in one screen"). b["cards"] = [{"src", "at" (s from beat start), "x", "y", "w", "rot", "label"}],
    b["bg"] = photo for the blurred background, b["focus"] = {"x", "y", "at", "zoom"} = push toward a canvas point."""
    from PIL import Image, ImageFilter, ImageOps, ImageDraw
    bgim = ImageOps.exif_transpose(Image.open(P(b.get("bg", b["cards"][0]["src"])))).convert("RGB")
    bg = bgim.resize((max(1, int(bgim.width * H / bgim.height)), H)); bx = (bg.width - W) // 2
    bg = bg.crop((bx, 0, bx + W, H)).filter(ImageFilter.GaussianBlur(50)).point(lambda v: int(v * .35))
    sprites = []
    for c in b["cards"]:
        im = ImageOps.exif_transpose(Image.open(P(c["src"]))).convert("RGB")
        cw = c.get("w", 600); chh = int(im.height * cw / im.width); bd = 12
        card = Image.new("RGB", (cw + 2 * bd, chh + 2 * bd), (250, 250, 248)); card.paste(im.resize((cw, chh), Image.LANCZOS), (bd, bd))
        lab = 70 if c.get("label") else 0
        sh = Image.new("RGBA", (card.width + 100, card.height + 100 + lab), (0, 0, 0, 0)); d = ImageDraw.Draw(sh)
        d.rectangle([50, 60, 50 + card.width, 60 + card.height], fill=(0, 0, 0, 160)); sh = sh.filter(ImageFilter.GaussianBlur(18))
        sh.paste(card, (50, 50)); d = ImageDraw.Draw(sh)
        if lab:
            f = font(c.get("labelSize", 44)); s = c["label"]; tw = d.textlength(s, font=f)
            x0, y0 = 50 + 24, (22 if c.get("labelPos") == "top" else 50 + card.height - 34)
            d.rounded_rectangle([x0, y0, x0 + tw + 36, y0 + 64], radius=10, fill=tuple(c.get("labelBg", (200, 30, 40))))
            d.text((x0 + 18, y0 + 4), s, font=f, fill=(255, 255, 255))
        sprites.append(sh.rotate(c.get("rot", 0), resample=Image.BICUBIC, expand=True))
    fo = b.get("focus"); z0, z1 = b.get("zoom", [1.0, 1.04]); pop = int(.28 * FPS)
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-preset", "fast", "-crf", "16", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
    for n in range(frames):
        fr = bg.copy()
        for c, sp in zip(b["cards"], sprites):
            k = n - int(round(c.get("at", 0) * FPS))
            if k < 0: continue
            q = min(1, k / pop); s = 1 + 0.18 * math.sin(math.pi * q) * (1 - q) * 2 if q < 1 else 1.0   # overshoot, settle
            s *= (0.55 + 0.45 * (1 - (1 - q) ** 3))
            spr = sp if abs(s - 1) < .005 else sp.resize((max(1, int(sp.width * s)), max(1, int(sp.height * s))), Image.BICUBIC)
            fr.paste(spr, (int(c["x"] - spr.width / 2), int(c["y"] - spr.height / 2)), spr)
        t = n / FPS; z = z0 + (z1 - z0) * (n / max(1, frames - 1)); cxv, cyv = W / 2, H / 2
        if fo and t > fo["at"]:
            q = min(1, (t - fo["at"]) / fo.get("dur", .8)); q = .5 - .5 * math.cos(math.pi * q)
            z *= 1 + (fo.get("zoom", 1.8) - 1) * q; cxv += (fo["x"] - W / 2) * q; cyv += (fo["y"] - H / 2) * q
        if z > 1.001:
            vw, vh = W / z, H / z
            l = min(max(cxv - vw / 2, 0), W - vw); t_ = min(max(cyv - vh / 2, 0), H - vh)
            fr = fr.crop((int(l), int(t_), int(l + vw), int(t_ + vh))).resize((W, H), Image.BICUBIC)
        p.stdin.write(fr.tobytes())
    p.stdin.close(); p.wait()

def font(sz, face="seguibl.ttf"):
    from PIL import ImageFont
    return ImageFont.truetype("C:/Windows/Fonts/" + face, sz)

def make_card(b, png):
    """Generated graphics (the founders' story etc.) - drawn here so they stay editable."""
    from PIL import Image, ImageDraw, ImageFilter
    c = b["card"]; style = c.get("style", "paper")
    if style == "paper":                        # Vox-like: warm paper, grain, cut-out photo frames, marker highlight
        rng = np.random.default_rng(7)
        base = np.ones((H, W, 3)) * np.array([236, 228, 212]) + rng.normal(0, 6, (H, W, 1))
        im = Image.fromarray(np.clip(base, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.6))
    else:
        im = Image.new("RGB", (W, H), (18, 18, 20))
    d = ImageDraw.Draw(im)
    for ph in c.get("photos", []):              # cut-out photo or labelled placeholder, slightly rotated, white border + shadow
        pw, phh = ph.get("w", 520), ph.get("h", 660)
        if ph.get("file") and os.path.exists(P(ph["file"])):
            pic = Image.open(P(ph["file"])).convert("RGB")
            sc = max(pw / pic.width, phh / pic.height); pic = pic.resize((int(pic.width * sc), int(pic.height * sc)))
            pic = pic.crop(((pic.width - pw) // 2, (pic.height - phh) // 2, (pic.width - pw) // 2 + pw, (pic.height - phh) // 2 + phh))
        else:
            pic = Image.new("RGB", (pw, phh), (196, 188, 172)); pd = ImageDraw.Draw(pic)
            for k in range(-phh, pw, 28): pd.line([(k, 0), (k + phh, phh)], fill=(186, 178, 162), width=10)
            f2 = font(34, "arialbd.ttf")
            for n, line in enumerate(ph.get("label", "PHOTO NEEDED").split("\n")):
                tw = d.textlength(line, font=f2); pd.text(((pw - tw) / 2, phh / 2 - 60 + n * 46), line, font=f2, fill=(90, 70, 50))
        bordered = Image.new("RGB", (pw + 36, phh + 36), (250, 250, 246)); bordered.paste(pic, (18, 18))
        sh = Image.new("RGBA", (bordered.width + 80, bordered.height + 80), (0, 0, 0, 0))
        ImageDraw.Draw(sh).rectangle([40, 48, 40 + bordered.width, 48 + bordered.height], fill=(0, 0, 0, 110))
        sh = sh.filter(ImageFilter.GaussianBlur(16)); sh.paste(bordered, (40, 40))
        sh = sh.rotate(ph.get("rot", 0), resample=Image.BICUBIC, expand=True)
        im.paste(sh, (int(ph["x"] - sh.width / 2), int(ph["y"] - sh.height / 2)), sh)
    for tx in c.get("texts", []):               # big condensed type, optional marker highlight behind it
        f = font(tx.get("size", 120), tx.get("face", "impact.ttf")); s = tx["text"]
        tw = d.textlength(s, font=f); x = tx.get("x", W / 2) - tw / 2; y = tx["y"]
        if tx.get("highlight"):
            hl = tuple(tx.get("hl", (255, 214, 64)))
            bb = d.textbbox((x, y), s, font=f); pad = 18
            d.rounded_rectangle([bb[0] - pad, bb[1] - pad / 2, bb[2] + pad, bb[3] + pad / 2], radius=6, fill=hl)
        d.text((x, y), s, font=f, fill=tuple(tx.get("color", (24, 24, 24))))
    im.save(png); return png

def card_motion(b):
    z0, z1 = b.get("zoom", [1.0, 1.06]); frames = int(round(b["_len"] * FPS))
    zz = f"({z0}+({z1}-{z0})*(0.5-0.5*cos(PI*min(1\\,n/{frames}))))"
    return (f"scale=w='trunc({W}*{zz}/2)*2':h='trunc({H}*{zz}/2)*2':eval=frame,crop={W}:{H},format=yuv420p")

from concurrent.futures import ThreadPoolExecutor
with ThreadPoolExecutor(2) as ex_: vids = list(ex_.map(render_beat, beats))
lst = os.path.join(BUILD, "concat.txt")
open(lst, "w").write("".join(f"file '{v.replace(os.sep, '/')}'\n" for v in vids))
picture = os.path.join(BUILD, "picture.mp4")
run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", picture])

# ---------- 2. sound ----------
N = int(math.ceil((TOTAL + 3) * SR))
def load(src, a, dur):
    pcm = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{a:.3f}", "-t", f"{dur:.3f}", "-i", src, "-map", "0:a:0",
                          "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True).stdout
    x = np.frombuffer(pcm, np.float32).reshape(-1, 2).copy()
    return x
def fade(x, f=int(0.012 * SR)):
    f = min(f, len(x) // 2)
    if f > 0: r = np.linspace(0, 1, f)[:, None]; x[:f] *= r; x[-f:] *= r[::-1]
    return x
def put(buf, x, at):
    i = int(round(at * SR)); j = min(len(buf), i + len(x))
    if j > i: buf[i:j] += x[:j - i]

dia = np.zeros((N, 2), np.float32); speech_spans = []
DP_PY = "C:/Users/taldo/Downloads/videos to edit/system/tools/venv-dpdfnet/Scripts/python.exe"
DP = "C:/Users/taldo/Downloads/videos to edit/system/scripts/dpdfnet-clean.py"
ATT = cfg.get("denoise", 12)
jobs = []
alen = lambda b: b["audio"].get("dur", b["_len"]) if isinstance(b.get("audio"), dict) else b["_len"]
def raw_wav(b, src, a):
    # "ctx": the cleaner gets that many seconds of real sound before and after the line, trimmed off again afterwards. Started
    # cold on a trimmed clip it swallowed the first and last word (Tal, 2026-12-25: "you can't even hear the full name").
    c = (b["audio"].get("ctx", 0) if isinstance(b.get("audio"), dict) else 0); ver = b["audio"].get("ver", "") if isinstance(b.get("audio"), dict) else ""
    k = f"{src}|{a:.3f}|{alen(b):.3f}" + (f"|{c}|{ver}" if c else "")
    wv = os.path.join(BUILD, f"a_{hashlib.md5(k.encode()).hexdigest()[:12]}.wav"); cw = wv[:-4] + f".dn{ATT}.wav"
    if not (os.path.exists(cw) and os.path.exists(cw + ".key") and open(cw + ".key").read() == k):
        run(["ffmpeg", "-v", "error", "-y", "-ss", f"{a - c:.3f}", "-t", f"{alen(b) + 2 * c:.3f}", "-i", src, "-map", "0:a:0", "-ac", "1", "-ar", str(SR), wv])
        jobs.append((wv, cw, k))
    return cw
for b in beats:
    mode = b.get("audio", "sync")
    if b.get("kind") in ("photo", "card") or mode in ("none", "bed") or (isinstance(mode, dict) and mode.get("mute")) or (b.get("speed", 1.0) != 1.0 and not isinstance(mode, dict)): continue
    if ATT and not b.get("raw_audio"):
        src, a = (P(mode["src"]), mode["in"]) if isinstance(mode, dict) else (P(b["src"]), b["in"])
        b["_clean"] = raw_wav(b, src, a)
if jobs:
    args = []
    for wv, cw, k in jobs: args += [wv, cw, str(ATT)]
    r = subprocess.run([DP_PY, DP] + args, capture_output=True, text=True)
    if r.returncode: print("  !! DPDFNet failed - speech left uncleaned:", r.stderr[-400:])
    for wv, cw, k in jobs:
        if os.path.exists(cw): open(cw + ".key", "w").write(k)
for b in beats:
    mode = b.get("audio", "sync")
    if b.get("kind") in ("photo", "card") or mode == "none" or (isinstance(mode, dict) and mode.get("mute")): continue      # mute: the shot before carries this line on without a cut
    if isinstance(mode, dict):
        src, a = P(mode["src"]), mode["in"]; g = mode.get("gain", 1.0)
    else:
        src, a = P(b["src"]), b["in"]; g = b.get("gain", 1.0) * (cfg.get("bedGain", 0.22) if mode == "bed" else 1.0)
    if b.get("speed", 1.0) != 1.0 and not isinstance(mode, dict):
        continue                                  # slowed picture: no sync sound
    x = load(b["_clean"], mode.get("ctx", 0) if isinstance(mode, dict) else 0, alen(b)) if b.get("_clean") and os.path.exists(b["_clean"]) else load(src, a, alen(b))
    if not len(x): continue
    # level each shot's speech to a common loudness before it is joined (RMS of its loud half)
    if mode != "bed":
        m = np.sqrt(np.mean(x ** 2, 1)); loud = np.sort(m)[len(m) // 2:]
        r = np.sqrt(np.mean(loud ** 2)) if len(loud) else 0
        if r > 1e-4: g *= min(6.0, 0.10 / r)
        speech_spans.append((b["_at"], b["_at"] + alen(b)))
    x = x * g
    if isinstance(mode, dict) and mode.get("lines"):  # one loudness per LINE: a soft answer in a shot with a loud question came out 10-25 dB under it
        tg = np.zeros(len(x)); tk = np.arange(len(x)) / SR
        for s_, e_ in mode["lines"]:
            y = x[int(s_ * SR):int(e_ * SR)]; h = int(.05 * SR); q_ = np.sqrt((y[:len(y) // h * h].reshape(-1, h * y.shape[1]) ** 2).mean(1)) if len(y) >= 2 * h else np.zeros(0)
            if not len(q_): continue
            lv = 20 * np.log10(np.sqrt((np.sort(q_)[len(q_) // 2:] ** 2).mean()) + 1e-6); d_ = float(np.clip(-19 - lv, -5, 14))
            w_ = np.interp(tk, [s_ - .06, s_, e_, e_ + .06], [0, 1, 1, 0]); tg = np.where(w_ > 0, np.where(np.abs(d_ * w_) > np.abs(tg), d_ * w_, tg), tg)
        x = x * (10 ** (tg / 20))[:, None]; x = np.where(np.abs(x) > .7, np.sign(x) * (.7 + .28 * np.tanh((np.abs(x) - .7) / .28)), x).astype(np.float32)
    if isinstance(mode, dict) and mode.get("ctx"):   # soft edges in the pause, not a chop
        f1, f2 = min(len(x) // 3, int(.025 * SR)), min(len(x) // 3, int(mode.get("fout", .05) * SR)); x[:f1] *= np.linspace(0, 1, f1)[:, None]; x[-f2:] *= np.linspace(1, 0, f2)[:, None]
    else: x = fade(x)
    put(dia, x, b["_at"])

# voiceover slots: the real file if it is there, else nothing (silence) + placeholder text on screen
vo_rows = []; vo = np.zeros_like(dia); vo_spans = []
for v in cfg.get("vo", []):
    at = round(start_of[v["at"]] + v.get("offset", 0.0), 3); wav = os.path.join(PRJ, "Voiceover", v["id"] + ".wav")
    real = os.path.exists(wav) or bool(v.get("src"))
    if v.get("src"):                              # a range of a recording: Voiceover/<file> from in to out
        x = load(P(v["src"]), v["in"], v["out"] - v["in"]); m = np.sqrt(np.mean(x ** 2, 1)); loud = np.sort(m)[len(m) // 2:]
        r = np.sqrt(np.mean(loud ** 2)) if len(loud) else 0
        put(vo, fade(x * (min(6.0, 0.11 / r) if r > 1e-4 else 1) * v.get("gain", 1.0), int(.02 * SR)), at); dur = len(x) / SR
    elif real:
        x = load(wav, 0, 60); m = np.sqrt(np.mean(x ** 2, 1)); loud = np.sort(m)[len(m) // 2:]
        r = np.sqrt(np.mean(loud ** 2)) if len(loud) else 0
        put(vo, fade(x * (min(6.0, 0.10 / r) if r > 1e-4 else 1)), at); dur = len(x) / SR
    else:
        dur = v["dur"]
    v["_at"], v["_dur"], v["_real"] = at, dur, real
    if real or cfg.get("duckUnrecorded", True): vo_spans.append((at, at + dur))      # false = the music stays up until her recording is in
    vo_rows.append([v["id"], f"{at:.2f}", f"{at + dur:.2f}", f"{dur:.2f}", "RECORDED" if real else "MISSING - placeholder", v["text"]])
os.makedirs(os.path.join(PRJ, "Voiceover"), exist_ok=True)
with open(os.path.join(PRJ, "Voiceover", "VO_slots.csv") if vo_rows else os.devnull, "w", newline="", encoding="utf-8") as f:
    w_ = csv.writer(f); w_.writerow(["slot", "timeline_in", "timeline_out", "seconds", "status", "line (drop the recording in as Voiceover/<slot>.wav)"]); w_.writerows(vo_rows)

# music: original score, sections keyed to beats, pulled under every voice
mus = cfg.get("music")
music = np.zeros_like(dia)
if mus:
    secs = []; S_ = mus["sections"]
    for k, s in enumerate(S_):
        a = start_of[s["at"]] + s.get("offset", 0); e = (start_of[S_[k + 1]["at"]] + S_[k + 1].get("offset", 0)) if k + 1 < len(S_) else TOTAL
        secs.append({"start": round(a, 3), "end": round(e, 3), "mood": s["mood"], "gain": s.get("gain", 1.0)})
    if mus.get("file"):                      # a track chosen by Tal: played from `start`, sections set its level
        music_raw = load(P(mus["file"]), mus.get("start", 0.0), TOTAL + 3)
        if len(music_raw) < int((TOTAL + 3) * SR): music_raw = np.concatenate([music_raw, np.zeros((int((TOTAL + 3) * SR) - len(music_raw), 2), np.float32)])
        m_ = np.sqrt(np.mean(music_raw[:int(TOTAL * SR)] ** 2)); music_raw = music_raw * (0.12 / max(m_, 1e-4))
        tt = np.arange(len(music_raw)) / SR; sec_g = np.ones(len(music_raw), np.float32)
        for s_ in secs:
            sec_g[(tt >= s_["start"]) & (tt < s_["end"])] = 0.0 if s_["mood"] == "silent" else s_["gain"]
        music_raw = music_raw * smooth(sec_g, int(.8 * SR))[:, None]
    else:
        plan = {"bpm": mus.get("bpm", 96), "key": mus.get("key", "D"), "sections": secs, "duck": []}
        pj = os.path.join(BUILD, "score_plan.json"); json.dump(plan, open(pj, "w"), indent=1)
        sw = os.path.join(PRJ, "Music", "score_original.wav"); os.makedirs(os.path.dirname(sw), exist_ok=True)
        run(["python", os.path.join(TOOLS, "score.py"), pj, sw])
        music_raw = load(sw, 0, TOTAL + 3)
    g = np.ones(len(music_raw), np.float32) * mus.get("level", 0.55)
    tt = np.arange(len(g)) / SR
    for a, e in speech_spans + vo_spans:
        g[(tt >= a - .15) & (tt < e + .1)] = mus.get("under_voice", 0.16) * mus.get("level", 0.55) / 0.55
    talk = np.zeros(len(g), bool)                # "under": only while somebody talks, a stretch of the song that masks quiet voices goes down further
    for a, e in speech_spans + vo_spans: talk |= (tt >= a - .15) & (tt < e + .1)
    for a, e, gg in mus.get("under", []): g[talk & (tt >= a) & (tt < e)] *= gg
    for a, e, gg in mus.get("dips", []):
        a, e = start_of.get(a, a) if isinstance(a, str) else a, start_of.get(e, e) if isinstance(e, str) else e
        g[(tt >= a) & (tt < e)] *= gg
    g = smooth(g, int(.3 * SR)).astype(np.float32)
    L_ = min(len(music), len(music_raw)); music[:L_] = (music_raw * g[:, None])[:L_]

# sfx: synthesised, cleared by construction
def sfx(kind):
    n = int(.35 * SR); t_ = np.arange(n) / SR; rng = np.random.default_rng(11)
    if kind == "pop":
        f = 900 * np.exp(-t_ * 30) + 300; y = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t_ * 28) * .55
    elif kind == "whoosh":
        n = int(.5 * SR); t_ = np.arange(n) / SR; x = rng.standard_normal(n)
        from numpy.fft import rfft, irfft
        X = rfft(x); fr = np.fft.rfftfreq(n, 1 / SR); X *= np.exp(-((fr - 2500) / 2200) ** 2); x = irfft(X, n)
        y = x / np.abs(x).max() * np.sin(np.pi * t_ / t_[-1]) ** 2 * .35
    elif kind == "ding":
        y = sum(a * np.sin(2 * np.pi * 1318 * r * t_) * np.exp(-t_ * d) for r, a, d in [(1, 1, 6), (2.7, .3, 9), (5.1, .1, 12)]) * .25
    else:
        y = np.zeros(n)
    return np.stack([y, y], 1).astype(np.float32)
fx = np.zeros_like(dia)
for o in cfg.get("overlays", []) + [s for s in cfg.get("sfx", [])]:
    if o.get("file") and "gain" in o and not o.get("type"):              # {"at","offset","file","gain"}: an effect file, peak set to gain
        x = load(P(o["file"]), 0, o.get("dur", 3)); put(fx, fade(x * (o["gain"] / max(1e-4, float(np.abs(x).max()))), int(.004 * SR)), max(0, start_of[o["at"]] + o.get("offset", 0)))
    elif o.get("sfx"): put(fx, sfx(o["sfx"]), start_of[o["at"]] + o.get("offset", 0))

mix = dia + vo + music + fx
raw = os.path.join(BUILD, "mix.wav")
import wave
pk = max(1e-6, float(np.abs(mix).max())); mix16 = (np.clip(mix / max(pk, 1.0), -1, 1) * 32767).astype(np.int16)
ww = wave.open(raw, "wb"); ww.setnchannels(2); ww.setsampwidth(2); ww.setframerate(SR); ww.writeframes(mix16.tobytes()); ww.close()
for name, arr in (("dialogue", dia), ("music", music), ("sfx", fx), ("voiceover", vo)):   # stems, so the VO can be swapped in an NLE too
    a16 = (np.clip(arr, -1, 1) * 32767).astype(np.int16); ww = wave.open(os.path.join(BUILD, f"stem_{name}.wav"), "wb")
    ww.setnchannels(2); ww.setsampwidth(2); ww.setframerate(SR); ww.writeframes(a16.tobytes()); ww.close()

# ---------- 3. captions (English) ----------
def words_of(src, a, e):
    tj = os.path.join(PRJ, "Transcripts", os.path.splitext(os.path.basename(src))[0] + ".json")
    if not os.path.exists(tj): return []
    d = json.load(open(tj, encoding="utf-8")); out = []
    for s in d["segments"]:
        for w in s["words"]:
            # a word belongs to the window when most of it is inside; one stretched across the in-point
            # (whisper smears a word over a pause, e.g. "Cassie" 9.88-12.04) is clamped to the window
            ov = min(w["e"], e + .15) - max(w["s"], a - .05)
            if ov > 0 and (ov >= .5 * (w["e"] - w["s"]) or (w["e"] - w["s"] > 0.8 and w["e"] <= e + .15)):
                x = dict(w); x["s"] = max(x["s"], a); out.append(x)
    return out
cues = []
fixes = cfg.get("captionFix", {})
for b in beats:
    mode = b.get("audio", "sync")
    if b.get("nocap") or (b.get("kind") in ("photo", "card") and not (b.get("cap") and isinstance(mode, dict))) or mode in ("none", "bed"): continue   # "cap": a photo over running speech keeps its captions
    src, a = (mode["src"], mode["in"]) if isinstance(mode, dict) else (b["src"], b["in"])
    ws = words_of(P(src), a, a + alen(b))
    for w in ws:
        txt = w["w"]
        for k, v in fixes.items(): txt = re.sub(rf"\b{re.escape(k)}\b", v, txt, flags=re.I)
        cues.append({"s": b["_at"] + w["s"] - a, "e": b["_at"] + w["e"] - a, "w": txt, "beat": b["id"]})
for b in beats:                                   # a beat may carry its own caption lines (exact timeline seconds within it)
    for c in b.get("lines", []):
        cues.append({"s": b["_at"] + c[0], "e": b["_at"] + c[1], "w": c[2], "beat": b["id"], "line": True})
for v in cfg.get("vo", []):                      # recorded VO: captions from its own word timings
    if not v.get("src"): continue
    ws_ = [{"w": w, "s": a, "e": e} for w, a, e in v["words"]] if v.get("words") else words_of(P(v["src"]), v["in"], v["out"])
    for w in ws_:
        cues.append({"s": v["_at"] + w["s"] - v["in"], "e": v["_at"] + w["e"] - v["in"], "w": w["w"], "beat": "VO" + v["id"]})
cues.sort(key=lambda c: c["s"])
json.dump([[c["w"], round(c["s"], 3), round(c["e"], 3), c["beat"]] for c in cues], open(os.path.join(BUILD, "cues.json"), "w", encoding="utf-8"))
if '--cues' in sys.argv: print(' '.join(c['w'] for c in cues)); sys.exit()
# group words into phrases: break at punctuation, a pause > 0.35 s, a beat change, or 4 words / 26 chars
phr = []; cur = []
def flush():
    if cur: phr.append({"s": cur[0]["s"], "e": cur[-1]["e"], "t": " ".join(c["w"] for c in cur), "beat": cur[0]["beat"]})
# never break inside a title or a name ("Bring It On", "Make It or Break It", cfg "keep")
glue = set(); toks = [re.sub(r"[^\w']", "", c["w"]).lower() for c in cues]
for ph_ in cfg.get("keep", []):
    pt = [re.sub(r"[^\w']", "", x).lower() for x in ph_.split()]
    for i in range(len(toks) - len(pt) + 1):
        if toks[i:i + len(pt)] == pt: glue.update(range(i, i + len(pt) - 1))
def short_tail(i):
    """True when the words left in this sentence (from i on) are 1-2: keep them on this line, never an orphan "Youth." """
    n = 0
    for j in range(i, len(cues)):
        if j > i and (cues[j]["beat"] != cues[j - 1]["beat"] or cues[j]["s"] - cues[j - 1]["e"] > .35): break
        n += 1
        if re.search(r"[.?!]$", cues[j]["w"]): break
    return n <= 2 and len(cur) + n <= 6 and not re.search(r",$", cur[-1]["w"] if cur else "")
if cfg.get("phrases"):            # caption lines written by hand, in order: each takes its words' own times. "heard words => SHOWN" when the text differs; "=>" alone drops the words
    nz = lambda t: re.sub(r"[^\w]", "", t).lower(); i_ = 0
    for ln in cfg["phrases"]:
        h_, _, sh = ln.partition("=>"); hw = [nz(x) for x in h_.split()]
        got = [nz(c["w"]) for c in cues[i_:i_ + len(hw)]]
        if got != hw: sys.exit(f"phrases: line {ln!r} does not match the words {got} at {i_ and cues[i_]['s']}")
        if "=>" not in ln or sh.strip(): phr.append({"s": cues[i_]["s"], "e": cues[i_ + len(hw) - 1]["e"], "t": (sh or h_).strip(), "beat": cues[i_]["beat"]})
        i_ += len(hw)
    if i_ != len(cues): sys.exit(f"phrases: {len(cues) - i_} words left over from {cues[i_]['w']!r}")
for i, c in enumerate(cues if not cfg.get("phrases") else []):
    if c.get("line"):
        flush(); cur = []; phr.append({"s": c["s"], "e": c["e"], "t": c["w"]}); continue
    if cur and (c["beat"] != cur[-1]["beat"] or c["s"] - cur[-1]["e"] > .35 or re.search(r"[.?!]$", cur[-1]["w"]) or
                ((i - 1) not in glue and not short_tail(i) and (len(cur) >= cfg.get("capWords", 4) or len(" ".join(x["w"] for x in cur + [c])) > cfg.get("capChars", 22) or re.search(r",$", cur[-1]["w"])))):
        flush(); cur = []
    cur.append(c)
flush()
m_ = []                                           # a word that would flash (< 0.25 s, e.g. "Okay!") joins the next line
for p in phr:
    if m_ and not cfg.get("phrases") and m_[-1].get("short") and m_[-1].get("beat") == p.get("beat") and p["s"] - m_[-1]["e"] < .3:
        q = m_.pop(); p = dict(p, s=q["s"], t=q["t"] + " " + p["t"])
    p["short"] = p["e"] - p["s"] < .25; m_.append(p)
phr = [p for p in m_ if p["e"] - p["s"] >= .1]       # a fragment cut off at a shot boundary ("Defense", 0.04 s) is dropped
for k, p in enumerate(phr):                       # hold each line until the next (max +0.5 s), never under 0.5 s
    nxt = phr[k + 1]["s"] if k + 1 < len(phr) else p["e"] + .5
    big = any(re.search(k_, p["t"], re.I) for k_ in cfg.get("emphasis", {}))     # an emphasis line stays up to read and land
    p["e"] = min(max(p["e"] + (1.2 if big else cfg.get("capHold", .25)), p["s"] + (1.6 if big else .5)), nxt - .02)
    p["t"] = re.sub(r"\s+", " ", p["t"]).strip()
    for k_, v_ in cfg.get("phraseFix", {}).items(): p["t"] = re.sub(k_, v_, p["t"])
    starts = k == 0 or re.search(r"[.?!]$", phr[k - 1]["t"]) or phr[k - 1].get("beat") != p.get("beat")
    if p["t"] and starts and not cfg.get("phrases"): p["t"] = p["t"][0].upper() + p["t"][1:]       # sentence case: capital only where a sentence starts
    for k_, v_ in cfg.get("phraseFixAfter", {}).items(): p["t"] = re.sub(k_, v_, p["t"])   # last word on a line's text (after sentence case)
if cfg.get("capStatic"):                         # no blink: a line stays until the next one when the pause is short, and starts with its shot when the first word is near the cut
    for k, p in enumerate(phr):
        bb = next((b for b in beats if b["_at"] <= p["s"] + .02 < b["_at"] + b["_len"]), None)
        if not bb: continue
        if p["s"] - bb["_at"] < .35 and (k == 0 or phr[k - 1]["s"] < bb["_at"] - .02): p["s"] = bb["_at"]
        if k + 1 < len(phr) and phr[k + 1]["s"] < bb["_at"] + bb["_len"] - .02 and phr[k + 1]["s"] - p["e"] < .45: p["e"] = phr[k + 1]["s"]
if cfg.get("capClamp"):                          # a line never stays up over the next shot (Tal 2026-12-25: captions sat on the wrong person)
    for p in phr:
        bb = next((b for b in beats if b["_at"] <= p["s"] + .02 < b["_at"] + b["_len"]), None)
        if bb: p["e"] = min(p["e"], math.floor((bb["_at"] + bb["_len"]) * 100) / 100 - .01)
if phr and phr[0]["s"] < .5: phr[0]["s"] = 0.0     # the first line is on screen from the first frame
phr = [p for p in phr if p["e"] - p["s"] >= .15]       # after the holds: a line squeezed under 0.15 s by the next one is a flash, drop it
emph = cfg.get("emphasis", {})
# who is talking: a beat's "yellow": [[from, to], ...] (seconds inside the beat) = Montana / her co-host, as in her own reels
for p in phr:
    bb = next((b for b in beats if b["_at"] <= p["s"] + .02 < b["_at"] + b["_len"]), None)
    p["y"] = bool(bb and any(u - .12 <= p["s"] - bb["_at"] < v - .05 for u, v in bb.get("yellow", [])))
# captions Tal changed in the live edit screen: {"<beat>|<n-th line of that beat>": "new text"} ("" = no caption there)
_n = {}
for p in phr:
    k_ = p.get("beat") or "line"; _n[k_] = _n.get(k_, -1) + 1; p["id"] = f"{k_}|{_n[k_]}"; p["orig"] = p["t"]
_ed = os.path.join(EP, "caption_edits.json")
if os.path.exists(_ed):
    _E = json.load(open(_ed, encoding="utf-8"))
    for p in phr:
        if p["id"] in _E and _E[p["id"]].get("orig") == p["orig"]: p["t"] = _E[p["id"]]["t"]
json.dump(phr, open(os.path.join(BUILD, "captions_live.json"), "w", encoding="utf-8"), ensure_ascii=False)
if "--captions-only" in sys.argv: sys.exit()
phr = [p for p in phr if p["t"].strip()]

def ts(x):
    h = int(x // 3600); m = int(x % 3600 // 60); s = x % 60
    return f"{h}:{m:02d}:{s:05.2f}"
def srt_ts(x):
    ms = int(round(x * 1000)); return f"{ms//3600000:02d}:{ms//60000%60:02d}:{ms//1000%60:02d},{ms%1000:03d}"

# the caption look Tal picked in the live edit screen (font, size, height, capitals)
LOOK = {}
if os.path.exists(os.path.join(EP, "caption_look.json")): LOOK = json.load(open(os.path.join(EP, "caption_look.json"), encoding="utf-8"))
FACE = {"clean": ("CapInter", 1, False), "classic": ("Segoe UI Black", .98, False), "gothic": ("Century Gothic", .92, True), "loud": ("Impact", 1.16, True), "md": ("Arial Narrow", 1.15, False)}[LOOK.get("look", cfg.get("capLook", "clean"))]      # md = MDMotivator (Tal 2026-12-25)
if LOOK or cfg.get("capLook"): cfg["capSize"] = round(cfg.get("capSize", 74) * FACE[1] * LOOK.get("size", 1)); cfg["capY"] = LOOK.get("y", cfg.get("capY", .70))
if FACE[2]:
    for p in phr: p["t"] = p["t"].upper()
CY = cfg.get("capY", 0.70)
ass = ["[Script Info]", "ScriptType: v4.00+", f"PlayResX: {W}", f"PlayResY: {H}", "WrapStyle: 0", "",
       "[V4+ Styles]",
       "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding",
       f"Style: Cap,Segoe UI Black,{cfg.get('capSize', 76)},&H00FFFFFF,&H00FFFFFF,&H00141414,&H96000000,0,0,0,0,100,100,0,0,1,{round(cfg.get('capSize', 76) * .045, 1)},3,5,60,60,0,1",
       f"Style: Key,Segoe UI Black,{int(cfg.get('capSize', 76) * 1.3)},&H0027CCFA,&H0027CCFA,&H00141414,&H96000000,0,0,0,0,100,100,0,0,1,4,3,5,60,60,0,1",
       "Style: VO,Segoe UI Black,58,&H00FFFFFF,&H00FFFFFF,&H00000000,&HB4000000,0,0,0,0,100,100,0,0,3,14,0,5,80,80,0,1",
       "Style: Tag,Arial,30,&H0000D7FF,&H0000D7FF,&H00000000,&HB4000000,1,0,0,0,100,100,1,0,3,8,0,5,80,80,0,1",
       "Style: Title,Segoe UI Black,64,&H00FFFFFF,&H00FFFFFF,&H00141414,&H96000000,0,0,0,0,100,100,0,0,1,2.5,4,5,60,60,0,1",
       "", "[Events]", "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text"]
pop = r"{\fscx86\fscy86\t(0,110,\fscx104\fscy104)\t(110,180,\fscx100\fscy100)}"
srt = []
YL = "\\1c&H27CCFA&"          # his gold, #FACC27
ED = cfg.get("capStyle") == "editor"          # Cassie reference 2026-12-23: tight Inter bold, soft shadow, 1-3 words, the key words big on their own line
if ED:
    ass[ass.index("[Events]") - 1:ass.index("[Events]") - 1] = [f"Style: Ed,{FACE[0]},{cfg.get('capSize', 74)},&H00FFFFFF,&H00FFFFFF,&H50000000,&H64000000,{-1 if FACE[0] in ("Century Gothic", "Arial Narrow") else 0},0,0,0,100,100,{cfg.get('capTrack', -2.5) if FACE[0] == 'CapInter' else 0},0,1,{3.6 if FACE[0] == 'Arial Narrow' else 2.2},3,5,60,60,0,1"]
def cap_y(p):
    bb = next((b for b in beats if b["_at"] <= p["s"] + .02 < b["_at"] + b["_len"]), beats[-1]); return bb.get("capY", CY)
for p in phr:
    if ED:
        S0 = cfg.get("capSize", 74); y = int(H * cap_y(p)); tx = p["t"]; m = next((m for m in (re.search(k, tx, re.I) for k in cfg.get("big", [])) if m), None)
        if m:
            pre, big, post = tx[:m.start()].strip(), m.group(0), tx[m.end():].strip(); bs = int(min(S0 * 1.6, max(1.25 * S0, 1.6 * S0 * 13 / max(13, len(big)))))
            tx = (pre + r"\N" if pre else "") + rf"{{\fs{bs}\fscx70\fscy70\t(0,120,\fscx106\fscy106)\t(120,190,\fscx100\fscy100)}}" + big + (rf"{{\fs{S0}}}\N" + post if post and not re.fullmatch(r"[.,!?]+", post) else post)
            pop_ = ""
        else: pop_ = r"{\fscx92\fscy92\t(0,90,\fscx100\fscy100)}"
        fd_ = r"\fad(50,0)"
        if cfg.get("capStatic"):                 # Tal 2026-12-25 "glitches with the text": the 92% pop fitted one row, then jumped to two. Fixed rows, no pop, no fade
            pop_ = r"{\q2}"; fd_ = ""; w_ = tx.split()
            if len(tx) > cfg.get("capRow", 24) and len(w_) > 1:
                k_ = min(range(1, len(w_)), key=lambda q: abs(len(" ".join(w_[:q])) - len(" ".join(w_[q:])))); tx = " ".join(w_[:k_]) + r"\N" + " ".join(w_[k_:])
        # soft shadow layer (blurred black copy) under the crisp text
        ass.append(f"Dialogue: 0,{ts(p['s'])},{ts(p['e'])},Ed,,0,0,0,,{{\\pos({W//2},{y + 4})\\1a&H30&\\1c&H000000&\\3a&H60&\\bord7\\blur14\\shad0{fd_}}}{pop_}{tx}")
        ass.append(f"Dialogue: 1,{ts(p['s'])},{ts(p['e'])},Ed,,0,0,0,,{{\\pos({W//2},{y})\\blur0.6\\shad0{fd_}{YL if p.get("y") else ""}}}{pop_}{tx}")
        srt.append((p["s"], p["e"], p["t"])); continue
    key = next((v for k, v in emph.items() if re.search(k, p["t"], re.I)), None)     # key = a regex over the line
    style, text = ("Key", key) if key else ("Cap", p["t"])
    ass.append(f"Dialogue: 1,{ts(p['s'])},{ts(p['e'])},{style},,0,0,0,,{{\\pos({W//2},{int(H*CY)})}}{pop}{text}")
    srt.append((p["s"], p["e"], p["t"]))
for v in cfg.get("vo", []):                      # placeholder VO: the line on screen, labelled; replaced by real captions later
    if v["_real"]: continue
    words = v["text"].split(); ln_ = v.get("lines"); n = len(ln_) if ln_ else max(1, math.ceil(len(words) / 5)); seg = v["_dur"] / n
    for k in range(n):
        chunk = ln_[k] if ln_ else " ".join(words[k * 5:(k + 1) * 5]); a = v["_at"] + k * seg; e = a + seg - .03
        if REVIEW and cfg.get("voLabel", True):
            ass.append(f"Dialogue: 2,{ts(a)},{ts(e)},Tag,,0,0,0,,{{\\pos({W//2},{int(H*0.155)})}}VOICEOVER {v['id']} - NOT RECORDED YET")
        ass.append(f"Dialogue: 1,{ts(a)},{ts(e)},{'Ed' if ED else 'Cap'},,0,0,0,,{{\\pos({W//2},{int(H*CY)}){YL if cfg.get("capLook") == "md" else ""}}}{"" if cfg.get("capStatic") else pop}{chunk}")
        srt.append((a, e, chunk))
for o in cfg.get("overlays", []):
    if o["type"] == "note":                      # a small yellow stage note, *Tearing it open*, as in the MDMotivator reels
        a = start_of[o["at"]] + o.get("offset", 0); ass.append(f"Dialogue: 2,{ts(a)},{ts(a + o['dur'])},{'Ed' if ED else 'Cap'},,0,0,0,,{{\\pos({W//2},{int(H*o.get('y', .69))})\\fs{o.get('size', 62)}\\i1\\fad(120,160){YL}}}*{o['text']}*")
    if o["type"] == "title":
        a = start_of[o["at"]] + o.get("offset", 0)
        st = (f"\\fs{o['size']}" if "size" in o else "") + ("\\c&H0027CCFA&\\bord6" if o.get("gold") else "")   # a counter / key title: bigger, gold
        ass.append(f"Dialogue: 3,{ts(a)},{ts(a + o['dur'])},Title,,0,0,0,,{{\\pos({W//2},{int(H*o.get('y', .5))})\\fad(120,160){st}}}{pop}{o['text']}")
srt.sort()
name = cfg["name"]
with open(os.path.join(PRJ, name + ".srt"), "w", encoding="utf-8") as f:
    for k, (a, e, tx) in enumerate(srt, 1): f.write(f"{k}\n{srt_ts(a)} --> {srt_ts(e)}\n{tx}\n\n")
assf = os.path.join(BUILD, "captions.ass"); open(assf, "w", encoding="utf-8").write("\n".join(ass) + "\n")
json.dump(phr, open(os.path.join(BUILD, "caption_phrases.json"), "w"), indent=0)

# ---------- 4. picture + logos + captions + sound ----------
inputs = ["-i", picture, "-i", raw]; fc = []; last = "[0:v]"; n_in = 2
for o in cfg.get("overlays", []):
    if o["type"] != "logo": continue
    a = start_of[o["at"]] + o.get("offset", 0); d_ = o["dur"]; lw = o.get("w", 520)
    lf = P(o["file"]); png = os.path.join(BUILD, os.path.basename(lf) + f".{lw}.card.png")
    from PIL import Image, ImageDraw, ImageFilter
    im = Image.open(lf).convert("RGBA"); im = im.resize((lw, int(im.height * lw / im.width)), Image.LANCZOS)
    if o.get("card", True):                      # white rounded card with a soft shadow
        pad = 40; cw_, ch_ = im.width + pad * 2, im.height + pad * 2
        card = Image.new("RGBA", (cw_ + 80, ch_ + 80), (0, 0, 0, 0)); dd = ImageDraw.Draw(card)
        dd.rounded_rectangle([40, 52, 40 + cw_, 52 + ch_], 40, fill=(0, 0, 0, 120)); card = card.filter(ImageFilter.GaussianBlur(18))
        dd = ImageDraw.Draw(card); dd.rounded_rectangle([40, 40, 40 + cw_, 40 + ch_], 40, fill=tuple(o.get("bg", (255, 255, 255, 255))))
        card.alpha_composite(im, (40 + pad, 40 + pad)); im = card
    im.save(png)
    inputs += ["-loop", "1", "-framerate", str(FPS), "-i", png]
    # pop: 0 -> 108% -> 100% in 0.25 s, out: shrink 0.18 s
    sc = (f"if(lt(t-{a:.3f},0.15),max(0.01,(t-{a:.3f})/0.15*1.08),if(lt(t-{a:.3f},0.25),1.08-(t-{a:.3f}-0.15)/0.1*0.08,"
          f"if(gt(t,{a+d_-0.18:.3f}),max(0.01,1-(t-{a+d_-0.18:.3f})/0.18),1)))")
    fc.append(f"[{n_in}:v]format=rgba,scale=w='trunc(iw*{sc}/2)*2+2':h='trunc(ih*{sc}/2)*2+2':eval=frame[lg{n_in}]")
    fc.append(f"{last}[lg{n_in}]overlay=x=(W-w)/2:y={int(H*o.get('y', .42))}-h/2:enable='between(t,{a:.3f},{a+d_:.3f})':eval=frame[o{n_in}]")
    last = f"[o{n_in}]"; n_in += 1
fo = cfg.get("fadeOut", 0)
fc.append(f"{last}subtitles='{assf.replace(os.sep, '/').replace(':', chr(92)+':')}':fontsdir='{(TOOLS + '/fonts').replace(os.sep, '/').replace(':', chr(92)+':')}'" + (f",fade=t=out:st={TOTAL-fo:.3f}:d={fo}" if fo else "") + "[v]")
out = os.path.join(PRJ, name + ".mp4")
run(["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex", ";".join(fc), "-map", "[v]", "-map", "1:a",
     "-t", f"{TOTAL:.3f}", "-af", "loudnorm=I=-14:TP=-1.5:LRA=11,alimiter=limit=0.84:level=false" + (f",afade=t=out:st={TOTAL-fo:.3f}:d={fo}" if fo else ""), "-c:v", "libx264", "-preset", cfg.get("preset", "medium"), "-crf", str(cfg.get("crf", 20)),
     "-pix_fmt", "yuv420p", "-color_range", "tv", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
     "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", out])
# clip map: every shot with its source and source seconds
with open(os.path.join(BUILD, "timeline_resolved.csv"), "w", newline="", encoding="utf-8") as f:
    w_ = csv.writer(f); w_.writerow(["beat", "timeline_in", "timeline_out", "source", "source_in", "source_out", "audio", "note"])
    for b in beats:
        w_.writerow([b["id"], f"{b['_at']:.2f}", f"{b['_at']+b['_len']:.2f}", os.path.basename(b.get("src", "(generated card)")),
                     b.get("in", ""), b.get("out", ""), json.dumps(b.get("audio", "sync")), b.get("note", "")])
import shutil; shutil.copyfile(os.path.join(BUILD, "timeline_resolved.csv"), os.path.join(BUILD, name + "_resolved.csv"))
print(f"OK {out}  {TOTAL:.2f}s  {len(beats)} shots  {len(phr)} caption lines  VO slots {len(cfg.get('vo', []))}")
