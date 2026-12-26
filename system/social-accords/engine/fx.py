# the flags and the arrow while he says "from Tunisia to Algeria" (Tal 2026-12-25: flag, arrow, sound effect; no map), and their sounds
import numpy as np, cv2, os, wave
from PIL import Image, ImageDraw, ImageFont, ImageFilter
D = os.path.dirname(os.path.abspath(__file__)).replace("\\", "/"); FONT = "A:/CLAUDE WORK/The_Social_Accords/_tools/fonts/CapInter.ttf"
CW, CH, YC, XL, XR = 300, 200, 1450, 235, 845; T1, TA, TB, T2 = .55, 1.30, 2.02, 2.05          # Tunisia pops, arrow from..to, Algeria pops (seconds inside the shot)
def card(f, label):
    im = Image.new("RGBA", (CW + 100, CH + 170), (0, 0, 0, 0)); sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle([44, 54, 56 + CW, 66 + CH], 26, fill=(0, 0, 0, 150)); im = Image.alpha_composite(im, sh.filter(ImageFilter.GaussianBlur(14)))
    d = ImageDraw.Draw(im); d.rounded_rectangle([42, 42, 58 + CW, 58 + CH], 26, fill=(255, 255, 255, 255)); fl = Image.open(f"{D}/fx/{f}.png").convert("RGBA"); s = max(CW / fl.width, CH / fl.height); fl = fl.resize((round(fl.width * s), round(fl.height * s)), Image.LANCZOS); fl = fl.crop(((fl.width - CW) // 2, (fl.height - CH) // 2, (fl.width - CW) // 2 + CW, (fl.height - CH) // 2 + CH))
    m = Image.new("L", (CW, CH), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, CW, CH], 19, fill=255); im.paste(fl, (50, 50), m)
    ft = ImageFont.truetype(FONT, 50); x = (CW + 100) / 2; t = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(t).text((x, CH + 98), label, font=ft, anchor="mm", fill=(0, 0, 0, 230)); im = Image.alpha_composite(im, t.filter(ImageFilter.GaussianBlur(7))); im = Image.alpha_composite(im, t.filter(ImageFilter.GaussianBlur(3))); ImageDraw.Draw(im).text((x, CH + 96), label, font=ft, anchor="mm", fill=(255, 255, 255, 255)); return im
C = None
def pop(t): return 0 if t <= 0 else 1.10 * t / .13 if t < .13 else 1.10 - .10 * min(1, (t - .13) / .1)
def flags(bgr, t):
    global C
    if C is None: C = (card("tn", "Tunisia"), card("dz", "Algeria"))
    L = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0))
    if t > TA:                                   # the arrow draws itself in a small arc from one flag to the other
        k = min(1, (t - TA) / (TB - TA)); k = 1 - (1 - k) ** 2; a, z = XL + CW / 2 + 30, XR - CW / 2 - 52; q = np.linspace(0, k, 60); x = a + (z - a) * q; y = YC + 10 - 95 * np.sin(np.pi * q); S = 2
        A = Image.new("RGBA", (1080 * S, 1920 * S), (0, 0, 0, 0)); d = ImageDraw.Draw(A); g = (250, 204, 39, 255); pts = [(p * S, r * S) for p, r in zip(x, y)]; d.line(pts, fill=g, width=17 * S, joint="curve"); [d.ellipse([p - 8.5 * S, r - 8.5 * S, p + 8.5 * S, r + 8.5 * S], fill=g) for p, r in (pts[0], pts[-1])]
        if k > .12:
            u = np.array(pts[-1]) - np.array(pts[-6]); u = u / (np.linalg.norm(u) + 1e-6); n = np.array([-u[1], u[0]]); c = np.array(pts[-1]); d.polygon([tuple(c + u * 40 * S), tuple(c - u * 8 * S + n * 31 * S), tuple(c - u * 8 * S - n * 31 * S)], fill=g)
        A = A.resize((1080, 1920), Image.LANCZOS); s = Image.new("RGBA", A.size, (0, 0, 0, 0)); s.putalpha(A.getchannel("A").filter(ImageFilter.GaussianBlur(9)).point(lambda v: int(v * .6))); L = Image.alpha_composite(Image.alpha_composite(L, s), A)
    for c, xc, t0 in ((C[0], XL, T1), (C[1], XR, T2)):
        s = pop(t - t0)
        if s > .02: i = c.resize((max(2, round(c.width * s)), max(2, round(c.height * s))), Image.LANCZOS); L.alpha_composite(i, (round(xc - i.width / 2), round(YC - i.height * (50 + CH / 2) / c.height)))
    o = np.asarray(L).astype(np.float32); al = o[..., 3:] / 255; return np.clip(bgr * (1 - al) + o[..., 2::-1] * al, 0, 255).astype(np.uint8)
def sounds():
    SR = 48000; r = np.random.default_rng(4)
    def w(p, y): y = y / np.abs(y).max() * .9; q = wave.open(f"{D}/fx/{p}.wav", "wb"); q.setnchannels(2); q.setsampwidth(2); q.setframerate(SR); q.writeframes((np.stack([y, y], 1) * 32767).astype(np.int16).tobytes()); q.close()
    t = np.arange(int(.3 * SR)) / SR; f = 520 + 380 * (1 - np.exp(-t * 60)); w("pop", np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 24) * np.minimum(1, t / .003))
    n = int(.8 * SR); t = np.arange(n) / SR; x = r.standard_normal(n); X = np.fft.rfft(x); fr = np.fft.rfftfreq(n, 1 / SR); lo = np.fft.irfft(X * np.exp(-((fr - 900) / 700) ** 2), n); hi = np.fft.irfft(X * np.exp(-((fr - 3400) / 1700) ** 2), n); k = np.clip(t / .72, 0, 1); w("arrow", (lo * (1 - k) + hi * k) * np.sin(np.pi * np.clip(t / .8, 0, 1)) ** 1.4)
if __name__ == "__main__":
    sounds(); im = np.full((1920, 1080, 3), (120, 110, 90), np.uint8); cv2.imwrite(f"{D}/fx/test.jpg", cv2.resize(np.hstack([flags(im, t) for t in (.62, .8, 1.5, 1.75, 2.1, 2.6)]), None, fx=.3, fy=.3))
