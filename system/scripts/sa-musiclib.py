"""Shared music bed (26 Dec): instrumentals only, because people talk nearly all the time. shots.MUSIC = [(song, first shot, extra seconds in dB, start inside the song)], each runs into the next; the last one carries over the gold ending."""
import os, subprocess, wave, numpy as np
MUS = (os.environ.get("SA_MUSIC") or __import__("glob").glob("A:/CLAUDE WORK/The_Social_Accords/Montana_*_Family/Assets/music/")[0].replace("\\","/")); SR = 48000
def pcm(f, a, d): return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{a:.3f}", "-t", f"{d:.3f}", "-i", f, "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True).stdout, np.float32).reshape(-1, 2).copy()
def bed(out, AT, T, OUTRO, MUSIC):
    E_ = T + OUTRO; B = np.zeros((int((T + 3) * SR), 2), np.float32)
    for q, (f, s, db, ip) in enumerate(MUSIC):
        a = max(0, AT[s] - (.4 if q else 0)); z = AT[MUSIC[q + 1][1]] + .9 if q + 1 < len(MUSIC) else E_ + .5; d = z - a; p = MUS + f + ".wav"
        if f == "to_build_a_home":                 # the piano phrase only (the singer comes in later), looped
            one = pcm(p, 2.8, 20.85); h = int(.5 * SR); r = np.linspace(0, 1, h)[:, None]; one[-h:] *= 1 - r; x = np.zeros((int((d + 22) * SR), 2), np.float32); o = 0
            while o < d * SR: w = one.copy(); w[:h] *= r if o else 1; x[o:o + len(w)] += w; o += len(one) - h
            x = x[:int(d * SR)]
        else: x = pcm(p, ip, d)
        assert len(x) > (d - .3) * SR, f"{f} is too short: {len(x) / SR:.1f} of {d:.1f}s"
        x *= .12 / max(np.sqrt((x ** 2).mean()), 1e-4) * 10 ** (db / 20); k = int((.9 if q else .05) * SR); x[:k] *= np.linspace(0, 1, k)[:, None]; k = int(.9 * SR); x[-k:] *= np.linspace(1, 0, k)[:, None]
        i = int(a * SR); x = x[:len(B) - i]; B[i:i + len(x)] += x; print(f"  music {f:28s}{a:7.2f} -{z:7.2f}")
    w = wave.open(out, "wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(B / max(1, np.abs(B).max()), -1, 1) * 32767).astype(np.int16).tobytes()); w.close()
