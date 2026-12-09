"""ffprobe and ffmpeg wrappers. Source files are only ever read."""
import hashlib
import json
import os
import shutil
import subprocess

import numpy as np

from . import config

NOWIN = 0x08000000 if os.name == "nt" else 0


def run(cmd, **k):
    return subprocess.run(cmd, stdin=subprocess.DEVNULL, creationflags=NOWIN, **k)


def probe(path):
    r = run(["ffprobe", "-v", "error", "-show_entries",
             "format=duration:stream=codec_type,codec_name,width,height,r_frame_rate,color_transfer"
             ":stream_side_data=rotation:stream_tags=rotate",
             "-of", "json", str(path)], capture_output=True, text=True)
    if r.returncode:
        raise RuntimeError(f"ffprobe failed: {r.stderr[:200]}")
    d = json.loads(r.stdout)
    v = next((s for s in d.get("streams", []) if s.get("codec_type") == "video"), None)
    a = any(s.get("codec_type") == "audio" for s in d.get("streams", []))
    out = {"dur": float(d.get("format", {}).get("duration") or 0), "has_audio": int(a)}
    if v:
        w, h = v.get("width", 0), v.get("height", 0)
        rot = 0
        for sd in v.get("side_data_list", []) or []:
            rot = int(sd.get("rotation", 0) or 0)
        rot = int((v.get("tags") or {}).get("rotate", rot) or rot)
        if abs(rot) % 180 == 90:
            w, h = h, w
        num, _, den = (v.get("r_frame_rate") or "0/1").partition("/")
        fps = float(num) / float(den or 1) if float(den or 1) else 0
        out.update(width=w, height=h, fps=fps,
                   orientation="vertical" if h > w else ("square" if h == w else "horizontal"),
                   hdr=int(v.get("color_transfer") in ("arib-std-b67", "smpte2084")),
                   codec=v.get("codec_name"))
    return out


def quick_hash(path):
    """Name, size and the first and last megabyte: fast on 4K files, changes when a file changes."""
    st = os.stat(path)
    h = hashlib.sha1(f"{os.path.basename(path)}|{st.st_size}".encode())
    with open(path, "rb") as f:
        h.update(f.read(1 << 20))
        if st.st_size > (1 << 21):
            f.seek(-(1 << 20), 2)
            h.update(f.read(1 << 20))
    return h.hexdigest()


def frames(path, fps=2.0, size=224, start=None, dur=None, hw=True):
    """Decode a source to (times, uint8 NHWC) at low res. Square centre crop for the embedder."""
    vf = f"fps={fps},scale={size}:{size}:force_original_aspect_ratio=increase,crop={size}:{size}"
    for use_hw in ([True, False] if hw else [False]):
        cmd = ["ffmpeg", "-v", "error", "-threads", config.FFMPEG_THREADS]
        if use_hw:
            cmd += ["-hwaccel", "cuda"]
        if start is not None:
            cmd += ["-ss", f"{start:.3f}"]
        cmd += ["-i", str(path)]
        if dur is not None:
            cmd += ["-t", f"{dur:.3f}"]
        cmd += ["-an", "-vf", vf, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"]
        r = run(cmd, capture_output=True)
        n = len(r.stdout) // (size * size * 3)
        if n:
            a = np.frombuffer(r.stdout[:n * size * size * 3], np.uint8).reshape(n, size, size, 3)
            t = (start or 0) + np.arange(n) / fps + 0.5 / fps
            return t, a
    return np.zeros(0), np.zeros((0, size, size, 3), np.uint8)


def frame_at(path, t, width=480):
    """One RGB frame at time t."""
    r = run(["ffmpeg", "-v", "error", "-threads", config.FFMPEG_THREADS, "-ss", f"{max(t, 0):.3f}",
             "-i", str(path), "-frames:v", "1", "-vf", f"scale={width}:-2", "-f", "image2pipe",
             "-vcodec", "bmp", "-"], capture_output=True)
    if not r.stdout:
        return None
    import cv2
    im = cv2.imdecode(np.frombuffer(r.stdout, np.uint8), cv2.IMREAD_COLOR)
    return None if im is None else im[:, :, ::-1]


def audio16k(path, out, start=None, dur=None):
    cmd = ["ffmpeg", "-y", "-v", "error", "-threads", config.FFMPEG_THREADS]
    if start is not None:
        cmd += ["-ss", f"{start:.3f}"]
    cmd += ["-i", str(path)]
    if dur is not None:
        cmd += ["-t", f"{dur:.3f}"]
    cmd += ["-vn", "-ac", "1", "-ar", "16000", str(out)]
    return run(cmd, capture_output=True).returncode == 0


def loudness(path):
    r = run(["ffmpeg", "-hide_banner", "-i", str(path), "-af", "ebur128=framelog=quiet", "-f", "null", "-"],
            capture_output=True, text=True, encoding="utf-8", errors="replace")
    for ln in r.stderr.splitlines()[::-1]:
        if ln.strip().startswith("I:"):
            return float(ln.split()[1])
    return None


def free_c_gb():
    return shutil.disk_usage("C:\\").free / 2 ** 30
