# per-segment voice-over-bed margin in the speech band (same measure as musicshape.py's check)
import subprocess, numpy as np, story as S
def sb(p):
    r = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", p, "-af", "highpass=f=200:p=2,highpass=f=200:p=2,lowpass=f=5000", "-f", "s16le", "-ac", "1", "-ar", "16000", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(r, dtype="<i2").astype(float) / 32768
dur = lambda p: float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p], capture_output=True, text=True).stdout)
vb, mb = sb("voice.wav"), sb("sfx/music_lo.wav")
db = lambda x: 10 * np.log10(np.mean(x ** 2) + 1e-12)
t = 0
for n, g in S.SEQ:
    d = dur(f"vo/{n}.wav"); i, j = int(t * 16000), int((t + d) * 16000)
    print(f"{n:4s} {t:6.2f} {db(vb[i:j]) - db(mb[i:j]):6.1f} dB")
    t += d + g
