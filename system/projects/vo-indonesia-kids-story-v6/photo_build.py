"""photo_build.py <project_dir>: slow push-in (Ken Burns) clips, 1080x1920 30 fps, 4.0 s each, from Tal's own HEIC photos
(Frame.io originals in frameio-only-dl, decoded to PNG in work/vo-indonesia-kids-story-v6/heic). Scale 1.00 -> 1.08, toward a focus point."""
import os, subprocess, sys
from PIL import Image
P = sys.argv[1]
SRC = 'A:/CLAUDE WORK/reels/shorts/work/vo-indonesia-kids-story-v6/heic/'
JOBS = [  # name, focus x, focus y (fractions of the photo)
    ('IMG_5860', 0.50, 0.62),   # the kids drawing on the floor of their house
    ('IMG_5864', 0.42, 0.62),   # the sign: "Tal and Carmen / thank you / I happy / Bule and local"
    ('IMG_5866', 0.50, 0.55),   # the drawing: "I love you, Tal and Carmen"
]
FPS, DUR, W, H = 30, 4.0, 1080, 1920
os.makedirs(f'{P}/gfx', exist_ok=True)
for name, fx, fy in JOBS:
    im = Image.open(SRC + name + '.png').convert('RGB')
    iw, ih = im.size
    cw, ch = (iw, iw * 16 / 9) if iw * 16 / 9 <= ih else (ih * 9 / 16, ih)   # largest 9:16 window
    fd = f'{P}/gfx/kb_{name}'
    os.makedirs(fd, exist_ok=True)
    N = round(FPS * DUR)
    for i in range(N):
        t = i / (N - 1)
        z = 1.0 + 0.08 * (t * t * (3 - 2 * t))
        w, h = cw / z, ch / z
        cx = min(max(fx * iw, w / 2), iw - w / 2)
        cy = min(max(fy * ih, h / 2), ih - h / 2)
        im.crop((cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2)).resize((W, H), Image.LANCZOS).save(f'{fd}/f{i:04d}.jpg', quality=92)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-framerate', str(FPS), '-i', f'{fd}/f%04d.jpg', '-c:v', 'libx264', '-preset', 'medium', '-crf', '18',
                    '-pix_fmt', 'yuv420p', '-color_range', 'tv', f'{P}/gfx/kb_{name}.mp4'], check=True, stdin=subprocess.DEVNULL)
    print('kb', name)
