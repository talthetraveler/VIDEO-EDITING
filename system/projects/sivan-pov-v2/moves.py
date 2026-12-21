# MOVES - the MD Motivator camera moves, laid on a finished build-edit film BEFORE captions (so text never zooms).
#   python projects/sivan-pov-v2/moves.py   reads edit.json "moves" + "buildOut" (X_BUILD_RAW.mp4), writes X_RAW.mp4
#   and points edit.json "out" at it, so phrase-captions.py captions the moved film
# Tal 2026-12-20: "Look how it zooms in, and like how the camera moves in the intro" (DIbgjrNObxf, DGszM6zOJ1j).
# Measured in those reels: a whip-pan lands on the person in ~0.3 s (motion-blurred), then a FAST push (2-3 frames)
# to a tight face on the reaction; the money moment is one held shot with a slow creep in.
#   {"kind": "whip",  "beat": 0, "dur": 0.30}                       slide in from the left, blurred along the move
#   {"kind": "punch", "beat": n, "at": <clip s>, "z": 1.25, "cx": .5, "cy": .42, "ramp": 3}
#                     from the SOUND clip's time `at` to the end of the beat, eased over `ramp` frames
#   {"kind": "push",  "beat": n, "z0": 1.0, "z1": 1.25, "cx": .5, "cy": .42}   slow, eased, the whole beat;
#                     "path": [[film_s, cx, cy], ...] instead of cx/cy to follow a face that moves (measure it on stills)
# Beat offsets = the running sum of the beats' lengths (no speed changes in this edit); asserted against the film.
import json, os, subprocess, sys
import numpy as np, cv2

P = os.path.dirname(os.path.abspath(__file__))
cfg = json.load(open(os.path.join(P, "edit.json"), encoding="utf-8"))
src = os.path.join(P, cfg["buildOut"])
OUT = cfg["buildOut"].replace("_BUILD_RAW", "_RAW"); dst = os.path.join(P, OUT)
W, H, FPS = 1080, 1920, 30
beats = cfg["beats"]
# Beat offsets from the BEAT FILES' OWN FRAME COUNTS, not the edit's durations: build-edit rounds every beat up to
# whole frames, so summed seconds drift 1-2 frames by mid-film and a move ended early left one un-zoomed frame before
# the cut (Sivan V2 2026-12-21, flashes at 10.63 / 14.57 / 50.47).
import glob
BD = sorted(glob.glob(os.path.join(P, "beats_*")), key=os.path.getmtime)[-1]
def nframes(f):
    out = subprocess.run(["ffprobe", "-v", "error", "-count_packets", "-select_streams", "v:0", "-show_entries",
                          "stream=nb_read_packets", "-of", "csv=p=0", f], capture_output=True, text=True).stdout
    return int(out.strip().strip(",").split(",")[0])
counts = [nframes(os.path.join(BD, f"{i + 1:02d}.mp4")) for i in range(len(beats))]
dur = nframes(src) / FPS          # the VIDEO's length; the container runs a little longer with the audio
offs, t = [], 0.0
for c in counts:
    offs.append(t); t += c / FPS
print(f"beat files add up to {t:.3f}s, film {dur:.3f}s"); assert abs(dur - t) < 0.05, f"beats add up to {t:.2f}s, film is {dur:.2f}s"

def clip0(n):                       # the source time that sits at the start of beat n (the sound clip's, if grafted)
    b = beats[n]; a = (b[6] or {}).get("audio")
    return a["at"] if a else b[1]

ease = lambda x: x * x * (3 - 2 * x)
zoom = {}                           # frame -> (z, cx, cy)
whip = {}                           # frame -> progress 0..1
WHIPDIR = -1                        # -1 = slides in from the left (camera pans right to left)
for m in cfg.get("moves", []):
    n = m["beat"]; f0 = round(offs[n] * FPS); f1 = f0 + counts[n]
    if m["kind"] == "whip":
        # "from": "right" - the picture slides in from the right, i.e. the CAMERA pans left to right (Tal on V2,
        # 2026-12-21: "you started right to left ... you should start from left to right")
        WHIPDIR = 1 if m.get("from") == "right" else -1
        k = max(1, round(m.get("dur", 0.3) * FPS))
        for i in range(k): whip[f0 + i] = (i + 1) / (k + 1)
    elif m["kind"] == "punch":
        fs = round((offs[n] + m["at"] - clip0(n)) * FPS); r = m.get("ramp", 3)
        for f in range(fs, f1):
            zoom[f] = (1 + (m["z"] - 1) * ease(min(1, (f - fs + 1) / r)), m.get("cx", .5), m.get("cy", .42))
    elif m["kind"] == "push":
        # "path": [[film_s, cx, cy], ...] follows a face that moves (the glasses turn); else a fixed cx/cy
        path = m.get("path") or [[f0 / FPS, m.get("cx", .5), m.get("cy", .42)]]
        pt = [p[0] + (offs[n] if m.get("rel") else 0) for p in path]   # "rel": path times from the beat's start
        for f in range(f0, f1):
            cx = float(np.interp(f / FPS, pt, [p[1] for p in path])); cy = float(np.interp(f / FPS, pt, [p[2] for p in path]))
            zoom[f] = (m["z0"] + (m["z1"] - m["z0"]) * ease((f - f0) / max(1, f1 - f0 - 1)), cx, cy)

def scale(img, z, cx, cy):
    # zoom about (cx, cy), clamped so the frame stays covered
    x0 = min(max(cx * W - W / (2 * z), 0), W - W / z); y0 = min(max(cy * H - H / (2 * z), 0), H - H / z)
    M = np.float32([[z, 0, -x0 * z], [0, z, -y0 * z]])
    return cv2.warpAffine(img, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)

# build-edit's video stream starts one frame AFTER its audio (start_time 0.0333) and the decoder pads that with a
# duplicate first frame, so decoded frame f is beat-timeline frame f - LEAD. Without this every move ended one frame
# early: an un-zoomed frame before three cuts (Sivan V2 2026-12-21, measured RAW[200] == BUILD[199]).
_st = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=start_time",
                      "-of", "csv=p=0", src], capture_output=True, text=True).stdout.strip().strip(",")
LEAD = round(float(_st or 0) * FPS)
print(f"video starts {LEAD} frame(s) after the audio")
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
    g = max(0, f - LEAD)            # the frame's index in the BEAT timeline; the lead frame is a copy of frame 0, so it
                                    # gets frame 0's move (V3 2026-12-21: it was left un-moved = a clean flash before the whip)
    if g in zoom: img = scale(img, *zoom[g])
    if g in whip:                   # the frame slides in from the left; blur = the distance it travels this frame
        p = ease(whip[g]); prev = ease(whip.get(g - 1, 0)); sx = WHIPDIR * (1 - p) * W * 0.9; step = -WHIPDIR * (p - prev) * W * 0.9
        # the uncovered side is the frame's own edge STRETCHED (replicate) and everything is smeared sideways by a
        # blur that is longest at the start of the whip: REFLECT left a readable mirror image ("100%" backwards) in the
        # first frames (V3 2026-12-21, qa-gate + a look at frames 0-2)
        M = np.float32([[1, 0, sx], [0, 1, 0]])
        img = cv2.warpAffine(img, M, (W, H), borderMode=cv2.BORDER_REPLICATE)
        L = int(max(abs(step), 0.45 * W * (1 - p), 3)) | 1
        img = cv2.blur(img, (L, 1))
    enc.stdin.write(img.tobytes()); f += 1
enc.stdin.close(); enc.wait(); dec.wait()
cfg["out"] = OUT
json.dump(cfg, open(os.path.join(P, "edit.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(f"{f} frames, {len(zoom)} zoomed, {len(whip)} whip -> {dst}")
