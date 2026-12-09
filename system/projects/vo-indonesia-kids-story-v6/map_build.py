"""map_build.py <project_dir> [land_at_seconds] [dur]: Bromo -> Jakarta route map as a full-frame 1080x1920 30 fps clip (gfx/map_java.mp4).
Same look as the skate story map (gfx_build.py): dark band, Natural Earth 110m land (public domain) in translucent white with a light stroke,
yellow route line drawing with a dot riding its tip, yellow pins with a pulse ring, white ExtraBold caps labels. The route is illustrative
(an arc across Java), not his road. BROMO pin is up from frame 0; the line draws and the JAKARTA pin pops exactly at land_at seconds."""
import json, math, os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
P = sys.argv[1]
LAND_AT = float(sys.argv[2]) if len(sys.argv) > 2 else 1.4
DUR = float(sys.argv[3]) if len(sys.argv) > 3 else 3.6
FPS, W, H = 30, 1080, 1920
os.makedirs(f'{P}/gfx/mapf', exist_ok=True)
geo = json.load(open('C:/Users/taldo/Downloads/videos to edit/system/projects/vo-skate-across-the-world/gfx/ne_110m_land.geojson', encoding='utf8'))
LON0, LON1, LAT0, LAT1 = 104.6, 116.2, -10.2, -4.4      # window around Java
MX0, MX1 = 40, 1040
sc = (MX1 - MX0) / (LON1 - LON0)
MY0 = 960 - (LAT1 - LAT0) * sc / 2
def xy(lon, lat):
    return (MX0 + (lon - LON0) * sc, MY0 + (LAT1 - lat) * sc)
polys = []
for f in geo['features']:
    g = f['geometry']
    for p in (g['coordinates'] if g['type'] == 'MultiPolygon' else [g['coordinates']]):
        r = p[0]
        if max(c[0] for c in r) < LON0 - 5 or min(c[0] for c in r) > LON1 + 5:
            if not (min(c[0] for c in r) < LON1 and max(c[0] for c in r) > LON0):
                continue
        polys.append([xy(*c) for c in r])
A, B = (112.95, -7.94), (106.85, -6.20)                    # Mount Bromo, Jakarta
pa, pb = xy(*A), xy(*B)
ctrl = ((pa[0] + pb[0]) / 2, min(pa[1], pb[1]) - 140)      # arc bowing north (up)
def bez(t):
    return ((1-t)**2*pa[0] + 2*(1-t)*t*ctrl[0] + t*t*pb[0], (1-t)**2*pa[1] + 2*(1-t)*t*ctrl[1] + t*t*pb[1])
F = ImageFont.truetype('A:/CLAUDE WORK/reels/shorts/fonts/Poppins-ExtraBold.ttf', 64)
# static base
base = Image.new('RGB', (W, H), (34, 46, 70))   # mean luma must stay >= 40 or vo_build4's dark pass drops the shot
grad = Image.new('L', (1, H))
for y in range(H):
    grad.putpixel((0, y), int(40 * (1 - abs(y - 960) / 960)))
base = Image.composite(Image.new('RGB', (W, H), (52, 68, 100)), base, grad.resize((W, H)))
lay = Image.new('RGBA', (W, H), (0, 0, 0, 0))
d = ImageDraw.Draw(lay)
for p in polys:
    if len(p) > 2:
        d.polygon(p, fill=(255, 255, 255, 43), outline=(255, 255, 255, 97))
        d.line(p + [p[0]], fill=(255, 255, 255, 97), width=2)
base = Image.alpha_composite(base.convert('RGBA'), lay)
YEL = (255, 214, 10)
def ease(t):
    return 1 - (1 - t) ** 3
def pin(img, p, lab, k, pulse, below=False):
    dd = ImageDraw.Draw(img)
    s = 0.6 + 0.4 * ease(min(1, k)) if k < 1 else 1.0
    if k <= 0:
        return
    al = int(255 * min(1, k * 1.6))
    r = 16 * s
    if pulse is not None:
        rr = 16 + 46 * pulse
        dd.ellipse([p[0]-rr, p[1]-rr, p[0]+rr, p[1]+rr], outline=YEL + (int(200 * (1 - pulse)),), width=4)
    dd.ellipse([p[0]-r-5, p[1]-r-5, p[0]+r+5, p[1]+r+5], fill=(0, 0, 0, int(al*.5)))
    dd.ellipse([p[0]-r, p[1]-r, p[0]+r, p[1]+r], fill=YEL + (al,))
    w = F.getlength(lab)
    tx = min(max(p[0] - w / 2, 30), W - 30 - w)
    ty = p[1] + (40 if below else -110)
    dd.text((tx, ty), lab, font=F, fill=(255, 255, 255, al), stroke_width=6, stroke_fill=(0, 0, 0, al))
N = round(DUR * FPS)
DRAW0, DRAW1 = 0.25, LAND_AT
for i in range(N):
    t = i / FPS
    im = base.copy()
    dd = ImageDraw.Draw(im)
    u = 0 if t < DRAW0 else min(1, (t - DRAW0) / max(0.05, DRAW1 - DRAW0))
    u = ease(u) if u < 1 else 1
    if u > 0:
        pts = [bez(j / 80 * u) for j in range(81)]
        for k in range(0, 80, 2):                          # dashed trail like the skate route
            dd.line([pts[k], pts[k + 1]], fill=YEL + (255,), width=8)
        tip = pts[-1]
        if u < 1:
            dd.ellipse([tip[0]-11, tip[1]-11, tip[0]+11, tip[1]+11], fill=(255, 255, 255, 255))
    pin(im, pa, 'BROMO', min(1, t / 0.25), ((t % 1.2) / 1.2), below=True)
    kb = 0 if t < LAND_AT else min(1, (t - LAND_AT) / 0.2)
    pin(im, pb, 'JAKARTA', kb, (min(1, (t - LAND_AT) / 0.8) if t >= LAND_AT else None), below=False)
    im.convert('RGB').save(f'{P}/gfx/mapf/f{i:04d}.png')
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-framerate', str(FPS), '-i', f'{P}/gfx/mapf/f%04d.png', '-c:v', 'libx264', '-preset', 'medium', '-crf', '18',
                '-pix_fmt', 'yuv420p', '-color_range', 'tv', f'{P}/gfx/map_java.mp4'], check=True, stdin=subprocess.DEVNULL)
print('map', f'{P}/gfx/map_java.mp4', N, 'frames, lands', LAND_AT)
