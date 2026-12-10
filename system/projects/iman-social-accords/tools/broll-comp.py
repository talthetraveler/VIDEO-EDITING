# BROLL-COMP - lay the rendered B-roll segments, light leaks, SFX and the music bed onto the A-roll film, in ONE pass.
#
#   python broll-comp.py <broll.json>            -> <project>/<spec.out>  (the film it reads is never overwritten)
#
# Picture: every segment that exists in segDir (render-seg.py) is overlaid full-frame inside [t, t1]; an AI segment that
# was not delivered yet is simply absent (his face stays). Light leaks (warm bloom, ~0.7 s) sit centred on spec.leaks.
# Sound:  SFX from system/library/library.json, each at (voice LUFS - 7 dB - the cue's loudest 50 ms RMS) + its "db" trim,
#         the same rule apply-inserts.mjs uses, its transient (attack_ms <= 350) placed ON the cue time.
#         Music cues at (voice LUFS - musicUnder) measured on the exact section used, then side-chain ducked under the voice.
# Writes <out>.json beside the film: every window, SFX and music level actually used (the ledger for NOTES/SOURCES).
import json, os, re, subprocess, sys
from PIL import Image, ImageDraw, ImageFilter

FFX = "ffmpeg"
P = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROOT = os.path.dirname(os.path.dirname(P))
spec = json.load(open(sys.argv[1], encoding="utf-8"))
film = os.path.join(P, spec["film"])
out = os.path.join(P, spec["out"])
SEG = spec["segDir"]
LIB = {e["id"]: e for e in json.load(open(os.path.join(ROOT, "library", "library.json"), encoding="utf-8"))}


def sh(a):
    return subprocess.run(a, capture_output=True, text=True)


def dur(f):
    return float(sh(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f]).stdout)


def lufs(args):
    m = re.findall(r"I:\s+(-?[\d.]+) LUFS", sh([FFX, "-hide_banner", "-nostats", *args, "-af", "ebur128", "-f", "null", "-"]).stderr)
    return float(m[-1]) if m else -30.0


def peak_rms(f):
    m = re.search(r"RMS peak dB:\s*(-?[\d.]+|-inf)", sh([FFX, "-hide_banner", "-nostats", "-i", f, "-af",
                  "astats=measure_overall=RMS_peak:measure_perchannel=none:length=0.05", "-f", "null", "-"]).stderr)
    return float(m.group(1)) if m and m.group(1) != "-inf" else -20.0


def sfx_file(i):
    e = LIB[i]
    if re.search("unknown", e.get("licence", ""), re.I):
        raise SystemExit(f"sfx {i}: licence unknown - not for posts")
    p = e["path"] if re.match(r"^[A-Za-z]:/", e["path"]) else os.path.join(ROOT, "..", e["path"])
    return p, e.get("attack_ms", 0) or 0, e.get("licence", "")


def make_leak(f, n=21):
    """A warm light-leak bloom, RGBA: orange -> pink -> near-white burn, sweeping left to right, ~0.7 s."""
    if os.path.exists(f):
        return
    tmp = f + "_frames"
    os.makedirs(tmp, exist_ok=True)
    for i in range(n):
        a = i / (n - 1)
        env = (a / 0.45) if a < 0.45 else max(0.0, 1 - (a - 0.45) / 0.55)      # up fast, out slower
        im = Image.new("RGBA", (540, 960), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        cx = int(-120 + a * 760)
        for r, col, al in ((520, (255, 120, 40), 0.55), (380, (255, 90, 120), 0.6), (230, (255, 236, 210), 0.85)):
            d.ellipse([cx - r, 480 - r * 1.5, cx + r, 480 + r * 1.5], fill=(*col, int(255 * al * env)))
        im = im.filter(ImageFilter.GaussianBlur(70)).resize((1080, 1920), Image.BILINEAR)
        im.save(os.path.join(tmp, f"{i:03d}.png"))
    r = sh([FFX, "-v", "error", "-y", "-framerate", "30", "-i", os.path.join(tmp, "%03d.png"), "-c:v", "png", "-pix_fmt", "rgba", f])
    if r.returncode:
        raise SystemExit(r.stderr[-800:])


FILM_DUR = dur(film)
VOICE = lufs(["-i", film])
inputs, fc, cur, k = ["-i", film], [], "[0:v]", 1
ledger = {"film": spec["film"], "voiceLUFS": VOICE, "segments": [], "leaks": [], "sfx": [], "music": []}

for s in spec["segs"]:
    f = os.path.join(SEG, s["id"] + ".mp4")
    if s["kind"] == "aroll" or not os.path.exists(f):
        ledger["segments"].append({"id": s["id"], "t": s["t"], "t1": s["t1"], "used": False, "why": s.get("why", "")})
        continue
    t0, t1 = s["t"], min(FILM_DUR, s["t1"])
    inputs += ["-i", f]
    fc.append(f"[{k}:v]tpad=stop_mode=clone:stop_duration=0.15,setpts=PTS-STARTPTS+{t0:.3f}/TB[b{k}]")   # never a one-frame gap at the end
    fc.append(f"{cur}[b{k}]overlay=0:0:eof_action=pass:enable='between(t,{t0 - 0.004:.3f},{t1 + 0.004:.3f})'[v{k}]")   # boundaries overlap by a hair: a frame time that lands exactly on a cut never falls between two windows (it showed one A-roll frame at 54.70)
    cur = f"[v{k}]"
    ledger["segments"].append({"id": s["id"], "t": t0, "t1": t1, "used": True, "src": s.get("src") or s.get("ai"), "why": s.get("why", "")})
    k += 1

# ---- V3: colour grade (Tal 2026-12-10: "NAS-daily look": S-curve contrast, saturation ~1.2, slightly warm), on the
# pictures only: key lines, titles and captions are laid on after it so the type stays pure white / gold.
if spec.get("grade"):
    fc.append(f"{cur}{spec['grade']}[vgr]"); cur = "[vgr]"
# ---- V3: whip pans on punch-ins - a real directional blur on the composited frames around the cut
for n_, wv in enumerate(spec.get("whips", [])):
    fc.append(f"{cur}dblur=angle={wv.get('angle', 0)}:radius={wv.get('radius', 70)}:enable='between(t,{wv['t'] - 0.08:.3f},{wv['t'] + 0.07:.3f})'[wh{n_}]")
    cur = f"[wh{n_}]"
# ---- V3: white flash (2-3 frames up, ~8 down) on chapter turns (Alliance reel)
for n_, tc in enumerate(spec.get("flashes", [])):
    inputs += ["-f", "lavfi", "-t", "0.45", "-i", "color=c=white:s=1080x1920:r=30"]
    fc.append(f"[{k}:v]format=rgba,fade=t=in:st=0:d=0.08:alpha=1,fade=t=out:st=0.1:d=0.3:alpha=1,setpts=PTS-STARTPTS+{max(0, tc - 0.08):.3f}/TB[fl{k}]")
    fc.append(f"{cur}[fl{k}]overlay=0:0:eof_action=pass:format=auto[v{k}]"); cur = f"[v{k}]"; k += 1
# ---- V3: paper wipe - a torn parchment sheet sweeps across and hides the cut
def make_paperwipe(f, n=14):
    if os.path.exists(f):
        return
    tmp = f + "_frames"; os.makedirs(tmp, exist_ok=True)
    import random
    rnd = random.Random(4)
    paper = Image.open("A:/CLAUDE WORK/studio-data/iman-broll/bg/parchment.png").convert("RGB").resize((1500, 1920))
    m = Image.new("L", (1500, 1920), 0)
    pts = [(60 + rnd.randint(-40, 40), y) for y in range(0, 1921, 40)] + [(1440 + rnd.randint(-40, 40), y) for y in range(1920, -1, -40)]
    ImageDraw.Draw(m).polygon(pts, fill=255)
    sheet = paper.convert("RGBA"); sheet.putalpha(m)
    shadow = Image.new("RGBA", (1560, 1920), (0, 0, 0, 0)); shadow.paste((0, 0, 0, 110), (30, 0), m.filter(ImageFilter.GaussianBlur(18)))
    for i in range(n):
        a = i / (n - 1)
        a = a * a * (3 - 2 * a)
        x = int(-1560 + a * (1080 + 1560))
        fr = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0))
        fr.alpha_composite(shadow, (x, 0)) if 0 <= x + 1560 and x < 1080 else None
        tmpc = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0))
        tmpc.paste(sheet, (x, 0), sheet)
        fr.alpha_composite(tmpc)
        fr.save(os.path.join(tmp, f"{i:03d}.png"))
    r = sh([FFX, "-v", "error", "-y", "-framerate", "30", "-i", os.path.join(tmp, "%03d.png"), "-c:v", "png", "-pix_fmt", "rgba", f])
    if r.returncode:
        raise SystemExit(r.stderr[-800:])
wipe = os.path.join(SEG, "_paperwipe.mov")
if spec.get("paperwipes"):
    make_paperwipe(wipe)
for tc in spec.get("paperwipes", []):
    inputs += ["-i", wipe]
    fc.append(f"[{k}:v]format=rgba,setpts=PTS-STARTPTS+{max(0, tc - 0.22):.3f}/TB[pw{k}]")
    fc.append(f"{cur}[pw{k}]overlay=0:0:eof_action=pass:format=auto[v{k}]"); cur = f"[v{k}]"; k += 1

# ---- V4: stickers (Tal on V3: "just put a cross") - a PNG that pops in beside him on his real footage
for j, st in enumerate(spec.get("stickers", [])):
    im = Image.open(st["src"]).convert("RGBA")
    kk = st["w"] / im.width
    fp = os.path.join(SEG, f"_sticker{j}.png")
    im.resize((int(im.width * kk), int(im.height * kk)), Image.LANCZOS).save(fp)
    inputs += ["-loop", "1", "-t", f"{st['t1'] - st['t'] + 0.5:.2f}", "-i", fp]
    fc.append(f"[{k}:v]format=rgba,fade=t=in:st=0:d=0.12:alpha=1,setpts=PTS-STARTPTS+{st['t']:.3f}/TB[st{k}]")
    fc.append(f"{cur}[st{k}]overlay=x={st['x']}-w/2:y='{st['y']}-h/2+60*max(0,1-(t-{st['t']:.3f})/0.15)':enable='between(t,{st['t']:.3f},{st['t1']:.3f})'[v{k}]")
    cur = f"[v{k}]"; k += 1
    ledger.setdefault("stickers", []).append(st)

leak = os.path.join(SEG, "_leak.mov")
make_leak(leak)
for tc in spec.get("leaks", []):
    t0 = max(0, tc - 0.32)
    inputs += ["-i", leak]
    fc.append(f"[{k}:v]format=rgba,setpts=PTS-STARTPTS+{t0:.3f}/TB[l{k}]")
    fc.append(f"{cur}[l{k}]overlay=0:0:eof_action=pass:format=auto[v{k}]")
    cur = f"[v{k}]"
    ledger["leaks"].append(round(tc, 3))
    k += 1
# KEY LINES (Dr Jonna V6, Tal's own edit): a small white sentence-case line, then the key words in big Anton caps under it
# (gold for the payoff). The words they carry are left OUT of phrases.json, so a caption never doubles them.
from PIL import ImageFont
FD = "C:/Users/taldo/Downloads/videos to edit/system/assets-fonts/"
def text_png(txt, font, fill, path, stroke):
    w = int(font.getlength(txt)) + 2 * stroke + 40
    h = int(font.size * 1.35) + 2 * stroke + 30
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    sh = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    ImageDraw.Draw(sh).text((20 + stroke, 12 + stroke + 6), txt, font=font, fill=(0, 0, 0, 200))
    sh = sh.filter(ImageFilter.GaussianBlur(9))
    im.alpha_composite(sh)
    ImageDraw.Draw(im).text((20 + stroke, 12 + stroke), txt, font=font, fill=fill, stroke_width=stroke, stroke_fill=(0, 0, 0, 230))
    im.save(path)
    return w, h
fs = ImageFont.truetype("C:/Windows/Fonts/georgiaz.ttf", 58)   # italic serif small line + bold Anton key words (mixed type)
try:
    fs.set_variation_by_name("Bold")
except Exception:
    pass
fb = ImageFont.truetype(FD + "Anton-Regular.ttf", 132)
for j, kl in enumerate(spec.get("keylines", [])):
    capY = spec.get("keyY", 0.68)
    if kl.get("small"):
        f1 = os.path.join(SEG, f"_kl{j}a.png"); w1, h1 = text_png(kl["small"], fs, (255, 255, 255, 255), f1, 3)
        inputs += ["-i", f1]
        fc.append(f"{cur}[{k}:v]overlay=x=(W-w)/2:y={int(1920 * capY - h1 / 2)}:enable='between(t,{kl['t']:.3f},{kl['t1']:.3f})'[v{k}]")
        cur = f"[v{k}]"; k += 1
    f2 = os.path.join(SEG, f"_kl{j}b.png")
    while fb.getlength(kl["big"]) > 960 and fb.size > 70:
        fb = ImageFont.truetype(FD + "Anton-Regular.ttf", fb.size - 6)
    w2, h2 = text_png(kl["big"], fb, (250, 204, 39, 255) if kl.get("gold") else (255, 255, 255, 255), f2, 4)
    fb = ImageFont.truetype(FD + "Anton-Regular.ttf", 132)
    y2 = int(1920 * capY + (62 if kl.get("small") else 0) + (h2 / 2 if kl.get("small") else 0) - h2 / 2)
    inputs += ["-i", f2]
    fc.append(f"{cur}[{k}:v]overlay=x=(W-w)/2:y={y2}:enable='between(t,{kl['bt']:.3f},{kl['t1']:.3f})'[v{k}]")
    cur = f"[v{k}]"; k += 1
    ledger.setdefault("keylines", []).append(kl)
# ---- V3: serif chapter titles at the TOP (Alliance: italic serif line + bold sans line, gold key words). The caption
# band is kept empty while a title shows (Tal: never a top text AND a bottom caption): the windows go to titles.json and
# the chain adds them to inserts.resolved.json as nocap windows before phrase-captions runs.
fti = ImageFont.truetype("C:/Windows/Fonts/georgiai.ttf", 70)
ftb = ImageFont.truetype(FD + "Montserrat.ttf", 104)
try:
    ftb.set_variation_by_name("ExtraBold")
except Exception:
    pass
def title_png(small, big, gold, path):
    gold = {g.lower() for g in gold}
    words = big.split()
    while sum(ftb.getlength(w + " ") for w in words) > 960 and ftb.size > 60:
        globals()["ftb"] = ImageFont.truetype(FD + "Montserrat.ttf", ftb.size - 6)
        try: ftb.set_variation_by_name("ExtraBold")
        except Exception: pass
    wb = int(sum(ftb.getlength(w + " ") for w in words)); ws = int(fti.getlength(small)) if small else 0
    Wd, Hd = max(wb, ws) + 80, 260
    im = Image.new("RGBA", (Wd, Hd), (0, 0, 0, 0))
    shd = Image.new("RGBA", (Wd, Hd), (0, 0, 0, 0)); d2 = ImageDraw.Draw(shd)
    d = ImageDraw.Draw(im)
    y_small, y_big = 10, 92 if small else 40
    for dd, off, col in ((d2, 6, (0, 0, 0, 170)), (d, 0, None)):
        if small:
            dd.text(((Wd - ws) / 2 + off, y_small + off), small, font=fti, fill=col or (255, 255, 255, 255))
        x = (Wd - wb) / 2
        for w in words:
            c = col or ((250, 204, 39, 255) if w.strip(".,!?").lower() in gold else (255, 255, 255, 255))
            dd.text((x + off, y_big + off), w, font=ftb, fill=c, stroke_width=0 if col else 2, stroke_fill=(0, 0, 0, 200))
            x += ftb.getlength(w + " ")
    shd = shd.filter(ImageFilter.GaussianBlur(10))
    out_ = Image.alpha_composite(shd, im); out_.save(path)
    return Wd, Hd
for j, ti in enumerate(spec.get("titles", [])):
    fpng = os.path.join(SEG, f"_title{j}.png")
    wt, ht = title_png(ti.get("small", ""), ti["big"], ti.get("gold", []), fpng)
    inputs += ["-loop", "1", "-t", f"{ti['t1'] - ti['t'] + 0.5:.2f}", "-i", fpng]
    # slides down 40 px and fades in over 0.2 s
    fc.append(f"[{k}:v]format=rgba,fade=t=in:st=0:d=0.18:alpha=1,setpts=PTS-STARTPTS+{ti['t']:.3f}/TB[ti{k}]")
    fc.append(f"{cur}[ti{k}]overlay=x=(W-w)/2:y='{ti.get('y', 300)}-40*max(0,1-(t-{ti['t']:.3f})/0.2)':enable='between(t,{ti['t']:.3f},{ti['t1']:.3f})'[v{k}]")
    cur = f"[v{k}]"; k += 1
    ledger.setdefault("titles", []).append({**ti})
json.dump(spec.get("titles", []), open(os.path.join(P, "titles.json"), "w"), indent=1)
fc.append(f"{cur}format=yuv420p[vout]")

# ---------------------------------------------------------------- audio: voice + SFX + ducked music
fc.append("[0:a]aformat=sample_rates=48000:channel_layouts=stereo,asplit=2[voice][key]")
amix = ["[voice]"]
for j, c in enumerate(spec.get("sfx", [])):
    p, atk, lic = sfx_file(c["id"])
    at = c["t"] - (atk / 1000 if atk <= 350 else 0)
    g = max(-30, min(6, VOICE - 7 - peak_rms(p) + c.get("db", 0)))
    inputs += ["-i", p]
    ms = max(0, int(round(at * 1000)))
    fc.append(f"[{k}:a]aformat=sample_rates=48000:channel_layouts=stereo,volume={g:.1f}dB,adelay={ms}|{ms}[x{j}]")
    amix.append(f"[x{j}]")
    ledger["sfx"].append({"t": c["t"], "id": c["id"], "gainDb": round(g, 1), "licence": lic, "why": c.get("why", "")})
    k += 1
mus = []
for j, m in enumerate(spec.get("music", [])):
    length = m["to"] - m["at"]
    L = lufs(["-ss", str(m["from"]), "-t", f"{length:.2f}", "-i", m["file"]])
    g = VOICE - spec.get("musicUnder", 17) - L
    inputs += ["-ss", str(m["from"]), "-t", f"{length:.3f}", "-i", m["file"]]
    ms = int(round(m["at"] * 1000))
    fc.append(f"[{k}:a]aformat=sample_rates=48000:channel_layouts=stereo,volume={g:.1f}dB,"
              f"afade=t=in:st=0:d={m.get('fadeIn', 0.3)},afade=t=out:st={length - m.get('fadeOut', 0.5):.3f}:d={m.get('fadeOut', 0.5)},"
              f"adelay={ms}|{ms}[m{j}]")
    mus.append(f"[m{j}]")
    ledger["music"].append({"name": m["name"], "file": m["file"], "from": m["from"], "at": m["at"], "to": m["to"],
                            "sectionLUFS": L, "gainDb": round(g, 1), "target": f"voice {VOICE} - {spec.get('musicUnder', 17)} LU, then ducked"})
    k += 1
if mus:
    fc.append(f"{''.join(mus)}amix=inputs={len(mus)}:normalize=0:dropout_transition=0:duration=longest[mb]")
    fc.append("[mb][key]sidechaincompress=threshold=0.015:ratio=5:attack=20:release=380:makeup=1[md]")
    amix.append("[md]")
fc.append(f"{''.join(amix)}amix=inputs={len(amix)}:normalize=0:dropout_transition=0:duration=first[aout]")

script = os.path.join(P, "_review", "broll.ffscript")
os.makedirs(os.path.dirname(script), exist_ok=True)
open(script, "w", encoding="utf-8").write(";\n".join(fc))
cmd = [FFX, "-v", "error", "-y", *inputs, "-/filter_complex", script, "-map", "[vout]", "-map", "[aout]", "-t", f"{FILM_DUR:.3f}",
       "-c:v", "libx264", "-preset", "veryfast", "-crf", "15", "-pix_fmt", "yuv420p", "-color_range", "tv", "-colorspace", "bt709",
       "-color_primaries", "bt709", "-color_trc", "bt709", "-r", "30", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
       "-movflags", "+faststart", out]
r = subprocess.run(cmd, capture_output=True, text=True, cwd=P)
if r.returncode:
    raise SystemExit(r.stderr[-2000:])
od = dur(out)
ledger["output"] = spec["out"]
ledger["outputDur"] = od
json.dump(ledger, open(out + ".json", "w", encoding="utf-8"), indent=1)
used = sum(1 for s in ledger["segments"] if s["used"])
print(f"{used}/{len(spec['segs'])} segments, {len(ledger['leaks'])} leaks, {len(ledger['sfx'])} sfx, {len(mus)} music cues -> {out} "
      f"({od:.2f} s vs film {FILM_DUR:.2f}); voice {VOICE} LUFS")
for m in ledger["music"]:
    print(f"  music {m['name']}: section {m['sectionLUFS']} LUFS -> {m['gainDb']} dB")
