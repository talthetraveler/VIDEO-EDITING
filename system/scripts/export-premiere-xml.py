#!/usr/bin/env python
"""ONE EDIT -> A PREMIERE PRO TIMELINE (FCP7 XML) + ITS CAPTIONS (.srt), POINTING AT THE ORIGINALS.

Tal, 2026-11-17: "can u give me all xml files for premiere pro". Premiere Pro (2026 included) imports Final Cut Pro 7
XML (File > Import, pick the .xml): every shot lands on the timeline at its real in and out on the ORIGINAL clip, so he
can re-cut, re-grade or re-mix any of them himself.

    PYTHONUTF8=1 python scripts/export-premiere-xml.py <slug> [<slug> ...]

Needs `node scripts/probe-originals.mjs <slug>` first (each original's frame rate, size and rotation).
Writes projects/<slug>/premiere/<NAME>.xml and <NAME>.srt.

What is in the timeline:
- V1: every shot, source in/out exactly as the render cut it (lengths read from the rendered beat files).
- A1/A2: the sound under each shot, from the clip the render used (a beat that borrows another camera's sound
  - "audio": {id, at} - gets that clip on the audio track).
- Motion > Scale/Position: the 9:16 crop and any punch-in, converted from build-edit's framing (cover-fill,
  crop from the top at xc, zoom z at x/y). Checked by arithmetic, not inside Premiere: nudge if a shot sits off.
- Captions: the .srt, same text and times as the preview (File > Import, drag onto the timeline as a caption track).
  The end line is the last caption.
What is NOT in it: the denoise and per-shot loudness, the boosts, the voice isolation, the caption LOOK (Premiere
draws .srt captions in its own style), and INST's flash / photo pop-ups. Those live only in the rendered preview.

2026-11-18 fixes (found before the editor opened them): clipitems now use the SEQUENCE rate (30) with in/out converted -
xmeml reads start/end/in/out in the clipitem's own rate, so 60/120/48 fps sources were landing at the wrong length - and
the caption PNGs live in media/ too.
Media: every clip points at <export folder>/media/<original file name>. Put the originals from Frame.io in a folder
called "media" beside the .xml and Premiere links them on import. Anywhere else: Premiere asks once ("Link Media"),
point it at one file and it finds the rest in the same folder.
"""
import glob, json, os, subprocess, sys
from urllib.parse import quote
from xml.sax.saxutils import escape

ROOT = "C:/Users/taldo/Downloads/videos to edit/system"
CACHE = ROOT + "/projects/_frameio/cache"
probe = json.load(open(CACHE + "/original-probe.json", encoding="utf-8"))
prox = os.listdir(CACHE + "/proxies")
W, H, FPS = 1080, 1920, 30


def full(i):
    m = [f for f in prox if f.startswith(i)]
    return m[0][:-4] if m else i


def dur(f):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f],
                                capture_output=True, text=True).stdout.strip())


def rate(fps):
    """xmeml <rate>: integer timebase + ntsc flag (29.97 -> 30 TRUE, 59.94 -> 60 TRUE, 25 -> 25 FALSE)."""
    tb = round(fps)
    ntsc = abs(fps - tb) > 0.01
    return tb, ntsc, (tb * 1000 / 1001 if ntsc else tb)


def rate_xml(tb, ntsc):
    return f"<rate><timebase>{tb}</timebase><ntsc>{'TRUE' if ntsc else 'FALSE'}</ntsc></rate>"


def ts(t):
    h, r = divmod(max(0.0, t), 3600); m, s = divmod(r, 60)
    return f"{int(h):02d}:{int(m):02d}:{int(s):02d},{int(round((s - int(s)) * 1000)):03d}".replace(",1000", ",999")


def motion(info, xc, push):
    """build-edit (vertical, autoFrame false): scale to COVER 1080x1920, crop x=(iw-1080)*xc, y=0, then zoompan z at
    focus (fx, fy) clamped inside the frame. Returns Premiere scale (% of native) and centre (fraction of frame)."""
    sw, sh = info["width"], info["height"]
    if abs(info.get("rotation", 0)) in (90, 270):
        sw, sh = sh, sw
    s = max(W / sw, H / sh)
    ws, hs = sw * s, sh * s
    left = (ws - W) * xc
    z = (push.get("z") or [1.0])[0]
    fx, fy = push.get("x", 0.5), push.get("y", 0.5)
    vw, vh = W / z, H / z
    zx = max(0.0, min(W - vw, W * fx - vw / 2))
    zy = max(0.0, min(H - vh, H * fy - vh / 2))
    cx = (ws / 2 - left - zx) * z          # where the source's centre lands, in sequence pixels
    cy = (hs / 2 - 0 - zy) * z
    return round(s * z * 100, 3), round((cx - W / 2) / W, 5), round((cy - H / 2) / H, 5)


def export(slug):
    P = f"{ROOT}/projects/{slug}"
    e = json.load(open(P + "/edit.json", encoding="utf-8"))
    bd = sorted(glob.glob(P + "/beats_*"), key=os.path.getmtime)
    bd = bd[-1] if bd else None   # no beat files (cleared after delivery): lengths come from the edit, out - in
    name = os.path.splitext(e["out"])[0].replace("_RAW", "")
    out = P + "/premiere"
    os.makedirs(out, exist_ok=True)

    files, vclips, aclips, warn = {}, [], [], []
    pos = 0  # sequence frames

    def fileref(fid, kind):
        info = probe.get(fid)
        if not info:
            sys.exit(f"{slug}: {fid[:8]} not probed - run node scripts/probe-originals.mjs {slug}")
        key = f"file-{fid[:8]}"
        if key in files:
            return f'<file id="{key}"/>', info
        tb, ntsc, real = rate(info["fps"])
        sw, sh = info["width"], info["height"]
        if abs(info.get("rotation", 0)) in (90, 270):
            sw, sh = sh, sw
        frames = int(round(info["duration"] * real))
        ch = max(1, info.get("audio_channels") or 2)
        body = (f'<file id="{key}"><name>{escape(info["name"])}</name>'
                f'<pathurl>file://localhost/{quote(out + "/media/" + info["name"], safe="/:")}</pathurl>{rate_xml(tb, ntsc)}<duration>{frames}</duration>'
                f'<media><video><samplecharacteristics>{rate_xml(tb, ntsc)}<width>{sw}</width><height>{sh}</height>'
                f'<pixelaspectratio>square</pixelaspectratio></samplecharacteristics></video>'
                f'<audio><samplecharacteristics><depth>16</depth><samplerate>{info.get("audio_rate", 48000)}</samplerate>'
                f'</samplecharacteristics><channelcount>{ch}</channelcount></audio></media></file>')
        files[key] = 1
        return body, info

    for n, b in enumerate(e["beats"], 1):
        cid, ss, to, xc = b[0], b[1], b[2], b[3]
        push = (b[6] if len(b) > 6 else None) or {}
        if cid == "CARD":
            warn.append(f"beat {n}: a title card - not exported"); continue
        if push.get("speed", 1) != 1:
            warn.append(f"beat {n}: slow motion x{push['speed']} - exported at normal speed")
        if push.get("pop"):
            warn.append(f"beat {n}: photo pop-up {push['pop']} - not in the XML (drawn by polaroid-fx)")
        d = dur(f"{bd}/{n:02d}.mp4") if bd else round((to - ss) / push.get("speed", 1), 3)
        L = int(round(d * FPS))
        fid = full(cid)
        fx, info = fileref(fid, "v")
        tb, ntsc, real = rate(info["fps"])
        sin, sout = int(round(ss * FPS)), int(round(ss * FPS)) + L   # clipitem frames are SEQUENCE frames (30)
        scale, hx, vy = motion(info, xc, push)
        why = escape((b[4] or "")[:120])
        vclips.append(
            f'<clipitem id="v{n}"><name>{escape(info["name"])}</name><enabled>TRUE</enabled><duration>{int(info["duration"] * FPS)}</duration>'
            f'{rate_xml(FPS, False)}<start>{pos}</start><end>{pos + L}</end><in>{sin}</in><out>{sout}</out>{fx}'
            f'<filter><effect><name>Basic Motion</name><effectid>basic</effectid><effectcategory>motion</effectcategory>'
            f'<effecttype>motion</effecttype><mediatype>video</mediatype>'
            f'<parameter authoringApp="PremierePro"><parameterid>scale</parameterid><name>Scale</name><valuemin>0</valuemin><valuemax>1000</valuemax><value>{scale}</value></parameter>'
            f'<parameter authoringApp="PremierePro"><parameterid>center</parameterid><name>Center</name><value><horiz>{hx}</horiz><vert>{vy}</vert></value></parameter>'
            f'</effect></filter>'
            f'<comments><mastercomment1>{why}</mastercomment1></comments></clipitem>')
        a = push.get("audio") or {}
        aid = full(a["id"]) if a.get("id") else fid
        afx, ainfo = fileref(aid, "a")
        atb, antsc, areal = rate(ainfo["fps"])
        at = a.get("at", ss)
        ain = int(round(at * FPS))
        aout = ain + L
        for ch in (1, 2):
            aclips.append((ch, f'<clipitem id="a{n}_{ch}"><name>{escape(ainfo["name"])}</name><enabled>TRUE</enabled>'
                               f'<duration>{int(ainfo["duration"] * FPS)}</duration>{rate_xml(FPS, False)}'
                               f'<start>{pos}</start><end>{pos + L}</end><in>{ain}</in><out>{aout}</out>{afx}'
                               f'<sourcetrack><mediatype>audio</mediatype><trackindex>{ch}</trackindex></sourcetrack></clipitem>'))
        pos += L

    # files are declared in full on first use only; make sure the audio tracks never hold the first declaration
    # of a file that the video track also uses (Premiere reads tracks in order, video first) - they cannot, since
    # video is built first and every video clip's file is declared there.
    # CAPTIONS ON V2, in the preview's own look (Tal, 2026-11-17: "what about captions" - the .srt alone loses the
    # look). Each caption is a full-frame 1080x1920 transparent PNG with the text already where the preview puts it,
    # so Premiere needs no position or scale; the editor can retime, delete or retype any of them.
    cues = json.load(open(P + "/cues.json", encoding="utf-8"))["cues"]
    capdir = f"{out}/media"   # beside the originals: ONE Locate in Link Media finds everything
    os.makedirs(capdir, exist_ok=True)
    for f in glob.glob(capdir + "/*.png"):
        os.remove(f)
    cfgcap = e.get("captionStyle") if e.get("captionStyle") == "classic" else "tal"
    size, capy = e.get("capSize", 52), e.get("capY", 0.68)
    maxw = int(2 * 930 * 0.92) if cfgcap == "classic" else 1000
    # THE PREVIEW'S OWN CAPTION IMAGES (2026-12-21, Sivan V3 for an editor in Premiere): phrase-captions.py keeps every
    # cue's rendered PNG ("file") and its place ("y", "x"), so the timeline gets the exact look of the preview - the md
    # yellow, the pops - instead of a lookalike re-drawn in a default style. Only cues without one are drawn here.
    own = lambda c: bool(c.get("file")) and os.path.exists(c["file"])
    talk = [c for c in cues if c.get("src") != "endText" and not own(c)]
    tmp = capdir + "/_raw"
    os.makedirs(tmp, exist_ok=True)
    meta = json.loads(subprocess.run(["python", ROOT + "/scripts/render-caption.py", tmp, str(maxw), str(size)],
                                     input=json.dumps([{"text": c["text"], "style": cfgcap, "keepcase": True} for c in talk]).encode("utf-8"),
                                     capture_output=True).stdout.decode("utf-8").strip()) if talk else []
    from PIL import Image, ImageDraw, ImageFont
    vcap = []
    for k, c in enumerate(sorted(cues, key=lambda c: c["at"]), 1):
        canvas = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        if own(c):
            im = Image.open(c["file"]).convert("RGBA")
            x0 = (W - im.width) // 2 if c.get("x") is None else int(round(c["x"]))
            y0 = int(c.get("y", H * capy - im.height / 2))
            canvas.alpha_composite(im, (x0 & ~1, y0 & ~1))   # ffmpeg's overlay on yuv420 snaps x/y down to even: match it
        elif c.get("src") == "endText":
            ef = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", 46)
            px, py = 20, 11
            boxes = [(ef.getlength(t), t) for t in c["text"].split(" / ")]
            lh = 46 + 2 * py + 6
            im = Image.new("RGBA", (W, lh * len(boxes) + 8), (0, 0, 0, 0)); dr = ImageDraw.Draw(im)
            for j, (w, t) in enumerate(boxes):
                x0 = (W - w) / 2 - px
                dr.rounded_rectangle([x0, j * lh, x0 + w + 2 * px, j * lh + lh + 4], radius=14, fill=(0, 0, 0, 255))
                dr.text(((W - w) / 2, j * lh + py + 2), t, font=ef, fill=(255, 255, 255, 255))
            canvas.alpha_composite(im, (0, c.get("y", e.get("endTextY", 190))))
        else:
            m = meta[talk.index(c)]
            im = Image.open(m["file"]).convert("RGBA")
            canvas.alpha_composite(im, ((W - im.width) // 2, round(H * capy - im.height / 2)))
        fn = f"cap_{k:03d}.png"
        canvas.save(f"{capdir}/{fn}")
        a, z = int(round(c["at"] * FPS)), int(round(c["to"] * FPS))
        if z <= a:
            continue
        fid = f"capfile-{k}"
        vcap.append(f'<clipitem id="c{k}"><name>{escape(c["text"][:60])}</name><enabled>TRUE</enabled><duration>{z - a}</duration>'
                    f'{rate_xml(FPS, False)}<start>{a}</start><end>{z}</end><in>0</in><out>{z - a}</out>'
                    f'<file id="{fid}"><name>{fn}</name><pathurl>file://localhost/{quote(capdir + "/" + fn, safe="/:")}</pathurl>'
                    f'{rate_xml(FPS, False)}<duration>{z - a}</duration><media><video><samplecharacteristics>{rate_xml(FPS, False)}'
                    f'<width>{W}</width><height>{H}</height><pixelaspectratio>square</pixelaspectratio></samplecharacteristics>'
                    f'</video></media></file></clipitem>')
    import shutil
    shutil.rmtree(tmp, ignore_errors=True)
    tracks_a = "".join(f'<track>{"".join(x for c, x in aclips if c == ch)}<outputchannelindex>{ch}</outputchannelindex></track>'
                       for ch in (1, 2))
    seq = (f'<?xml version="1.0" encoding="UTF-8"?>\n<!DOCTYPE xmeml>\n<xmeml version="5"><sequence id="seq-{slug}">'
           f'<name>{escape(name)}</name><duration>{pos}</duration>{rate_xml(FPS, False)}'
           f'<timecode>{rate_xml(FPS, False)}<string>00:00:00:00</string><frame>0</frame><displayformat>NDF</displayformat></timecode>'
           f'<media><video><format><samplecharacteristics>{rate_xml(FPS, False)}<width>{W}</width><height>{H}</height>'
           f'<pixelaspectratio>square</pixelaspectratio><fielddominance>none</fielddominance></samplecharacteristics></format>'
           f'<track>{"".join(vclips)}</track><track>{"".join(vcap)}</track></video>'
           f'<audio><numOutputChannels>2</numOutputChannels><format><samplecharacteristics><depth>16</depth>'
           f'<samplerate>48000</samplerate></samplecharacteristics></format>{tracks_a}</audio></media></sequence></xmeml>\n')
    open(f"{out}/{name}.xml", "w", encoding="utf-8").write(seq)
    # overlapping captions (the end text over the last line) -> their own track; then the structural check
    subprocess.run([sys.executable, os.path.dirname(os.path.abspath(__file__)) + "/premiere-xml-fix.py", slug], cwd=ROOT, check=True)
    subprocess.run([sys.executable, os.path.dirname(os.path.abspath(__file__)) + "/premiere-xml-check.py", slug], cwd=ROOT, check=True)

    srt = []
    for k, c in enumerate(sorted(cues, key=lambda c: c["at"]), 1):
        srt.append(f"{k}\n{ts(c['at'])} --> {ts(c['to'])}\n{c['text'].replace(' / ', chr(10))}\n")
    open(f"{out}/{name}.srt", "w", encoding="utf-8").write("\n".join(srt))
    rendered = pos / FPS
    print(f"{slug}: {len(vclips)} shots, {rendered:.2f}s, {len(files)} source clips, {len(cues)} captions -> {out}/{name}.xml")
    for w in warn:
        print("   note:", w)
    return name, sorted({probe[k]["name"] for k in probe if f"file-{k[:8]}" in files})


if __name__ == "__main__":
    for s in sys.argv[1:]:
        export(s)
