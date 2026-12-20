# MOVES - the MD Motivator camera moves, laid on a finished build-edit film BEFORE captions (so text never zooms).
#   python projects/sivan-pov-v2/moves.py   reads edit.json "moves" + "buildOut" (X_BUILD_RAW.mp4), writes X_RAW.mp4
#   and points edit.json "out" at it, so phrase-captions.py captions the moved film
# Tal 2026-12-20: "Look how it zooms in, and like how the camera moves in the intro" (DIbgjrNObxf, DGszM6zOJ1j).
# Measured in those reels: a whip-pan lands on the person in ~0.3 s (motion-blurred), then a FAST push (2-3 frames)
# to a tight face on the reaction; the money moment is one held shot with a slow creep in.
#   {"kind": "whip",  "beat": 0, "dur": 0.30}                       slide in from the left, blurred along the move
#   {"kind": "punch", "beat": n, "at": <clip s>, "z": 1.25, "cx": .5, "cy": .42, "ramp": 3}
#                     from the SOUND clip's time `at` to the end of the beat, eased over `ramp` frames
#   {"kind": "push",  "beat": n, "z0": 1.0, "z1": 1.25, "cx": .5, "cy": .42}   slow, eased, the whole beat
# Beat offsets = the running sum of the beats' lengths (no speed changes in this edit); asserted against the film.
import json, os, subprocess, sys
import numpy as np, cv2

P = os.path.dirname(os.path.abspath(__file__))
cfg = json.load(open(os.path.join(P, "edit.json"), encoding="utf-8"))
src = os.path.join(P, cfg["buildOut"])
OUT = cfg["buildOut"].replace("_BUILD_RAW", "_RAW"); dst = os.path.join(P, OUT)
W, H, FPS = 1080, 1920, 30
beats = cfg["beats"]
offs, t = [], 0.0
for b in beats:
    offs.append(t); t += b[2] - b[1]
dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", src],
                           capture_output=True, text=True).stdout)
assert abs(dur - t) < 0.35, f"beats add up to {t:.2f}s, film is {dur:.2f}s"

def clip0(n):                       # the source time that sits at the start of beat n (the sound clip's, if grafted)
    b = beats[n]; a = (b[6] or {}).get("audio")
    return a["at"] if a else b[1]

ease = lambda x: x * x * (3 - 2 * x)
zoom = {}                           # frame -> (z, cx, cy)
whip = {}                           # frame -> progress 0..1
for m in cfg.get("moves", []):
    n = m["beat"]; f0 = round(offs[n] * FPS); f1 = round((offs[n] + beats[n][2] - beats[n][1]) * FPS)
    if m["kind"] == "whip":
        k = max(1, round(m.get("dur", 0.3) * FPS))
        for i in range(k): whip[f0 + i] = (i + 1) / (k + 1)
    elif m["kind"] == "punch":
        fs = round((offs[n] + m["at"] - clip0(n)) * FPS); r = m.get("ramp", 3)
        for f in range(fs, f1):
            zoom[f] = (1 + (m["z"] - 1) * ease(min(1, (f - fs + 1) / r)), m.get("cx", .5), m.get("cy", .42))
    elif m["kind"] == "push":
        for f in range(f0, f1):
            zoom[f] = (m["z0"] + (m["z1"] - m["z0"]) * ease((f - f0) / max(1, f1 - f0 - 1)), m.get("cx", .5), m.get("cy", .42))

def scale(img, z, cx, cy):
    # zoom about (cx, cy), clamped so the frame stays covered
    x0 = min(max(cx * W - W / (2 * z), 0), W - W / z); y0 = min(max(cy * H - H / (2 * z), 0), H - H / z)
    M = np.float32([[z, 0, -x0 * z], [0, z, -y0 * z]])
    return cv2.warpAffine(img, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)

dec = subprocess.Popen(["ffmpeg", "-v", "error", "-i", src, "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], stdout=subprocess.PIPE)
enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS),
                        "-i", "-", "-i", src, "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "medium", "-crf", "16",
                        "-pix_fmt", "yuv420p", "-color_range", "tv", "-colorspace", "bt709", "-color_primaries", "bt709",
                        "-color_trc", "bt709", "-c:a", "copy", "-movflags", "+faststart", dst], stdin=subprocess.PIPE)
f, nb = 0, W * H * 3
while True:
    buf = dec.stdout.read(nb)
    if len(buf) < nb: break
    img = np.frombuffer(buf, np.uint8).reshape(H, W, 3)
    if f in zoom: img = scale(img, *zoom[f])
    if f in whip:                   # the frame slides in from the left; blur = the distance it travels this frame
        p = ease(whip[f]); prev = ease(whip.get(f - 1, 0)); sx = -(1 - p) * W * 0.9; step = (p - prev) * W * 0.9
        acc = np.zeros_like(img, np.float32)
        for j in range(8):
            M = np.float32([[1, 0, sx - step * j / 8], [0, 1, 0]])
            acc += cv2.warpAffine(img, M, (W, H), borderMode=cv2.BORDER_REFLECT)
        img = (acc / 8).astype(np.uint8)
    enc.stdin.write(img.tobytes()); f += 1
enc.stdin.close(); enc.wait(); dec.wait()
cfg["out"] = OUT
json.dump(cfg, open(os.path.join(P, "edit.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(f"{f} frames, {len(zoom)} zoomed, {len(whip)} whip -> {dst}")
