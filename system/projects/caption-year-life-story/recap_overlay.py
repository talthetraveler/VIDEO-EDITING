"""recap_overlay.py <edit.json> <in.mp4> <out.mp4>
Life-recap text (refs DPPK-APD1vX / DYcuwNTMSEf / DPHe1svk772): white bold sans, thin black outline + soft shadow, centred,
top third (first line at ~19% of height), hard swap per shot, no animation. Drawn at 1080x1920, scaled to the input.
The live sound is dropped: the spec's "music" file is the only audio (fade in 0.2 s, out 1.5 s, loudnorm -14 LUFS).
The source files are only read."""
import json, os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter

SPEC, INP, OUT = sys.argv[1:4]
S = json.load(open(SPEC, encoding='utf8'))
OD = os.path.join(os.path.dirname(os.path.abspath(SPEC)), 'overlay')
os.makedirs(OD, exist_ok=True)
FONT = 'A:/CLAUDE WORK/reels/shorts/fonts/Poppins-Bold.ttf'
SIZE, Y0, STROKE = 64, 360, 4


def probe(p):
    r = json.loads(subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height:format=duration',
                                   '-of', 'json', p], capture_output=True, text=True).stdout)
    return r['streams'][0]['width'], r['streams'][0]['height'], float(r['format']['duration'])


def draw(text, path):
    lines = text.split('\n')
    font = ImageFont.truetype(FONT, SIZE)
    while max(font.getlength(l) for l in lines) > 940:
        font = ImageFont.truetype(FONT, font.size - 2)
    lh = font.size * 1.18
    sh = Image.new('RGBA', (1080, 1920), (0, 0, 0, 0))
    ds = ImageDraw.Draw(sh)
    for i, l in enumerate(lines):
        x = (1080 - font.getlength(l)) / 2
        ds.text((x + 2, Y0 + i * lh + 4), l, font=font, fill=(0, 0, 0, 170), stroke_width=STROKE + 2, stroke_fill=(0, 0, 0, 170))
    im = Image.alpha_composite(Image.new('RGBA', (1080, 1920), (0, 0, 0, 0)), sh.filter(ImageFilter.GaussianBlur(5)))
    d = ImageDraw.Draw(im)
    for i, l in enumerate(lines):
        x = (1080 - font.getlength(l)) / 2
        d.text((x, Y0 + i * lh), l, font=font, fill=(255, 255, 255, 255), stroke_width=STROKE, stroke_fill=(0, 0, 0, 255))
    im.save(path)


W, H, dur = probe(INP)
FPS = 30
nfr = round(dur * FPS)
ov = sorted(S['overlays'], key=lambda o: o['t0'])
blank = f'{OD}/blank.png'
Image.new('RGBA', (1080, 1920), (0, 0, 0, 0)).save(blank)
seq, cur = [], 0
for i, o in enumerate(ov):
    f0 = round(o['t0'] * FPS)
    f1 = min(round(o['t1'] * FPS), nfr) if i + 1 == len(ov) else min(round(ov[i + 1]['t0'] * FPS), nfr)
    if i + 1 == len(ov):
        f1 = nfr
    if f1 <= f0:
        continue
    p = f'{OD}/o{i:03d}.png'
    draw(o['text'], p)
    if f0 > cur:
        seq.append((blank, f0 - cur))
    seq.append((p, f1 - f0))
    cur = f1
if cur < nfr:
    seq.append((blank, nfr - cur))
lst = f'{OD}/seq.txt'
with open(lst, 'w') as f:
    f.write('ffconcat version 1.0\n')
    for p, n in seq:
        f.write(f"file '{p}'\nduration {n / FPS:.5f}\n")
    f.write(f"file '{seq[-1][0]}'\n")
fo = max(dur - 1.5, 0)
fc = (f"[1:v]fps={FPS},scale={W}:{H}:flags=lanczos,format=rgba[o];[0:v][o]overlay=0:0:eof_action=pass:format=auto,format=yuv420p[v];"
      f"[2:a]atrim=0:{dur:.3f},asetpts=N/SR/TB,afade=t=in:d=0.2,afade=t=out:st={fo:.3f}:d=1.5,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[a]")
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', INP, '-f', 'concat', '-safe', '0', '-i', lst, '-i', S['music'], '-filter_complex', fc,
                '-map', '[v]', '-map', '[a]', '-frames:v', str(nfr), '-c:v', 'libx264', '-preset', 'medium', '-crf', '18' if W >= 1080 else '27',
                '-r', str(FPS), '-color_range', 'tv', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709',
                '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', OUT], check=True, stdin=subprocess.DEVNULL)
print('recap overlay + music done', OUT, len(ov), 'lines', round(dur, 2), 's')
