"""promo_grid.py [out.mp4] [duration]: a 3x3 wall of Tal's REAL business promo videos popping in one by one (fade + slide up),
then all playing, on the gfx-kit dark backdrop. 1080x1920, 30 fps, H.264, no audio. For survive-series-intro shot 15
('within five minutes I can have a professional video for a business'). A RENDER: queue it, never by hand.
Every tile is a clip from his own edited business videos on the hard drive (A:/COPY 12/<country>/edited ...), read-only."""
import json, os, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw

OUT = sys.argv[1] if len(sys.argv) > 1 else 'A:/CLAUDE WORK/reels/shorts/work/survive-series-intro-gfx/promo_grid.mp4'
_tj = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'timing.json')   # written by set_timing.py from the voice take
DUR = float(sys.argv[2]) if len(sys.argv) > 2 else (json.load(open(_tj))['grid_duration'] if os.path.exists(_tj) else 4.6)
OD = os.path.dirname(OUT)
os.makedirs(OD, exist_ok=True)
C = 'A:/COPY 12/'
# (path, in-point s, what it is) - order = reading order of the grid
TILES = [
    (C + 'PHILLIPINES/edited content/copy_5A678878-76C9-434C-957A-0378E647D1E6.MP4', 4.5, 'Philippines: resort bar, bartender shaking a drink'),
    (C + 'PHILLIPINES/edited content/copy_618BA334-610F-4316-BC74-2BCC67D6F9FD.MP4', 6.5, 'Philippines: pizza going into a wood oven'),
    (C + 'PHILLIPINES/edited content/copy_445B1FC8-C5B7-4BE1-8ABE-52D0B89A5FA7.MP4', 8.5, 'Philippines: Cent-Rale restaurant skewers'),
    (C + 'Greece/edited vidoes/06836A05-AE7A-4981-A7F5-455877C11329.MP4', 6.5, 'Greece: private boat tour, Lefkada'),
    (C + 'Turkey/edited videos/copy_E9193490-8247-4D7C-BD67-138065D226E0.MOV', 3.5, 'Turkey: hillside hotel with pool'),
    (C + 'indonesia/edited content/copy_C1D7E575-EA3B-4D20-AF60-BC5AF9893BC6.MP4', 8.5, 'Indonesia: restaurant interior'),
    (C + 'indonesia/edited content/copy_45C33202-2FA4-417A-A686-0C55D96B7BB6.MP4', 2.5, 'Indonesia: jungle hostel pool from the drone'),
    (C + 'cuba/short form edite d/copy_698BE7D0-0B05-4627-951E-00AB39F3ED2C.MOV', 6.5, 'Cuba: cafe interior'),
    (C + 'PHILLIPINES/edited content/copy_2D63AA3C-2AF6-4274-B1A0-690AB5C9E5C9.MOV', 6.5, 'Philippines: burger at a hostel restaurant'),
]
POP_ORDER = [4, 0, 2, 6, 8, 1, 5, 3, 7]          # centre, corners, then edges
T_FIRST, T_STEP, T_IN = 0.12, 0.13, 0.22
TW, TH, GAP = 320, 568, 20
X0 = (1080 - (3 * TW + 2 * GAP)) // 2
Y0 = (1920 - (3 * TH + 2 * GAP)) // 2
HDR = 'zscale=tin=arib-std-b67:min=bt2020nc:pin=bt2020:rin=tv:t=linear:npl=100,format=gbrpf32le,zscale=p=bt709,tonemap=tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p,'

# backdrop like the kit's: dark radial, warm glow low-left, cool glow top-right, vignette
yy, xx = np.mgrid[0:1920, 0:1080].astype(np.float32)
d = np.sqrt(((xx - 540) / 1080) ** 2 + ((yy - 690) / 1300) ** 2)
base = np.clip(1 - d / 0.9, 0, 1)[..., None] * np.array([26, 31, 43], np.float32) + np.array([5, 6, 10], np.float32)
g1 = np.exp(-(((xx - 300) ** 2 + (yy - 1250) ** 2) / (2 * 520 ** 2)))[..., None] * np.array([255, 190, 40], np.float32) * 0.16
g2 = np.exp(-(((xx - 900) ** 2 + (yy - 200) ** 2) / (2 * 480 ** 2)))[..., None] * np.array([90, 140, 255], np.float32) * 0.10
Image.fromarray(np.clip(base + g1 + g2, 0, 255).astype(np.uint8)).save(f'{OD}/grid_bg.png')
m = Image.new('L', (TW, TH), 0)
ImageDraw.Draw(m).rounded_rectangle((0, 0, TW - 1, TH - 1), radius=34, fill=255)
m.save(f'{OD}/grid_mask.png')

args = ['ffmpeg', '-v', 'error', '-y', '-threads', '2', '-loop', '1', '-framerate', '30', '-t', f'{DUR:.3f}', '-i', f'{OD}/grid_bg.png',
        '-loop', '1', '-framerate', '30', '-t', f'{DUR:.3f}', '-i', f'{OD}/grid_mask.png']
fc, log = [], []
fc.append(f'[1:v]format=gray,split={len(TILES)}' + ''.join(f'[m{k}]' for k in range(len(TILES))))
for k, (p, ss, what) in enumerate(TILES):
    tr = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=color_transfer:format=duration', '-of', 'json', p],
                        capture_output=True, text=True).stdout
    j = json.loads(tr)
    hdr = j['streams'][0].get('color_transfer') == 'arib-std-b67'
    L = float(j['format']['duration'])
    assert ss + DUR <= L, f'{p}: in {ss} + {DUR} > {L}'
    args += ['-ss', f'{ss:.3f}', '-t', f'{DUR + 0.1:.3f}', '-i', p]
    t0 = T_FIRST + T_STEP * POP_ORDER.index(k)
    r, c = divmod(k, 3)
    x, y = X0 + c * (TW + GAP), Y0 + r * (TH + GAP)
    fc.append(f'[{k + 2}:v]{HDR if hdr else ""}fps=30,scale={TW}:{TH}:force_original_aspect_ratio=increase:flags=lanczos,crop={TW}:{TH},setsar=1,'
              f'format=yuva420p[v{k}];[v{k}][m{k}]alphamerge,fade=t=in:st={t0:.3f}:d={T_IN}:alpha=1[t{k}]')
    log.append(dict(tile=k, row=r, col=c, appears=round(t0, 3), clip=p, **{'in': ss}, what=what, hdr=hdr))
prev = '0:v'
for k in range(len(TILES)):
    t0 = T_FIRST + T_STEP * POP_ORDER.index(k)
    r, c = divmod(k, 3)
    x, y = X0 + c * (TW + GAP), Y0 + r * (TH + GAP)
    fc.append(f"[{prev}][t{k}]overlay=x={x}:y='{y}+70*pow(max(0,min(1,1-(t-{t0:.3f})/{T_IN})),2)':eval=frame:eof_action=pass[o{k}]")
    prev = f'o{k}'
fc.append(f'[{prev}]format=yuv420p[v]')
args += ['-filter_complex', ';'.join(fc), '-map', '[v]', '-t', f'{DUR:.3f}', '-r', '30', '-c:v', 'libx264', '-preset', 'medium', '-crf', '18',
         '-pix_fmt', 'yuv420p', '-color_range', 'tv', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-an', OUT]
subprocess.run(args, check=True, stdin=subprocess.DEVNULL)
json.dump(dict(out=OUT, duration=DUR, tiles=log), open(OUT[:-4] + '.json', 'w', encoding='utf8'), indent=1)
print('grid done', OUT, DUR, 's', len(TILES), 'tiles')
