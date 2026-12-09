"""scan.py cand.json first last out.jpg : for candidates first..last-1, 8 frames spread across the beat window (270x480 crop like songcut), labelled with index and time."""
import json, subprocess, sys, io
from PIL import Image, ImageDraw
c = json.load(open(sys.argv[1])); a, b = int(sys.argv[2]), int(sys.argv[3])
W, H = 135, 240
rows = []
for i in range(a, b):
    x = c[i]; t0 = x['in'] or 0; t1 = x['out'] or t0 + 6
    xs = x['x'] if x['x'] is not None else .5
    row = Image.new('RGB', (8 * W, H))
    for k in range(8):
        t = t0 + (t1 - t0) * (k + .5) / 8
        vf = f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H}:(iw-{W})*{xs}:(ih-{H})*0.5"
        r = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{t:.2f}', '-i', x['clip'], '-frames:v', '1', '-vf', vf, '-f', 'image2pipe', '-vcodec', 'png', '-'], capture_output=True, stdin=subprocess.DEVNULL)
        try: im = Image.open(io.BytesIO(r.stdout)).convert('RGB')
        except Exception: im = Image.new('RGB', (W, H), (90, 0, 0))
        d = ImageDraw.Draw(im); d.rectangle([0, 0, 70, 11], fill=(0, 0, 0)); d.text((2, 0), f'{i}:{t:.1f}', fill=(255, 255, 0))
        row.paste(im, (k * W, 0))
    rows.append(row)
S = Image.new('RGB', (8 * W, H * len(rows)))
for i, r in enumerate(rows): S.paste(r, (0, i * H))
S.save(sys.argv[4], quality=82); print(sys.argv[4])
