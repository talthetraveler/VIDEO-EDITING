#!/usr/bin/env python
"""CLEAN ONE STRETCH OF A FILM'S SPEECH WITH DEMUCS: voices kept, wind and waves pushed down, nothing gated.

Tal, 2026-11-15, INST: "There's only a problem with the audio on the black girl from Nigeria." She speaks
5-10 dB over the beach. DeepFilterNet gated her answers away ("My birthday" vanished), and a plain gain lift
raised the beach with her (floor 55 -> 70 dB between her words). A source separator does what neither can.
It splits voices from everything else, so her voice can come up while the wind stays down.

    PYTHONUTF8=1 python scripts/voice-isolate.py <in.mp4> <out.mp4> <t0> <t1> [--bed 0.15]

Takes t0..t1 (film seconds) of <in.mp4>'s audio, runs htdemucs --two-stems=vocals, and remixes it as
vocals + bed x the rest (default 15%, so it still sounds like a beach and not a studio). It matches the
loudness of the original stretch and splices it back with 60 ms crossfades. The picture is copied untouched.
Run it on the RAW render, before phrase-captions and polaroid-fx.
"""
import os, subprocess, sys, tempfile, shutil
import numpy as np

src, dst, t0, t1 = sys.argv[1], sys.argv[2], float(sys.argv[3]), float(sys.argv[4])
bed = float(sys.argv[sys.argv.index("--bed") + 1]) if "--bed" in sys.argv else 0.15
SR = 48000
work = tempfile.mkdtemp(prefix="voiceiso_")


def pcm(path, ss=None, t=None):
    cmd = ["ffmpeg", "-v", "error"] + (["-ss", f"{ss:.3f}"] if ss is not None else []) + ["-i", path]
    cmd += (["-t", f"{t:.3f}"] if t is not None else []) + ["-vn", "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"]
    return np.frombuffer(subprocess.run(cmd, capture_output=True, check=True).stdout, dtype=np.float32).reshape(-1, 2).copy()


full = pcm(src)
a, z = int(t0 * SR), min(int(t1 * SR), len(full))
seg = full[a:z]
wav = os.path.join(work, "seg.wav")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", wav],
               input=seg.tobytes(), check=True)
print(f"demucs on {t0:.2f}-{t1:.2f}s ({(z - a) / SR:.1f}s)...")
subprocess.run([sys.executable, "-m", "demucs", "--two-stems=vocals", "-n", "htdemucs", "-o", work, wav],
               check=True, capture_output=True)
stem = os.path.join(work, "htdemucs", "seg")
voc, rest = pcm(os.path.join(stem, "vocals.wav")), pcm(os.path.join(stem, "no_vocals.wav"))
n = min(len(voc), len(rest), len(seg))
mix = voc[:n] + bed * rest[:n]


def rms_db(x):
    return 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-9)


# loudness match on the LOUD half of each (speech), so a quieter bed does not get gained back up
def speech_db(x):
    f = np.sqrt(np.mean(x[: len(x) // 960 * 960].reshape(-1, 960, 2) ** 2, axis=(1, 2)))
    return 20 * np.log10(np.mean(np.sort(f)[len(f) // 2:]) + 1e-9)


gain = 10 ** ((speech_db(seg[:n]) - speech_db(mix)) / 20)
mix *= gain
fade = int(0.06 * SR)
ramp = np.linspace(0, 1, fade)[:, None]
mix[:fade] = seg[:fade] * (1 - ramp) + mix[:fade] * ramp
mix[n - fade:n] = mix[n - fade:n] * (1 - ramp) + seg[n - fade:n] * ramp
out = full.copy()
out[a:a + n] = np.clip(mix, -1, 1)
print(f"  bed {bed:.0%}, gain {20 * np.log10(gain):+.1f} dB; level before {rms_db(seg):.1f} dB, after {rms_db(mix):.1f} dB")
aud = os.path.join(work, "out.wav")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", aud],
               input=out.tobytes(), check=True)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-i", aud, "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", dst], check=True)
shutil.rmtree(work, ignore_errors=True)
print("->", dst)
