# aroll_final.py - the FINAL-master A-roll: every beat cropped from the 4K HLG SOURCE (IMG_2872.MOV) through the SAME look
# chain (tools/look.txt, look B) and scaled DOWN to 1080x1920 with lanczos - no 1080 mezzanine generation, no upscaled
# 1.12x beats. Visually lossless intermediates (x264 -qp 0) + PCM audio. Same beats, same frame counts, same audio graph as
# tools/aroll.py, so every frame and word sits where it did in V4.
#   python tools/aroll_final.py -> JSWM_V4F_RAW.mov (+ beats_v4f stubs)
import json, os, subprocess, re
P = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(P, "IMG_2872.MOV")
LOOK = open(os.path.join(P, "tools", "look.txt")).read().strip()
cfg = json.load(open(os.path.join(P, "edit.json"), encoding="utf-8"))
out = os.path.join(P, "JSWM_V4F_RAW.mov")
tmp = os.path.join(P, "_review", "aroll_final"); os.makedirs(tmp, exist_ok=True)
FPS = 30
beats = cfg["beats"]
frames = [int(round((b[2] - b[1]) * FPS)) for b in beats]


def crop4k(z, fy):
    cw, ch = int(2160 / z) // 2 * 2, int(3840 / z) // 2 * 2
    x = (2160 - cw) // 2
    y = int(max(0, min(3840 - ch, 3840 * fy - ch / 2))) // 2 * 2
    return cw, ch, x, y


# ONE continuous decode of the source with the same 30 fps grid as the 1080 mezzanine (fps=30 from the source's t=0), the
# look applied once, then per-beat trims at the SAME start times tools/aroll.py used on the mezzanine. A per-beat input
# seek (-ss) shifted the 30 fps grid by a fraction of a frame and came out +-1 frame against V4 on 6 of 10 beats (measured,
# _review/aroll_final_offsets.json) - this graph is the fix. Beats are cropped at 4K, then scaled DOWN with lanczos.
# per-beat frame offsets measured against V4 by a full decode (_review/aroll_final_offsets.json): the mezzanine's -r 30
# encode and its trims rounded a fractional in-point (18.68 s = frame 560.4) one frame later on beats 3, 4, 6, 9
OFF = {int(k): v for k, v in json.load(open(os.path.join(P, "_review", "aroll_final_offsets.json"))).items()}
fc, vp = [f"[0:v]fps={FPS},{LOOK},split={len(beats)}" + "".join(f"[s{n}]" for n in range(len(beats)))], []
for n, (b, fr) in enumerate(zip(beats, frames)):
    push = b[6] if len(b) > 6 and isinstance(b[6], dict) else {}
    z = (push.get("z") or [1.0])[0]; fy = push.get("y", 0.36)
    cw, ch, x, y = crop4k(z, fy) if z > 1.001 else (2160, 3840, 0, 0)
    fc.append(f"[s{n}]trim=start={b[1] + OFF.get(n, 0) / FPS:.4f}:duration={fr / FPS + 0.05:.4f},setpts=PTS-STARTPTS,crop={cw}:{ch}:{x}:{y},"
              f"scale=1080:1920:flags=lanczos,setsar=1,format=yuv420p,trim=end_frame={fr},setpts=PTS-STARTPTS[v{n}]")
    vp.append(f"[v{n}]")
fc.append("".join(vp) + f"concat=n={len(beats)}:v=1:a=0,setparams=range=tv:colorspace=bt709:color_primaries=bt709:color_trc=bt709[vo]")
vfile = os.path.join(tmp, "video.mkv")
if not os.path.exists(vfile):
    sc = os.path.join(tmp, "v.ffscript"); open(sc, "w").write((";" + chr(10)).join(fc))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", SRC, "-/filter_complex", sc, "-map", "[vo]", "-c:v", "libx264", "-preset", "ultrafast", "-qp", "0",
                    "-pix_fmt", "yuv420p", "-color_range", "tv", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
                    "-r", str(FPS), vfile + ".tmp.mkv"], check=True)
    os.replace(vfile + ".tmp.mkv", vfile)
# audio: the identical graph to tools/aroll.py (same trims, 8 ms fades only at real cuts, static gain to -16 LUFS), kept as PCM
wav = os.path.join(tmp, "src.wav")
if not os.path.exists(wav):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", SRC, "-map", "0:a:0", "-ac", "1", "-ar", "48000", "-c:a", "pcm_s16le", wav], check=True)
fc, aparts = [], []
for n, (b, fr) in enumerate(zip(beats, frames)):
    a = b[1]; d = fr / FPS
    prev_cont = n > 0 and abs(beats[n - 1][2] - a) < 0.005
    next_cont = n + 1 < len(beats) and abs(beats[n + 1][1] - b[2]) < 0.005
    fades = ("" if prev_cont else ",afade=t=in:st=0:d=0.008") + ("" if next_cont else f",afade=t=out:st={d - 0.008:.4f}:d=0.008")
    fc.append(f"[0:a]atrim=start={a:.4f}:duration={d:.4f},asetpts=PTS-STARTPTS{fades}[a{n}]"); aparts.append(f"[a{n}]")
fc.append("".join(aparts) + f"concat=n={len(beats)}:v=0:a=1[ao0]"); fc.append("[ao0]aresample=48000,aformat=channel_layouts=stereo[ao]")
aw = os.path.join(tmp, "aroll.wav")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", wav, "-filter_complex", ";".join(fc), "-map", "[ao]", "-c:a", "pcm_s16le", aw], check=True)
m = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", aw, "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
I = float(re.findall(r"I:\s+(-?[\d.]+) LUFS", m)[-1]); g = -16.0 - I
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", vfile, "-i", aw, "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                "-af", f"volume={g:.2f}dB,alimiter=limit=0.89:level=false", "-c:a", "pcm_s16le", "-ar", "48000", out], check=True)
bd = os.path.join(P, "beats_v4f"); os.makedirs(bd, exist_ok=True)
for n, fr in enumerate(frames, 1):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", f"color=c=black:s=16x16:r={FPS}", "-frames:v", str(fr),
                    "-c:v", "libx264", "-pix_fmt", "yuv420p", os.path.join(bd, f"{n:02d}.mp4")], check=True)
os.utime(bd, None)
print(f"A-roll {out}: {len(beats)} beats, {sum(frames) / FPS:.3f} s, voice {I:.1f} -> -16 LUFS")
