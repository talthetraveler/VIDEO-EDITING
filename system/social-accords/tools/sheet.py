# Contact sheet that keeps the clip's own aspect.  python sheet.py <video> <out.jpg> <cols> <thumb_w> <t1 t2 ...>
import subprocess, sys, json
from PIL import Image, ImageDraw, ImageFont
f, out, c, W = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]); T = [float(x) for x in sys.argv[5:]]
s = json.loads(subprocess.run(["ffprobe","-v","error","-select_streams","v:0","-show_entries","stream=width,height:stream_side_data=rotation","-of","json",f],capture_output=True,text=True).stdout)["streams"][0]
w, h = s["width"], s["height"]
if any(abs(d.get("rotation", 0)) == 90 for d in s.get("side_data_list", [])): w, h = h, w
H = round(W * h / w / 2) * 2
fn = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", 16); o = Image.new("RGB", (W*c, H*-(-len(T)//c))); d = ImageDraw.Draw(o)
for n, t in enumerate(T):
    q = subprocess.run(["ffmpeg","-v","error","-ss",f"{t:.3f}","-i",f,"-frames:v","1","-vf",f"scale={W}:{H}","-f","rawvideo","-pix_fmt","rgb24","-"],capture_output=True).stdout
    if len(q) == W*H*3: o.paste(Image.frombytes("RGB", (W, H), q), (n % c * W, n // c * H))
    d.text((n % c * W + 3, n // c * H + 2), f"{int(t//60)}:{t%60:05.2f}", font=fn, fill="yellow", stroke_width=2, stroke_fill="black")
o.save(out, quality=86)
