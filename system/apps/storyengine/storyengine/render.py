"""Timeline to MP4 with ffmpeg: each shot trimmed, reframed and tone-mapped, then joined.

Never stretches: a shot shorter than its slot needs an explicit fit of freeze or slow.
"""
from pathlib import Path

import numpy as np

from . import config, media, store

HDR_TM = ("zscale=t=linear:npl=100,format=gbrpf32le,zscale=p=bt709,tonemap=hable:desat=0,"
          "zscale=t=bt709:m=bt709:r=tv,format=yuv420p,")


def face_x(path, t):
    """Horizontal centre of the largest face, as a 0-1 fraction, or None."""
    import cv2
    f = media.frame_at(path, t, width=640)
    if f is None:
        return None
    gray = cv2.cvtColor(f, cv2.COLOR_RGB2GRAY)
    det = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
    faces = det.detectMultiScale(gray, 1.2, 6, minSize=(40, 40))
    if len(faces) == 0:
        return None
    x, _, w, _ = max(faces, key=lambda r: r[2] * r[3])
    return float((x + w / 2) / f.shape[1])


def geometry(src_w, src_h, W, H, picture, focus):
    """Filter text placing the source in the frame, inside the reference's picture area."""
    px0, py0, px1, py1 = picture or (0, 0, 1, 1)
    pw, ph = int(round((px1 - px0) * W / 2) * 2), int(round((py1 - py0) * H / 2) * 2)
    scale = max(pw / src_w, ph / src_h)
    sw, sh = int(np.ceil(src_w * scale / 2) * 2), int(np.ceil(src_h * scale / 2) * 2)
    cx = int(np.clip((focus if focus is not None else 0.5) * sw - pw / 2, 0, sw - pw))
    vf = f"scale={sw}:{sh},crop={pw}:{ph}:{cx}:{(sh - ph) // 2}"
    if (pw, ph) != (W, H):
        vf += f",pad={W}:{H}:{int(px0 * W)}:{int(py0 * H)}:black"
    return vf


def shot(item, W, H, fps, picture, out):
    need = item["tl_end"] - item["tl_start"]
    if "path" not in item:
        cmd = ["ffmpeg", "-y", "-v", "error", "-f", "lavfi", "-i", f"color=c=black:s={W}x{H}:r={fps}", "-t", f"{need:.3f}"]
    else:
        p = media.probe(item["path"])
        have = item["source_end"] - item["source_start"]
        fit = item.get("fit")
        if have + 0.05 < need and fit not in ("freeze", "slow"):
            raise ValueError(f"{item['slot']}: {have:.2f} s of source for a {need:.2f} s slot and no fit chosen")
        focus = item.get("focus")
        if focus is None and p["width"] / p["height"] > (W / H) * 1.1:
            focus = face_x(item["path"], (item["source_start"] + item["source_end"]) / 2)
        vf = (HDR_TM if p.get("hdr") else "") + f"fps={fps}," + geometry(p["width"], p["height"], W, H, picture, focus)
        if have + 0.05 < need:
            vf += (f",setpts={need / have:.4f}*PTS" if fit == "slow"
                   else f",tpad=stop_mode=clone:stop_duration={need - have:.3f}")
        vf += ",format=yuv420p"
        cmd = ["ffmpeg", "-y", "-v", "error", "-threads", config.FFMPEG_THREADS, "-ss", f"{item['source_start']:.3f}",
               "-i", item["path"], "-t", f"{need:.3f}", "-an", "-vf", vf]
    cmd += ["-r", str(fps), "-c:v", "libx264", "-preset", "veryfast", "-crf", "23", "-pix_fmt", "yuv420p",
            "-color_range", "tv", "-an", str(out)]
    r = media.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode:
        raise RuntimeError(f"{item['slot']}: {r.stderr[-300:]}")


def render(tl, out, size=None, audio=None):
    """audio: path of a finished mix, or None for a silent video."""
    W, H = size or config.PREVIEW_SIZE
    fps = tl.get("fps", 30)
    out = Path(out)
    work = out.parent / f"_{out.stem}_shots"
    work.mkdir(parents=True, exist_ok=True)
    listing = []
    for i, item in enumerate(tl["video"]):
        f = work / f"{i:03d}.mp4"
        shot(item, W, H, fps, tl.get("picture"), f)
        listing.append(f"file '{f.as_posix()}'")
    lst = work / "list.txt"
    lst.write_text("\n".join(listing), encoding="utf-8")
    silent = work / "joined.mp4"
    media.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", str(lst), "-c", "copy", str(silent)],
              check=True, capture_output=True)
    if audio:
        media.run(["ffmpeg", "-y", "-v", "error", "-i", str(silent), "-i", str(audio), "-map", "0:v", "-map", "1:a",
                   "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-shortest", str(out)], check=True, capture_output=True)
    else:
        silent.replace(out)
    for f in work.glob("*"):
        f.unlink()
    work.rmdir()
    return str(out)
