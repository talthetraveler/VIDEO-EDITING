# "The plane dived about 17,000 feet": an altimeter that falls 34,000 -> 17,000 ft over the plunging aircraft (Tal 2026-12-04:
# "when I say 17,000 feet, then you show graphics of 17,000 feet"). Sources: Wikipedia flight article (34,000 to 17,000 ft).
import os, math, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
FPS, DUR = 30, 2.6
bg = Image.open("photos/g_plunge.jpg").convert("RGB").resize((1080, 1920))
bg = ImageEnhance.Brightness(bg).enhance(0.55)
F = "fonts/" + next(f for f in os.listdir("fonts") if "anton" in f.lower())
big, small = ImageFont.truetype(F, 210), ImageFont.truetype(F, 70)
RED, WHITE = (235, 52, 52), (255, 255, 255)
os.makedirs("_route/a", exist_ok=True)
N = int(FPS * DUR)
for i in range(N):
    u = i / (N - 1); e = min(1, u / 0.72); e = 1 - (1 - e) ** 3
    z = 1 + 0.10 * u + 0.012 * math.sin(i * 1.7) * (1 - u)        # push-in + a slight shake while it falls
    w = 1080 / z; h = 1920 / z
    fr = bg.crop((int((1080 - w) / 2), int((1920 - h) / 2), int((1080 + w) / 2), int((1920 + h) / 2))).resize((1080, 1920)).convert("RGBA")
    d = ImageDraw.Draw(fr)
    alt = int(round((34000 - 17000 * e) / 100.0) * 100)
    txt = f"{alt:,}"
    tb = d.textbbox((0, 0), txt, font=big); tw = tb[2] - tb[0]
    x, y = (1080 - tw) / 2, 560
    d.text((x + 6, y + 8), txt, font=big, fill=(0, 0, 0, 170)); d.text((x, y), txt, font=big, fill=WHITE + (255,))
    lab = "FEET"; lb = d.textbbox((0, 0), lab, font=small)
    d.text(((1080 - (lb[2] - lb[0])) / 2, y + 250), lab, font=small, fill=WHITE + (235,))
    # red down arrow, drops as the number falls
    ay = 330 + 150 * e; ax = 540
    d.polygon([(ax - 70, ay), (ax + 70, ay), (ax, ay + 110)], fill=RED + (255,)); d.rectangle([ax - 24, ay - 120, ax + 24, ay], fill=RED + (255,))
    if u > 0.72:                                   # the drop lands: "-17,000" in red under it
        k = min(1, (u - 0.72) / 0.1); msg = "-17,000 FT"
        mb = d.textbbox((0, 0), msg, font=small)
        d.text(((1080 - (mb[2] - mb[0])) / 2, y + 340), msg, font=small, fill=RED + (int(255 * k),))
    fr.convert("RGB").save(f"_route/a/{i:03d}.jpg", quality=92)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", str(FPS), "-i", "_route/a/%03d.jpg", "-c:v", "libx264", "-crf", "16", "-pix_fmt", "yuv420p", "src/alt.mp4"], check=True)
print("alt ok", N)
