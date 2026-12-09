"""make_t.py - montage builder for the 2026-11-12 template reels (country-template-reels.md).
A per-batch COPY of A:/CLAUDE WORK/reels/shorts/work/_v5mont/make.py (the shared tool is not edited). Same half-beat grid, HDR tonemap, per-shot
exposure match, look chain and dark-shot drop, plus what the six template reels need and make.py lacks:
  - stills as beats (push-in), "band" mode (16:9 or 3:2 picture on black, never cropped to fill), per-beat small caption under the band,
  - "fr" (frames) per beat for flash openers shorter than a half beat, "rot" for sideways Sony clips, "audio": true to keep a clip's own sound,
  - title styles: pov_small | serif_big | cond_stroke | welcome (the three viral presets Tal screenshotted + the Welcome-to template).
python make_t.py <edit.json>            -> preview.mp4 (540x960) next to the spec
MAKE_DRY=1 python make_t.py <edit.json> -> cut table, lumas, sharpness (Laplacian var @320 px, flag < 60) only, no encode
REEL_FULL_OUT=<mp4> python make_t.py .. -> 1080x1920 master there (coordinator only)"""
import json, os, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps
sys.stdout.reconfigure(encoding='utf8')
SPEC = sys.argv[1]
S = json.load(open(SPEC, encoding='utf8'))
PROJ = os.path.dirname(os.path.abspath(SPEC))
FULL = os.environ.get('REEL_FULL_OUT')
DRY = os.environ.get('MAKE_DRY')
W = f"A:/CLAUDE WORK/reels/shorts/work/{S['name']}" + ('_1080' if FULL else '')
FPS = 30
FD = 'A:/CLAUDE WORK/reels/shorts/fonts/'
WF = 'C:/Windows/Fonts/'
HDR = 'zscale=tin=arib-std-b67:min=bt2020nc:pin=bt2020:rin=tv:t=linear:npl=100,format=gbrpf32le,zscale=p=bt709,tonemap=tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p,'
LOOKS = {
 'A': "curves=all='0/0.00 0.5/0.47 1/0.98',eq=contrast=1.10:saturation=0.95:gamma=1.0,colorbalance=rs=-0.03:bs=0.04:rm=0.03:gm=-0.02:bm=-0.03:rh=-0.02:bh=0.03",
 'B': "eq=contrast=1.15:saturation=1.30:gamma=1.0,colorbalance=rs=0.06:bs=-0.06:rm=0.02:bm=-0.02:rh=0.10:bh=-0.10",
 # DeyXUv9uY4k / DdHYDeaRTLL cinematic: lifted-nothing film curve, teal shadows, cream highlights, desaturated (measured, see country-template-reels.md)
 'film': "curves=all='0/0.055 0.12/0.11 0.5/0.49 0.82/0.78 1/0.865',colorbalance=rs=-0.02:bs=0.035:rm=0.02:bm=-0.02:rh=0.04:gh=0.02:bh=-0.06,eq=saturation=0.95",
 'cine': "curves=all='0/0.02 0.25/0.19 0.5/0.49 0.8/0.84 1/0.97',eq=contrast=1.12:saturation=1.10,colorbalance=rs=-0.05:gs=0.01:bs=0.06:rm=0.03:gm=0.02:bm=-0.04:rh=0.03:bh=-0.02,vignette=PI/5",   # Tal 2026-11-12: 'super cinematic' - teal shadows, deep greens
 'none': '',
}
IMG = ('.jpg', '.jpeg', '.png')
os.makedirs(W, exist_ok=True)


def run(c):
    subprocess.run(c, stdin=subprocess.DEVNULL, check=True)


def probe(p):
    if p.lower().endswith(IMG):
        return 1e9, False
    j = json.loads(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'stream=codec_type,color_transfer:format=duration', '-of', 'json', p],
                                  capture_output=True, text=True, stdin=subprocess.DEVNULL).stdout)
    v = [s for s in j['streams'] if s['codec_type'] == 'video'][0]
    return float(j['format']['duration']), v.get('color_transfer') == 'arib-std-b67'


def grab(p, t, hdr, rot):
    vf = (HDR if hdr else '') + (rot + ',' if rot else '') + 'scale=320:-2'
    cmd = ['ffmpeg', '-v', 'error'] + ([] if p.lower().endswith(IMG) else ['-ss', f'{t:.3f}']) + ['-i', p, '-frames:v', '1', '-vf', vf, '-f', 'image2pipe', '-vcodec', 'png', '-']
    r = subprocess.run(cmd, capture_output=True, stdin=subprocess.DEVNULL).stdout
    import io
    try:
        return Image.open(io.BytesIO(r)).convert('L')
    except Exception:
        return None


def meas(p, t, hdr, rot):
    im = grab(p, t, hdr, rot)
    if im is None:
        return None, None
    a = np.asarray(im, dtype=np.float32)
    l = a[1:-1, 1:-1] * -4 + a[:-2, 1:-1] + a[2:, 1:-1] + a[1:-1, :-2] + a[1:-1, 2:]
    return float(a.mean()), float(l.var())


HBF = FPS * 60 / S['bpm'] / 2   # frames per half beat
FLOOR = S.get('dark_floor', 40)
keep, log = [], []
for i, b in enumerate(S['beats']):
    still = b['clip'].lower().endswith(IMG)
    dur, hdr = probe(b['clip'])
    nfr = b['fr'] if 'fr' in b else round(b['hb'] * HBF)
    need = nfr / FPS * b.get('speed', 1.0)
    m, lap = meas(b['clip'], b.get('in', 0) + min(0.3, need / 2), hdr, b.get('rot'))
    ok = m is not None and m >= FLOOR and (still or b['in'] + need <= dur - 0.05)
    soft = '' if (lap is None or lap >= 60) else ' SOFT'
    log.append(f"{i:2d} {'KEEP' if ok else 'DROP'} {b['clip'].split('/')[-1]}@{b.get('in', 0)} {need:.2f}s luma {m if m is None else round(m)} lap {lap if lap is None else round(lap)}{soft} hdr {hdr} | {b.get('why', '')}")
    if ok:
        keep.append(dict(b, _hdr=hdr, _m=m, _n=nfr, _still=still))
cum = [0]
for b in keep:
    cum.append(cum[-1] + b['_n'])
total = cum[-1] / FPS
print('\n'.join(log))
print('kept', len(keep), 'of', len(S['beats']), 'total', round(total, 2), 's, cuts/min', round(len(keep) / total * 60, 1), 'cuts', [round(c / FPS, 2) for c in cum])
if DRY:
    sys.exit(0)

# ---------------- text
def tfont(name, size):
    return ImageFont.truetype(name if name[1:3] == ':/' else WF + name, size)


def text_png(lines, style, path, size=(1080, 1920), y=None):
    """The three viral presets (Tal's screenshot) + the Welcome-to template. All measured/specified in country-template-reels.md."""
    im = Image.new('RGBA', size, (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    if style == 'pov_small':      # small lowercase white, centred, soft shadow (DYk_VCsshJA / tiktok / DY9x): Poppins SemiBold 38
        f = tfont(FD + 'Poppins-SemiBold.ttf', 38); lh = 52; y = y or 640; stroke = 0; fill = (255, 255, 255, 255); track = 0
    elif style == 'serif_big':    # big white serif, 2-3 lines: Georgia Bold 96, soft shadow, no stroke
        f = tfont('georgiab.ttf', 96); lh = 112; y = y or 520; stroke = 0; fill = (255, 255, 255, 255); track = 0
    elif style == 'cond_stroke':  # bold condensed caps with a stroke: Impact 104, black stroke 8
        f = tfont('impact.ttf', 104); lh = 118; y = y or 520; stroke = 8; fill = (255, 255, 255, 255); track = 0
    elif style == 'welcome':      # DCB2GfbsCFZ: small white serif caps, letter-spaced 7 px, no outline: Georgia 34
        f = tfont('georgia.ttf', 34); lh = 50; y = y or 880; stroke = 0; fill = (255, 255, 255, 255); track = 7
    else:
        raise SystemExit('unknown title style ' + style)

    def width(s):
        return sum(f.getlength(c) + track for c in s) - track
    sh = Image.new('RGBA', size, (0, 0, 0, 0)); ds = ImageDraw.Draw(sh)
    for n, l in enumerate(lines):
        x = (size[0] - width(l)) / 2
        for c in l:
            ds.text((x, y + n * lh + 3), c, font=f, fill=(0, 0, 0, 150), stroke_width=stroke, stroke_fill=(0, 0, 0, 150))
            if stroke:
                d.text((x, y + n * lh), c, font=f, fill=fill, stroke_width=stroke, stroke_fill=(0, 0, 0, 255))
            else:
                d.text((x, y + n * lh), c, font=f, fill=fill)
            x += f.getlength(c) + track
    im = Image.alpha_composite(sh.filter(ImageFilter.GaussianBlur(5)), im)
    im.save(path)


def cap_png(text, path):
    f = tfont(FD + 'Poppins-SemiBold.ttf', 32)
    im = Image.new('RGBA', (1080, 1920), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.text(((1080 - f.getlength(text)) / 2, S.get('cap_y', 1330)), text, font=f, fill=(255, 255, 255, 255))
    im.save(path)


BAND = S.get('band')            # e.g. 16/9 or 1.5 : picture sits in a band on black, never cropped to fill 9:16
FL = S.get('look', 'film')
fl = []
for i, b in enumerate(keep):
    n = b['_n']
    out = f'{W}/s{i:02d}.mp4'
    lk = LOOKS[b.get('look', FL)]
    target = b.get('target', S.get('target_luma', 118))
    dl = max(-0.18, min(0.12, (target - b['_m']) / 255.0)) if lk else 0.0
    grade = (f'eq=brightness={dl:.3f},' + lk + ',') if lk else ''
    z = b.get('zoom', 1.0)
    bandon = b.get('band', BAND)
    if bandon:
        bh = int(1080 / bandon / 2) * 2
        geo = f"scale=-2:{int(bh * z / 2) * 2}:flags=lanczos,crop=1080:{bh}:(iw-1080)*{b.get('x', .5)}:(ih-{bh})*{b.get('y', .5)}"
        pad = f",pad=1080:1920:0:{(1920 - bh) // 2}:black"
        capy = (1920 + bh) // 2
    else:
        geo = f"scale=-2:{int(1920 * z / 2) * 2}:flags=lanczos,crop=1080:1920:(iw-1080)*{b.get('x', .5)}:(ih-1920)*{b.get('y', .5)}"
        pad = ''
    if b['_still']:
        src = ['-loop', '1', '-framerate', str(FPS), '-i', b['clip']]
        # still: cover the band/frame, then a slow 5% push-in (the reference stills are static; the push is ours, 5% like mont-faces-of-the-world)
        vf = ((f"scale=1080:{bh}:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:{bh}," if bandon else "scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,") +
              f"scale=iw*1.1:ih*1.1:flags=lanczos,zoompan=z='1+0.05*on/{n}':d=1:x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':s=1080x{bh if bandon else 1920}:fps={FPS},")
        vf += ("scale=out_range=tv," + grade.rstrip(',') + pad + ",format=yuv420p,setsar=1").replace(',,', ',')
        cmd_in = src
    else:
        pre_t = max(0.0, b['in'] - 3.0)
        cmd_in = ['-ss', f'{pre_t:.3f}', '-i', b['clip']]
        sp = b.get('speed', 1.0)
        vf = ((HDR if b['_hdr'] else '') + (b['rot'] + ',' if b.get('rot') else '') + (f'setpts=PTS/{sp},' if sp != 1 else '') + f"fps={FPS},scale=out_range=tv," + grade + geo + pad +
              ",format=yuv420p,setsar=1,tpad=stop=-1:stop_mode=clone")
    if b.get('cap'):
        capp = f'{W}/cap{i:02d}.png'; cap_png(b['cap'], capp)
        fc = f"[0:v]{vf}[v];[v][1:v]overlay=0:0:shortest=0,format=yuv420p[o]"
        cmd_in = cmd_in + ['-loop', '1', '-i', capp]
    else:
        fc = f"[0:v]{vf}[o]"
    key = json.dumps([b['clip'], b.get('in', 0), n, fc, b.get('audio', False), 'm2'])
    if not (os.path.exists(out) and os.path.exists(out + '.k') and open(out + '.k').read() == key):
        ss2 = [] if b['_still'] else ['-ss', f"{(b['in'] - pre_t) / b.get('speed', 1.0):.3f}"]
        aud = b.get('audio') and not b['_still']
        if aud:
            amap = ['-map', '0:a:0', '-af', f"atrim=start={b['in']}:end={b['in'] + n / FPS},asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,loudnorm=I=-16:TP=-1.5:LRA=11", '-ac', '2']
            ain = []
        else:
            ain = ['-f', 'lavfi', '-i', f'anullsrc=r=48000:cl=stereo']
            amap = ['-map', f'{2 if b.get("cap") else 1}:a', '-shortest']
        if aud:   # audio comes from the un-seeked clip, so re-open it from 0 for the audio branch
            cmd = (['ffmpeg', '-v', 'error', '-y'] + cmd_in + ['-ss', '0', '-i', b['clip']] + ['-filter_complex', fc, '-map', '[o]', '-map', f'{3 if b.get("cap") else 1}:a:0',
                   '-af', f"atrim=start={b['in']}:end={b['in'] + n / FPS},asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo",
                   '-frames:v', str(n)] + ss2 + ['-c:v', 'libx264', '-preset', 'ultrafast', '-crf', '18', '-color_range', 'tv', '-c:a', 'aac', '-b:a', '160k', '-ar', '48000', '-t', f'{n / FPS:.3f}', out])
        else:
            cmd = (['ffmpeg', '-v', 'error', '-y'] + cmd_in + ain + ['-filter_complex', fc, '-map', '[o]'] + amap + ss2 +
                   ['-frames:v', str(n), '-c:v', 'libx264', '-preset', 'ultrafast', '-crf', '18', '-color_range', 'tv', '-c:a', 'aac', '-b:a', '64k', '-ar', '48000', '-t', f'{n / FPS:.3f}', out])
        run(cmd)
        open(out + '.k', 'w').write(key)
    fl.append(out)
open(f'{W}/list.txt', 'w').write(''.join(f"file '{f}'\n" for f in fl))
ts = S.get('title_style')
out = FULL or PROJ + '/preview.mp4'
sc = '' if FULL else ',scale=540:960:flags=lanczos'
if ts:
    text_png(S['title_lines'], ts, f'{W}/title.png', y=S.get('title_y'))
    t0, t1 = S.get('title_in', 0.0), S.get('title_hold', total)
    fc = f"[0:v][1:v]overlay=enable='between(t,{t0},{t1})':shortest=1,format=yuv420p{sc}[v]"
    run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{W}/list.txt', '-loop', '1', '-i', f'{W}/title.png', '-filter_complex', fc,
         '-map', '[v]', '-map', '0:a', '-t', f'{total:.3f}', '-c:v', 'libx264', '-preset', 'medium', '-crf', '18' if FULL else '29', '-r', '30', '-color_range', 'tv',
         '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-c:a', 'aac', '-b:a', '128k', '-movflags', '+faststart', out])
else:
    run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{W}/list.txt', '-vf', 'format=yuv420p' + sc, '-t', f'{total:.3f}', '-c:v', 'libx264', '-preset', 'medium',
         '-crf', '18' if FULL else '29', '-r', '30', '-color_range', 'tv', '-c:a', 'aac', '-b:a', '128k', '-movflags', '+faststart', out])
json.dump(dict(total=round(total, 2), cuts=[round(c / FPS, 2) for c in cum], beats=log), open(PROJ + '/metrics.json', 'w'), indent=1)
print('done', out, round(total, 2), 's')
