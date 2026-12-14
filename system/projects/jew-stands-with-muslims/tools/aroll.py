# aroll.py - V4 A-roll in ONE pass from the source (replaces build-edit for this film).
#
# WHY (found on V3, Tal: "these videos have glitches"):
#  1. build-edit encodes every beat's audio to AAC on its own and joins them with the concat demuxer: each join adds a few
#     ms, so the voice DRIFTED ahead of the picture (measured by cross-correlation against the source: +21 ms at beat 1,
#     -168 ms by beat 25) and some joins clicked or dropped out (qa-gate: "hard drop-out 9.19").
#  2. Two out-points were set from WhisperX word ends that had COLLAPSED at a sentence end ("74 times." aligned into
#     0.5 s, "280 years of prison." into 0.4 s): the source has 530 ms and 1040 ms of speech after them, and the cut threw
#     it away - "whipped seventy-" / "two hundred and some". tools/boundaries.py measures every removed gap for speech.
# HOW: one video trim per beat at the exact frame count, one audio trim per beat at the SAME length, 8 ms fades only at
# real cuts (contiguous beats are taken as one continuous piece), DPDFNet over the whole take once (12 dB), one
# concat for picture and sound -> sync is exact by construction. Also writes beats_v4/NN.mp4 stubs with the exact beat
# durations, because apply-inserts.mjs and phrase-captions.py read beat offsets from a beats_* folder.
import json, os, subprocess, sys
P = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(P, "JSWM_SDR_MEZZ.mov")   # the ONE tone-mapped SDR mezzanine (tools/mezz.sh); the look lives there only
ROOT = "C:/Users/taldo/Downloads/videos to edit/system"
DP_PY = ROOT + "/tools/venv-dpdfnet/Scripts/python.exe"
DP = ROOT + "/scripts/dpdfnet-clean.py"
cfg = json.load(open(os.path.join(P, "edit.json"), encoding="utf-8"))
out = os.path.join(P, cfg["arollOut"])
tmp = os.path.join(P, "_review", "aroll_tmp"); os.makedirs(tmp, exist_ok=True)
FPS = 30
beats = cfg["beats"]
# 1) clean the whole take once
wav = os.path.join(tmp, "src.wav"); clean = os.path.join(tmp, "clean.wav")
if not os.path.exists(clean):   # JSWM: no DPDFNet (room floor -61.7 dBFS voice band = quiet); the iPhone's own track, mono
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", SRC, "-vn", "-ac", "1", "-ar", "48000", "-c:a", "pcm_s16le", clean], check=True)
# 2) frame-exact beat lengths
frames = [int(round((b[2] - b[1]) * FPS)) for b in beats]
# 3) one filter graph
vparts, aparts, fc = [], [], []
for n, (b, fr) in enumerate(zip(beats, frames)):
    a = b[1]; d = fr / FPS
    push = b[6] if len(b) > 6 and isinstance(b[6], dict) else {}
    z = (push.get("z") or [1.0])[0]
    fy = push.get("y", 0.36)
    zf = ""
    if z > 1.001:
        cw, ch = int(1080 / z) // 2 * 2, int(1920 / z) // 2 * 2
        zf = f",crop={cw}:{ch}:{(1080 - cw) // 2}:'max(0,min(ih-{ch},ih*{fy}-{ch}/2))',scale=1080:1920:flags=lanczos"
    fc.append(f"[0:v]trim=start={a:.4f}:duration={d + 0.05:.4f},setpts=PTS-STARTPTS,fps={FPS},"
              f"scale=1080:1920{zf},setsar=1,trim=end_frame={fr},setpts=PTS-STARTPTS[v{n}]")
    prev_cont = n > 0 and abs(beats[n - 1][2] - a) < 0.005
    next_cont = n + 1 < len(beats) and abs(beats[n + 1][1] - b[2]) < 0.005
    fades = ("" if prev_cont else ",afade=t=in:st=0:d=0.008") + ("" if next_cont else f",afade=t=out:st={d - 0.008:.4f}:d=0.008")
    fc.append(f"[1:a]atrim=start={a:.4f}:duration={d:.4f},asetpts=PTS-STARTPTS{fades}[a{n}]")
    vparts.append(f"[v{n}]"); aparts.append(f"[a{n}]")
fc.append("".join(v + a for v, a in zip(vparts, aparts)) + f"concat=n={len(beats)}:v=1:a=1[vo][ao0]")
fc.append("[ao0]aresample=48000,aformat=channel_layouts=stereo[ao]")
script = os.path.join(tmp, "aroll.ffscript"); open(script, "w").write(";\n".join(fc))
tmpout = out + ".tmp.mp4"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", SRC, "-i", clean, "-/filter_complex", script, "-map", "[vo]", "-map", "[ao]",
                "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p", "-color_range", "tv", "-colorspace", "bt709",
                "-color_primaries", "bt709", "-color_trc", "bt709", "-r", "30", "-c:a", "pcm_s16le", tmpout], check=True)
# 4) loudness: one static gain to -16 LUFS (phrase-captions brings the finished film to -14)
m = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", tmpout, "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
import re
I = float(re.findall(r"I:\s+(-?[\d.]+) LUFS", m)[-1]); g = -16.0 - I
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", tmpout, "-map", "0:v", "-map", "0:a", "-c:v", "copy", "-af",
                f"volume={g:.2f}dB,alimiter=limit=0.89:level=false", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", out], check=True)
os.remove(tmpout)
# 5) beat stubs with the exact durations (apply-inserts / phrase-captions read beat offsets from them)
bd = os.path.join(P, "beats_" + os.path.splitext(cfg["arollOut"])[0].split("_")[-2].lower()); os.makedirs(bd, exist_ok=True)
for n, fr in enumerate(frames, 1):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", f"color=c=black:s=16x16:r={FPS}", "-frames:v", str(fr),
                    "-c:v", "libx264", "-pix_fmt", "yuv420p", os.path.join(bd, f"{n:02d}.mp4")], check=True)
os.utime(bd, None)
tot = sum(frames) / FPS
print(f"A-roll {out}: {len(beats)} beats, {tot:.3f} s, voice {I:.1f} -> -16 LUFS")
