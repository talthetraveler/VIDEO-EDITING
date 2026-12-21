# MUSIC BED - lay one track under a finished film with a volume envelope keyed to FILM times.
#   python scripts/music-bed.py <film.mp4> <music> <out.mp4> --start <music s> --env "0:off,12.2:-16,34:-14,..." [--fade 1.2]
# Each point is film-seconds : level in dB RELATIVE TO THE FILM'S SPEECH (the RMS of its louder half of 0.4 s windows),
# "off" = silent. Levels are linear-interpolated in dB between points; going to/from "off" fades over --fade seconds.
# The music's own level is taken as its RMS over the part used, so -14 means "the bed sits 14 dB under the voices".
# Measured targets (formats/pov-kindness-md.md): 8-15 dB under while people talk, ~3-6 dB under on a montage / ending.
# The film's own audio is not touched; video is copied. Prints the measured voice/music levels per 4 s so the mix is
# checked by numbers, not by trust.
import argparse, subprocess, sys
import numpy as np

ap = argparse.ArgumentParser()
ap.add_argument("film"); ap.add_argument("music"); ap.add_argument("out")
ap.add_argument("--start", type=float, default=0.0); ap.add_argument("--env", required=True)
ap.add_argument("--fade", type=float, default=1.2); ap.add_argument("--tail", type=float, default=1.0)
# --bed-out FILE.wav: write ONLY the music, levelled and shaped exactly as it would be mixed, and stop (no video needed:
# the film may be an audio file). For an editor's Premiere timeline, where the bed goes on its own track (2026-12-21).
ap.add_argument("--bed-out")
# --ceiling: the mix's sample peak, dBFS. -1.5 keeps the TRUE peak under qa-gate's -1 dBTP (Sivan V3 2026-12-21 measured
# -0.5 dBTP with the old 0.98 = -0.18 dBFS ceiling, a hard fail).
ap.add_argument("--ceiling", type=float, default=-1.5)
a = ap.parse_args()
CEIL = 10 ** (a.ceiling / 20)
SR = 48000

def load(f, ss=0.0, t=None):
    cmd = ["ffmpeg", "-v", "error", "-ss", str(ss), "-i", f] + (["-t", str(t)] if t else []) + \
          ["-ac", "2", "-ar", str(SR), "-f", "f32le", "-"]
    return np.frombuffer(subprocess.run(cmd, capture_output=True, check=True).stdout, np.float32).reshape(-1, 2)

film = load(a.film); n = len(film); dur = n / SR
mus = load(a.music, a.start, dur + 1)
if len(mus) < n:
    sys.exit(f"music runs out: {len(mus)/SR:.1f}s from {a.start}s, film is {dur:.1f}s")
mus = mus[:n].copy()
db = lambda x: 20 * np.log10(np.sqrt(np.mean(x.astype(np.float64) ** 2)) + 1e-9)
w = int(0.4 * SR); win = np.array([db(film[i:i + w]) for i in range(0, n - w, w)])
voice = float(np.mean(np.sort(win)[len(win) // 2:]))

pts = []
for p in a.env.split(","):
    t, v = p.split(":"); pts.append((float(t), None if v.strip() == "off" else float(v)))
pts.sort()
tt = np.arange(n) / SR; gdb = np.full(n, -120.0)
for (t0, v0), (t1, v1) in zip(pts, pts[1:] + [(dur + 99, pts[-1][1])]):
    m = (tt >= t0) & (tt < t1)
    if v0 is None:
        continue
    if v1 is None:                        # fade out over --fade ending at t1
        g = np.where(tt[m] < t1 - a.fade, v0, v0 - 60 * (tt[m] - (t1 - a.fade)) / a.fade)
    else:
        g = v0 + (v1 - v0) * (tt[m] - t0) / max(1e-6, t1 - t0)
    gdb[m] = g
# fade in after an "off": ramp from -60 over --fade
for (t0, v0), (tp, vp) in zip(pts[1:], pts):
    if vp is None and v0 is not None:
        m = (tt >= t0) & (tt < t0 + a.fade); gdb[m] = gdb[m] - 60 * (1 - (tt[m] - t0) / a.fade)
used = gdb > -100
music_lvl = db(mus[used]) if used.any() else -60
gain = 10 ** ((voice + gdb - music_lvl) / 20)
gain[tt > dur - a.tail] *= np.clip((dur - tt[tt > dur - a.tail]) / a.tail, 0, 1)   # always land softly
bed = mus * gain[:, None].astype(np.float32)
if a.bed_out:
    pk = float(np.max(np.abs(film + bed)))
    # NOT scaled: the render turns the WHOLE mix down (voice too) when it peaks over the ceiling, so the bed keeps its
    # level against the untouched dialogue on the editor's timeline; the master trim is printed for the notes
    if pk > CEIL:
        print(f"render master trim: {20 * np.log10(CEIL / pk):.2f} dB on the whole mix (voice + music)")
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-c:a", "pcm_s16le",
                          a.bed_out], stdin=subprocess.PIPE)
    p.stdin.write(bed.astype(np.float32).tobytes()); p.stdin.close()
    print(f"bed only -> {a.bed_out} ({dur:.2f}s)")
    sys.exit(p.wait())
mix = film + bed
peak = float(np.max(np.abs(mix)))
if peak > CEIL:
    mix *= CEIL / peak
print(f"voice {voice:.1f} dB, music (used part) {music_lvl:.1f} dB, mix peak {20*np.log10(peak):.1f} dBFS")
step = 4 * SR
print("  film s: voice/bed dB  " + " ".join(f"{i//SR}:{db(film[i:i+step]):.0f}/{db(bed[i:i+step]):.0f}" for i in range(0, n - step, step)))
p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-i", a.film, "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-",
                      "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart",
                      a.out], stdin=subprocess.PIPE)
p.stdin.write(mix.astype(np.float32).tobytes()); p.stdin.close()
sys.exit(p.wait())
