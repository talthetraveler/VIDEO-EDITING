# v6prep.py <v6media> - the moving inserts V6 needs, drawn/cut once (Tal's V5 notes, 2026-12-20):
#   noface.png   the uncle: a drawn black figure, no AI picture            black280.mp4  black screen, 280 counting up
#   profile.mp4  the live @thesocialaccords page: header, highlight, scroll trio.mp4      three of Tal's own videos playing side by side
import os, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
M = sys.argv[1]; PR = "C:/Users/taldo/Downloads/videos to edit/system/projects"; FD = "C:/Users/taldo/Downloads/videos to edit/system/assets-fonts/"
def font(s, v="ExtraBold"): f = ImageFont.truetype(FD + "Montserrat.ttf", s); f.set_variation_by_name(v); return f
def enc(f): return subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1080x1920", "-r", "30", "-i", "-", "-c:v", "libx264", "-preset", "fast", "-crf", "14", "-pix_fmt", "yuv420p", "-color_range", "tv", f], stdin=subprocess.PIPE)
ease = lambda a: (lambda q: q * q * (3 - 2 * q))(min(1, max(0, a)))
# 1 the figure with no face
w, h = 900, 1120; yy, xx = np.mgrid[0:h, 0:w]
g = 205 - 120 * np.clip(np.hypot((xx - w / 2) / w, (yy - h * .38) / h) * 1.5, 0, 1) + np.random.default_rng(3).normal(0, 7, (h, w))
im = Image.fromarray(np.clip(g, 0, 255).astype("uint8")).convert("RGB"); m = Image.new("L", (w, h), 0); d = ImageDraw.Draw(m)
d.ellipse([w/2-152, 215, w/2+152, 620], fill=255); d.rectangle([w/2-78, 560, w/2+78, 760], fill=255)
d.polygon([(w/2-78, 690), (w/2+78, 690), (w/2+330, 800), (w/2+400, 900), (w/2+430, h), (w/2-430, h), (w/2-400, 900), (w/2-330, 800)], fill=255)
im.paste((10, 10, 12), (0, 0), m.filter(ImageFilter.GaussianBlur(7)).point(lambda v: 0 if v < 70 else min(255, (v - 70) * 3))); im.save(M + "/noface.png")
# 2 the number on black
p = enc(M + "/black280.mp4"); F, f2, f3 = font(400), font(120), font(58, "Bold")
for n in range(45):
    t = n / 30; a = 1 - (1 - min(1, t / .55)) ** 3; v = int(round(280 * a)); im = Image.new("RGB", (1080, 1920), (0, 0, 0)); d = ImageDraw.Draw(im)
    s = 1 + .07 * max(0, 1 - abs(t - .6) / .12); fz = font(int(400 * s))
    d.text((540, 600), "SENTENCED TO", font=f3, fill=(170, 170, 170), anchor="mm"); d.text((540, 820), str(v), font=fz, fill=(227, 30, 36) if t > .55 else (255, 255, 255), anchor="mm")
    d.text((540, 1070), "YEARS", font=f2, fill=(255, 255, 255), anchor="mm"); p.stdin.write(im.tobytes())
p.stdin.close(); p.wait()
# 3 the profile, as a screen share
pg = Image.open(M + "/ig.png").convert("RGB").crop((0, 110, 1080, 2040)); big = Image.new("RGB", (1080, 2400), "white"); big.paste(pg, (0, 330))
R = [(275, 330 + 283 - 110, 478, 330 + 331 - 110)]                         # "49.9K followers" on the page
p = enc(M + "/profile.mp4")
for n in range(66):
    t = n / 30; im = big.copy(); a = ease((t - .25) / .35)
    if a > 0:
        x0, y0, x1, y1 = R[0]; box = im.crop((x0, y0, x0 + int((x1 - x0) * a) + 1, y1)); im.paste(Image.composite(box, Image.new("RGB", box.size, (255, 222, 58)), box.convert("L").point(lambda v: 255 if v < 110 else 0)), (x0, y0))
    k = 1.42 - .42 * ease((t - .95) / .4); sc = 200 * ease((t - 1.15) / .85); cw, ch = 1080 / k, 1920 / k
    cx = 400 * (k - 1) / .42 + 540 * (1 - (k - 1) / .42); x0 = min(max(cx - cw / 2, 0), 1080 - cw); y0 = 150 * (k - 1) / .42 + sc
    p.stdin.write(im.transform((1080, 1920), Image.AFFINE, (1 / k, 0, x0, 0, 1 / k, y0), Image.BICUBIC).tobytes())
p.stdin.close(); p.wait()
# 4 three of his own videos
C = [(f"{PR}/pov-muslim-2112/POV_MALAWI_RAW.mp4", 22.6, .50), (f"{PR}/pov-hummus/POV_HUMMUS_RAW.mp4", 90.4, .52), (f"{PR}/pov-baptism/POV_BAPTISM_RAW.mp4", 5.6, .57)]
a = []; [a.extend(["-ss", str(c[1]), "-t", "2.6", "-i", c[0]]) for c in C]
fc = ";".join(f"[{i}:v]fps=30,scale=1080:1920,crop=356:1920:{int(1080 * c[2] - 178)}:0,setsar=1,setpts=PTS-STARTPTS[a{i}]" for i, c in enumerate(C))
subprocess.run(["ffmpeg", "-v", "error", "-y", *a, "-filter_complex", fc + ";color=white:s=1080x1920:r=30:d=2.5[b];[b][a0]overlay=0:0[c];[c][a1]overlay=362:0[e];[e][a2]overlay=724:0,format=yuv420p[v]", "-map", "[v]", "-t", "2.4", "-c:v", "libx264", "-crf", "14", "-color_range", "tv", M + "/trio.mp4"], check=True)
