"""songcut.py <spec.json>  -- build a 540x960 PREVIEW of a song/text reel: shots cut to a reference's own timing,
text overlays as transparent PNGs, the reference's song as the (preview-only) audio.
spec: {"out": "preview.mp4", "w":540, "h":960, "audio": {"src": ref.mp4, "ss": 0, "dur": 12.5},
       "segs": [{"clip": path, "ss": in-point, "dur": seconds, "zoom": 1.0, "x": .5, "y": .5, "overlay": png|null}], "stills": false}
"stills": true -> only one mid-frame per segment as a contact sheet (cheap, for choosing crops), no video encode.
Source files are only read. Every segment is encoded alone (sequential, one ffmpeg at a time) then joined with -c copy.
Crop semantics = build.py: scale to cover W*zoom x H*zoom, crop W x H at x*(iw-W), y*(ih-H)."""
import json, subprocess, sys, os, io
spec = json.load(open(sys.argv[1], encoding='utf8'))
base = os.path.dirname(os.path.abspath(sys.argv[1]))
W, H = spec.get('w', 540), spec.get('h', 960)
tmp = os.path.join(base, '_seg'); os.makedirs(tmp, exist_ok=True)
HDR = 'zscale=tin=arib-std-b67:min=bt2020nc:pin=bt2020:rin=tv:t=linear:npl=100,format=gbrpf32le,zscale=p=bt709,tonemap=tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p,'
def hdr(p):
    r = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=color_transfer', '-of', 'json', p], capture_output=True, text=True).stdout
    return (json.loads(r).get('streams') or [{}])[0].get('color_transfer') == 'arib-std-b67'
def vf(s):
    z = s.get('zoom', 1.0); x = s.get('x', .5); y = s.get('y', .5)
    return ((HDR if hdr(s['clip']) else '') + f"fps=30,scale={int(W*z)}:{int(H*z)}:force_original_aspect_ratio=increase:flags=lanczos:out_range=tv,"
            f"crop={W}:{H}:(iw-{W})*{x}:(ih-{H})*{y},format=yuv420p,setsar=1")
segs = spec['segs']
if spec.get('stills'):
    from PIL import Image
    ims = []
    for i, s in enumerate(segs):
        t = s['ss'] + s['dur'] / 2
        ov = s.get('overlay')
        cmd = ['ffmpeg', '-v', 'error'] + ([] if s['clip'].lower().endswith(('.jpg', '.jpeg', '.png')) else ['-ss', str(t)]) + ['-i', s['clip']] + (['-i', ov] if ov else [])
        fc = '[0:v]' + vf(s) + ('[b];[b][1:v]overlay=0:0' if ov else '')
        cmd += ['-filter_complex', fc + ',scale=270:480', '-frames:v', '1', '-f', 'image2pipe', '-vcodec', 'png', '-']
        r = subprocess.run(cmd, capture_output=True, stdin=subprocess.DEVNULL)
        try: ims.append(Image.open(io.BytesIO(r.stdout)).convert('RGB'))
        except Exception: ims.append(Image.new('RGB', (270, 480), (90, 0, 0))); print('FAIL', i, r.stderr[-300:])
    cols = min(len(ims), 8); rows = (len(ims) + cols - 1) // cols
    S = Image.new('RGB', (cols * 270, rows * 480))
    for i, im in enumerate(ims): S.paste(im, ((i % cols) * 270, (i // cols) * 480))
    out = os.path.join(base, spec.get('stills_out', 'stills.jpg')); S.save(out, quality=85); print('stills', out); sys.exit(0)
parts = []
for i, s in enumerate(segs):
    o = os.path.join(tmp, f'{i:02d}.mp4'); parts.append(o)
    ov = s.get('overlay')
    if s['clip'].lower().endswith(('.jpg', '.jpeg', '.png')):
        cmd = ['ffmpeg', '-v', 'error', '-y', '-loop', '1', '-framerate', '30', '-t', str(s['dur']), '-i', s['clip']]
    else:
        cmd = ['ffmpeg', '-v', 'error', '-y', '-ss', str(s['ss']), '-t', str(s['dur']), '-i', s['clip']]
    if ov: cmd += ['-loop', '1', '-t', str(s['dur']), '-i', os.path.join(base, ov) if not os.path.isabs(ov) else ov]
    fc = '[0:v]' + vf(s) + ('[b];[b][1:v]overlay=0:0,format=yuv420p[o]' if ov else '[o]')
    cmd += ['-filter_complex', fc, '-map', '[o]', '-an', '-t', str(s['dur']), '-r', '30', '-c:v', 'libx264', '-crf', '22', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', '-color_range', 'tv', o]
    subprocess.run(cmd, check=True, stdin=subprocess.DEVNULL); print('seg', i, s['dur'], flush=True)
lst = os.path.join(tmp, 'list.txt')
open(lst, 'w').write(''.join("file '%s'\n" % p.replace(chr(92), '/') for p in parts))
joined = os.path.join(tmp, 'joined.mp4')
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', joined], check=True, stdin=subprocess.DEVNULL)
tot = sum(s['dur'] for s in segs)
a = spec.get('audio'); out = os.path.join(base, spec.get('out', 'preview.mp4'))
cmd = ['ffmpeg', '-v', 'error', '-y', '-i', joined]
if a:
    # Tal 2026-11-18 (LESSONS 235): a template reel's clips carry ZERO sound, the music is clean, and the music never
    # runs out before the video ends. So: prefer the reference's music-only stem (demucs, beds/<ID>.wav) over its full
    # soundtrack (which carries the other creator's voice and ambience), loop it so it always covers the whole edit,
    # and fade it out over the last 0.6 s.
    src = a['src']
    bed = os.path.join(os.path.dirname(src), 'beds', os.path.splitext(os.path.basename(src))[0] + '.wav')
    if a.get('clean', True) and os.path.exists(bed):
        src = bed
    cmd += ['-stream_loop', '-1', '-ss', str(a.get('ss', 0)), '-i', src, '-map', '0:v', '-map', '1:a',
            '-af', f'atrim=0:{tot:.3f},afade=t=in:st=0:d=0.05,afade=t=out:st={max(0, tot - 0.6):.2f}:d=0.6', '-c:a', 'aac', '-b:a', '128k']
    print('music', src)
cmd += ['-c:v', 'copy', '-t', str(tot), '-movflags', '+faststart', out]
subprocess.run(cmd, check=True, stdin=subprocess.DEVNULL)
print('done', out, tot)
