#!/usr/bin/env python
"""premiere-extras.py <slug> : add what export-premiere-xml.py leaves out, so an editor's Premiere timeline matches the
finished render (Tal, 2026-12-21: "send this to a video editor ... in Bangladesh ... he works on Premiere Pro").

Run AFTER export-premiere-xml.py (its fix/check pass rebuilds every video track above V1 as caption lanes, so these
are added on top of the finished XML). Reads projects/<slug>/premiere.json:

  {"music": "premiere/media/<NAME>_MUSIC.wav",        the bed as mixed (music-bed.py --bed-out), on A3/A4 from 0
   "logo": {"width": 170, "y": 190, "shadow": true},   stamp-logo's mark, a full-frame PNG on the top track, film only
   "outro": "projects/_brand/outro2-....mp4"}           his 1-s SA outro, appended to V1 after the last shot

and writes sequence MARKERS for every camera move the XML cannot hold as a plain Scale/Position: build-edit's slow
zooms (z0 -> z1 over a shot: the XML holds z0) and moves.py's whip/push. Each marker says what to keyframe, with the
start and end Scale/Position already worked out. Markers, not keyframes: Premiere's reading of xmeml keyframe times
is not something this laptop can test (no Premiere here), and a wrong keyframe is worse than a clear note.
"""
import json, os, shutil, subprocess, sys, glob
import xml.etree.ElementTree as ET
from urllib.parse import quote

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
ROOT = "C:/Users/taldo/Downloads/videos to edit/system"
W, H, FPS = 1080, 1920, 30
import importlib.util
spec = importlib.util.spec_from_file_location("xp", os.path.join(ROOT, "scripts", "export-premiere-xml.py"))
xp = importlib.util.module_from_spec(spec); spec.loader.exec_module(xp)


def probe(f):
    j = json.loads(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=codec_type,channels:format=duration",
                                   "-of", "json", f], capture_output=True, text=True).stdout)
    return float(j["format"]["duration"]), any(s["codec_type"] == "audio" for s in j["streams"])


def el(tag, text=None, **kw):
    e = ET.Element(tag, kw)
    if text is not None:
        e.text = str(text)
    return e


def rate():
    r = el("rate"); r.append(el("timebase", FPS)); r.append(el("ntsc", "FALSE")); return r


def fileel(fid, path, frames, video=True, audio=False, w=W, h=H):
    f = el("file", id=fid); f.append(el("name", os.path.basename(path)))
    f.append(el("pathurl", "file://localhost/" + quote(path.replace("\\", "/"), safe="/:"))); f.append(rate())
    f.append(el("duration", frames)); m = ET.SubElement(f, "media")
    if video:
        v = ET.SubElement(m, "video"); sc = ET.SubElement(v, "samplecharacteristics"); sc.append(rate())
        sc.append(el("width", w)); sc.append(el("height", h)); sc.append(el("pixelaspectratio", "square"))
    if audio:
        a = ET.SubElement(m, "audio"); sc = ET.SubElement(a, "samplecharacteristics")
        sc.append(el("depth", 16)); sc.append(el("samplerate", 48000)); a.append(el("channelcount", 2))
    return f


def clip(cid, name, st, en, i, dur, fileref, track_index=None):
    c = el("clipitem", id=cid); c.append(el("name", name)); c.append(el("enabled", "TRUE")); c.append(el("duration", dur))
    c.append(rate()); c.append(el("start", st)); c.append(el("end", en)); c.append(el("in", i)); c.append(el("out", i + en - st))
    c.append(fileref)
    if track_index:
        s = ET.SubElement(c, "sourcetrack"); s.append(el("mediatype", "audio")); s.append(el("trackindex", track_index))
    return c


def main(slug):
    P = f"{ROOT}/projects/{slug}"
    cfg = json.load(open(P + "/premiere.json", encoding="utf-8"))
    e = json.load(open(P + "/edit.json", encoding="utf-8"))
    x = glob.glob(P + "/premiere/*.xml")[0]
    media = P + "/premiere/media"
    src = open(x, encoding="utf8").read()
    r = ET.fromstring(src.split("\n", 2)[2]); seq = r.find("sequence")
    if seq.find("marker") is not None or any(c.get("id", "").startswith("x") for c in r.iter("clipitem")):
        sys.exit(f"{x}: extras already added - re-run export-premiere-xml.py first")
    vid, aud = seq.find("media").find("video"), seq.find("media").find("audio")
    v1 = vid.findall("track")[0]
    shots = v1.findall("clipitem")
    film = int(seq.findtext("duration"))                 # frames, before the outro
    end = film
    notes = []

    # 1. OUTRO on V1, after the last shot
    # "outro": "reference" = take it from the last seconds of <NAME>_REFERENCE.mp4 (the finished render, which has
    # passed qa-gate): Frame.io's upload gate refuses a bare 1.8 s silent outro MP4 (it can never meet loudness), and
    # the reference carries the identical frames. Any other value = a path to the outro file itself.
    if cfg.get("outro") == "reference":
        name = os.path.splitext(os.path.basename(x))[0]
        ref = media + f"/{name}_REFERENCE.mp4"
        if os.path.exists(ref):
            os.remove(ref)
        os.link(P + "/" + e["out"].replace("_RAW", "_FULL"), ref)
        rd, _ = probe(ref); rf = int(round(rd * FPS)); n = rf - film
        assert 0 < n < 4 * FPS, f"reference is {rd:.2f}s, film {film / FPS:.2f}s: no outro to take"
        v1.append(clip("x_outro", "SA outro (end of reference)", film, film + n, film, rf, fileel("xfile-ref", ref, rf, audio=True)))
        end = film + n
    elif cfg.get("outro"):
        o = os.path.join(ROOT, cfg["outro"]) if not os.path.isabs(cfg["outro"]) else cfg["outro"]
        dst = media + "/SA_OUTRO.mp4"; shutil.copyfile(o, dst)
        d, _ = probe(dst); n = int(round(d * FPS))
        v1.append(clip("x_outro", "SA_OUTRO.mp4", film, film + n, 0, n, fileel("xfile-outro", dst, n)))
        end = film + n

    # 2. LOGO: a full-frame PNG, the same mark stamp-logo draws, over the film only (never on the outro)
    if cfg.get("logo"):
        from PIL import Image, ImageFilter
        L = cfg["logo"]; im = Image.open(os.path.join(ROOT, "..", "assets", "brand", "social-accords-logo.png")).convert("RGBA")
        w = int(round(L.get("width", 260))); im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS); pad = 0
        if L.get("shadow"):
            pad = max(6, round(im.width * 0.08))
            halo = Image.new("RGBA", (im.width + 2 * pad, im.height + 2 * pad), (0, 0, 0, 0))
            a = im.split()[3].point(lambda v: min(255, v * 2))
            blk = Image.new("RGBA", im.size, (0, 0, 0, 255)); blk.putalpha(a); halo.paste(blk, (pad, pad), blk)
            halo = halo.filter(ImageFilter.GaussianBlur(pad / 2)); halo.putalpha(halo.split()[3].point(lambda v: round(v * 0.75)))
            halo.alpha_composite(im, (pad, pad)); im = halo
        canvas = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        canvas.alpha_composite(im, (W - im.width - 44 + pad, int(L.get("y", 96)) - pad))
        dst = media + "/SA_LOGO.png"; canvas.save(dst)
        t = ET.SubElement(vid, "track")
        t.append(clip("x_logo", "SA_LOGO.png", 0, film, 0, film, fileel("xfile-logo", dst, film)))

    # 3. MUSIC on A3/A4: the bed exactly as mixed in the render, from 0 to the end of the outro
    if cfg.get("music"):
        m = P + "/" + cfg["music"]; d, _ = probe(m); n = min(end, int(d * FPS))
        ref = fileel("xfile-music", m, int(d * FPS), video=False, audio=True)
        for ch in (1, 2):
            t = ET.SubElement(aud, "track")
            t.append(clip(f"x_music_{ch}", os.path.basename(m), 0, n, 0, int(d * FPS),
                          ref if ch == 1 else el("file", id="xfile-music"), track_index=ch))
            t.append(el("outputchannelindex", ch))

    # 4. MARKERS for the moves the XML holds only as a still frame
    starts = {int(c.get("id")[1:]): int(c.findtext("start")) for c in shots if c.get("id", "v").startswith("v")}
    ends = {int(c.get("id")[1:]): int(c.findtext("end")) for c in shots if c.get("id", "v").startswith("v")}
    beats = e["beats"]
    def tc(f):
        s = f / FPS; return f"{int(s // 60)}:{s % 60:05.2f}"
    for n, b in enumerate(beats, 1):
        push = (b[6] if len(b) > 6 else None) or {}
        z = push.get("z")
        if z and abs(z[1] - z[0]) > 1e-6 and n in starts:
            info = xp.probe[xp.full(b[0])]
            s0, h0, v0 = xp.motion(info, b[3], dict(push, z=[z[0]]))
            s1, h1, v1_ = xp.motion(info, b[3], dict(push, z=[z[1]]))
            notes.append((starts[n], ends[n], f"SLOW ZOOM shot {n}",
                          f"Keyframe Scale {s0}% -> {s1}% from {tc(starts[n])} to {tc(ends[n])} (linear). "
                          f"Position stays near centre ({h0:+.3f},{v0:+.3f}) -> ({h1:+.3f},{v1_:+.3f}) of frame."))
    for mv in e.get("moves", []):
        n = mv["beat"] + 1
        if n not in starts:
            continue
        if mv["kind"] == "whip":
            fr = int(round(mv.get("dur", 0.3) * FPS)); side = "RIGHT" if mv.get("from") == "right" else "LEFT"
            notes.append((starts[n], starts[n] + fr, f"WHIP PAN IN shot {n}",
                          f"The film opens with a whip pan: the first shot slides in from the {side} over {fr} frames "
                          f"({mv.get('dur', 0.3)}s) with heavy horizontal motion blur (camera moves left to right). "
                          f"Keyframe Position x from {'+' if side == 'RIGHT' else '-'}90% of frame width to 0, plus "
                          f"Directional Blur, or use a whip-pan transition preset."))
        elif mv["kind"] == "push":
            path = mv["path"]; z0, z1 = mv.get("z0", 1.0), mv.get("z1", 1.0)
            pts = "; ".join(f"{tc(starts[n] + round(p[0] * FPS))} aim x {p[1]:.2f} y {p[2]:.2f}" for p in path)
            notes.append((starts[n], starts[n] + round(path[-1][0] * FPS), f"CAMERA MOVE shot {n}",
                          f"Extra push on top of the shot's framing: zoom x{z0} -> x{z1} (multiply the Scale), and the "
                          f"frame's centre follows these points (fractions of the frame, 0,0 = top left): {pts}. "
                          f"Ease between points."))
    for st, en, name, comment in sorted(notes):
        mk = el("marker"); mk.append(el("name", name)); mk.append(el("comment", comment))
        mk.append(el("in", st)); mk.append(el("out", en)); seq.insert(list(seq).index(seq.find("media")), mk)

    seq.find("duration").text = str(end)
    open(x, "w", encoding="utf8").write('<?xml version="1.0" encoding="UTF-8"?>\n<!DOCTYPE xmeml>\n' + ET.tostring(r, encoding="unicode") + "\n")
    json.dump([{"at": tc(s), "to": tc(t), "what": n, "how": c} for s, t, n, c in sorted(notes)],
              open(P + "/premiere/moves.json", "w", encoding="utf-8"), indent=1)
    print(f"{os.path.basename(x)}: film {film / FPS:.2f}s + outro -> {end / FPS:.2f}s, logo {bool(cfg.get('logo'))}, "
          f"music {bool(cfg.get('music'))}, {len(notes)} move markers")


if __name__ == "__main__":
    for s in sys.argv[1:]:
        main(s)
