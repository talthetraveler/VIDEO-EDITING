# OUR OWN POP-UP SOUNDS - synthesised here, nothing to license (2026-11-26, Tal: "maybe add SFX, VFX").
#   python system/scripts/make-sfx.py <outdir>   -> pop.wav (a card/icon popping in), whoosh.wav (a photo sliding in)
# 48 kHz mono, peak -6 dBFS; phrase-captions.py lays them ~10 dB under the voice at each pop.
import sys, os, wave, numpy as np
out = sys.argv[1]; os.makedirs(out, exist_ok=True)
SR = 48000
def save(name, x):
    x = x / (np.abs(x).max() + 1e-9) * 0.5
    with wave.open(os.path.join(out, name), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((x * 32767).astype(np.int16).tobytes())
# pop: a short pitched "bloop" (sine sweeping 900 -> 380 Hz) with a soft click on the front
t = np.arange(int(SR * 0.16)) / SR
f = 380 + 520 * np.exp(-t * 38)
pop = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 26)
pop[:int(SR * 0.004)] += np.random.default_rng(1).normal(0, 0.6, int(SR * 0.004)) * np.linspace(1, 0, int(SR * 0.004))
save("pop.wav", pop)
# whoosh: band-passed noise whose centre sweeps up, rising then falling envelope
n = int(SR * 0.42); t = np.arange(n) / SR
noise = np.random.default_rng(2).normal(0, 1, n)
spec = np.fft.rfft(noise); fr = np.fft.rfftfreq(n, 1 / SR)
out_ = np.zeros(n)
for k in range(8):                                   # 8 short windows, each band-passed around a rising centre
    a, b = k * n // 8, (k + 1) * n // 8
    seg = np.zeros(n); seg[a:b] = noise[a:b] * np.hanning(b - a)
    s = np.fft.rfft(seg); c = 500 + 2600 * (k / 7) ** 1.5
    s *= np.exp(-((fr - c) / (c * 0.6)) ** 2)
    out_ += np.fft.irfft(s, n)
env = np.sin(np.pi * np.clip(t / t[-1], 0, 1)) ** 1.5
save("whoosh.wav", out_ * env)
print("wrote pop.wav, whoosh.wav ->", out)
