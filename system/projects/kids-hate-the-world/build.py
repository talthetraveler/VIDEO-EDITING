"""Kids gift montage after Dfu49J7I_P2 ("If you want to hate the world, watch the news").
Preview: 540x960, 30 fps, the reference's own audio (preview only). Source is read-only."""
import os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
P = os.path.dirname(os.path.abspath(__file__))
Z = 'A:/COPY 12/Africa Tour - Ethiopia, tanz, vic falls/iCloud Photos/'
REF = 'C:/Users/taldo/Downloads/videos to edit/assets/references/ig-2026-11-21/Dfu49J7I_P2.mp4'
FINAL = os.environ.get('FINAL') == '1'
W, H, FPS = (1080, 1920, 30) if FINAL else (540, 960, 30)
K = W / 540
# shot lengths = the reference's own cut points (2.4 5.17 9.87 12.5 14.2 17.23 20.93 23.0 28.0)
A = 'A:/COPY 12/'
PRE = {'IMG_3263.MP4': 'transpose=1,'}  # stored sideways with no rotation tag
# v4 (Tal 2026-11-21): the food shot opens, then kids from all over the world. (path, in, dur, crop-centre x 0-1)
SHOTS = [(Z + 'IMG_7233.MP4', 46.0, 2.4, 0.5),
         # v6 (Tal 2026-11-22): every shot must SHOW the giving; Cuba receiver-only shots out
         (A + 'JAMAICA/GOPRO VLOG/DJI_20251124004142_0261_D.MP4', 22.5, 2.77, 0.6),
         (Z + 'IMG_7233.MP4', 160.0, 4.7, 0.5),
         (A + 'Laos/IPHONE CLIPS/IMG_6853.MOV', 0.6, 2.63, 0.5),
         (A + 'Jordan q/goprp VLOG/GX011943.MP4', 4.0, 1.7, 0.93),
         (A + 'JAMAICA/GOPRO VLOG/DJI_20251124185503_0298_D.MP4', 12.4, 3.03, 0.5),
         (A + 'JAMAICA/GOPRO VLOG/DJI_20251124004316_0262_D.MP4', 7.5, 3.7, 0.5),
         (Z + 'IMG_7233.MP4', 208.5, 2.07, 0.5),
         (Z + 'IMG_7233.MP4', 384.0, 5.0, 0.5)]
LINES = [('If you want to hate the world,', 0.0), ('watch the news.', None), ('', None),
         ('If you want to love the world,', None), ('TRAVEL IT \u2764\ufe0f', None)]
CPS = 30.0  # Tal 2026-11-21: captions come up right away
tmp = os.path.join(P, '_tmp'); os.makedirs(tmp, exist_ok=True)

def run(a): subprocess.run(a, check=True)

# 1. picture: each shot cut and scaled, then joined
parts = []
for i, (src, t, d, cx) in enumerate(SHOTS):
    o = os.path.join(tmp, f's{i}.mp4'); parts.append(o)
    nf = round(d * FPS)
    run(['ffmpeg', '-v', 'error', '-y', '-ss', str(t), '-i', src, '-frames:v', str(nf), '-an',
         '-vf', PRE.get(os.path.basename(src), '') + f'scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H}:(iw-{W})*{cx}:(ih-{H})/2,fps={FPS},format=yuv420p,colorspace=all=bt709:iall=bt709:range=tv',
         '-c:v', 'libx264', '-crf', '14' if FINAL else '20', '-preset', 'veryfast', o])
lst = os.path.join(tmp, 'list.txt')
open(lst, 'w').write(''.join(f"file '{p}'\n" for p in parts))
pic = os.path.join(tmp, 'pic.mp4')
run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', pic])

# 2. the typed quote: one PNG per new character, concat with durations
S = 2 if FINAL else 3
f = ImageFont.truetype('C:/Windows/Fonts/georgiab.ttf', int(22 * S * K))
emo = ImageFont.truetype('C:/Windows/Fonts/seguiemj.ttf', int(17 * S * K))
lh = int(29 * S * K); top = int(H * 0.70 * S) - 2 * lh
events = []  # (time, typed-count per line)
t = None
full = [l for l, _ in LINES]
counts = [0] * len(LINES)
for li, (txt, start) in enumerate(LINES):
    if start is not None: t = start
    for k in range(1, len(txt) + 1):
        counts[li] = k
        events.append((t, list(counts))); t += 1 / CPS
    if txt == '': t += 0.1

def draw(cnt):
    img = Image.new('RGBA', (W * S, H * S), (0, 0, 0, 0))
    sh = Image.new('RGBA', img.size, (0, 0, 0, 0))
    d, ds = ImageDraw.Draw(img), ImageDraw.Draw(sh)
    for li, n in enumerate(cnt):
        s = full[li][:n]
        if not s: continue
        heart = '\u2764' in s
        body = s.replace('\u2764\ufe0f', '').replace('\u2764', '').rstrip() + (' ' if heart else '')
        fw = d.textlength(full[li].replace('\u2764\ufe0f', '').rstrip() + ' ', font=f) + (emo.size if '\u2764' in full[li] else 0)
        x = (W * S - fw) / 2; y = top + li * lh
        ds.text((x + 2 * S * K, y + 3 * S * K), body, font=f, fill=(0, 0, 0, 170))
        d.text((x, y), body, font=f, fill=(255, 255, 255, 255), stroke_width=int(1.6 * S * K), stroke_fill=(20, 20, 20, 230))
        if heart:
            d.text((x + d.textlength(body, font=f), y + 4 * S * K), '\u2764\ufe0f', font=emo, embedded_color=True)
    sh = sh.filter(ImageFilter.GaussianBlur(3 * S * K))
    return Image.alpha_composite(sh, img).resize((W, H), Image.LANCZOS)

clst = os.path.join(tmp, 'cap.txt'); rows = []
blank = os.path.join(tmp, 'c_blank.png'); Image.new('RGBA', (W, H), (0, 0, 0, 0)).save(blank)
rows.append((blank, events[0][0]))
for i, (tt, cnt) in enumerate(events):
    pth = os.path.join(tmp, f'c{i:03d}.png'); draw(cnt).save(pth)
    nxt = events[i + 1][0] if i + 1 < len(events) else 28.0
    rows.append((pth, nxt - tt))
with open(clst, 'w') as fh:
    for p_, d_ in rows: fh.write(f"file '{p_}'\nduration {d_:.4f}\n")
    fh.write(f"file '{rows[-1][0]}'\n")
cap = os.path.join(tmp, 'cap.mov')
run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', clst, '-vf', f'fps={FPS},format=rgba',
     '-c:v', 'png', cap])

# 3. composite + the reference's audio (preview only)
out = os.path.join(P, 'final.mp4' if FINAL else 'preview.mp4')
run(['ffmpeg', '-v', 'error', '-y', '-i', pic, '-i', cap, '-i', REF, '-filter_complex', '[0][1]overlay=0:0:shortest=1[v]',
     '-map', '[v]', '-map', '2:a', '-t', '28.0', '-c:v', 'libx264', '-crf', '18' if FINAL else '23', '-preset', 'medium',
     '-pix_fmt', 'yuv420p', '-color_range', 'tv', '-c:a', 'aac', '-b:a', '128k', '-movflags', '+faststart', out])
print('wrote', out)
