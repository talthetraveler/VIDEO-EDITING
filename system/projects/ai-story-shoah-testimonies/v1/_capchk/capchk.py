import re, subprocess, os
from PIL import Image, ImageDraw, ImageFont
h = open("index.html", encoding="utf-8").read()
media = []
for tag in re.findall(r'<(?:video|img) id="v\d+"[^>]*>', h):
    src = re.search(r'src="([^"]+)"', tag).group(1); st = float(re.search(r'data-start="([\d.]+)"', tag).group(1)); du = float(re.search(r'data-duration="([\d.]+)"', tag).group(1))
    ms = re.search(r'data-media-start="([\d.]+)"', tag); pos = re.search(r'object-position:([\d.]+)%', tag)
    media.append((st, st + du, src, float(ms.group(1)) if ms else 0, float(pos.group(1)) if pos else 50))
wc = [(float(a), float(a) + float(b)) for a, b in re.findall(r'<div id="wc\d+" class="clip" data-start="([\d.]+)" data-duration="([\d.]+)"', h)]
caps = re.findall(r'<div id="(c\d+)" class="clip" data-start="([\d.]+)" data-duration="([\d.]+)"[^>]*><div class="tfl[^"]*" style="top:(\d+)px[^"]*">(.*?)</div></div>', h, re.S)
font = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", 51)
outs = []
for cid, a, b, top, txt in caps:
    t = float(a) + 0.4 * float(b); txt = re.sub(r"<[^>]+>", "", txt).replace("&rsquo;", "'").replace("&hellip;", "...")
    m = [x for x in media if x[0] <= t < x[1]]
    if not m: continue
    st, en, src, ms, pos = m[-1]
    if any(p <= t < q for p, q in wc):
        im = Image.new("RGB", (1080, 1920), (250, 204, 39))
    elif src.endswith(".mp4"):
        f = f"_capchk/{cid}.png"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{ms + t - st:.3f}", "-i", src, "-frames:v", "1", f], check=True)
        im = Image.open(f).convert("RGB")
    else:
        im = Image.open(src).convert("RGB")
    sc = max(1080 / im.width, 1920 / im.height); im = im.resize((int(im.width * sc) + 1, int(im.height * sc) + 1))
    x0 = int((im.width - 1080) * pos / 100); y0 = int((im.height - 1920) * 0.3)
    im = im.crop((x0, y0, x0 + 1080, y0 + 1920))
    d = ImageDraw.Draw(im); w = d.textlength(txt, font=font); y = int(top)
    d.text(((1080 - w) / 2, y), txt, font=font, fill="white", stroke_width=3, stroke_fill="black")
    d.text((10, 10), f"{cid} {a}", font=font, fill="yellow", stroke_width=3, stroke_fill="black")
    outs.append(im.resize((216, 384)))
cols = 12; rows = (len(outs) + cols - 1) // cols
S = Image.new("RGB", (cols * 216, rows * 384))
for k, im in enumerate(outs): S.paste(im, ((k % cols) * 216, (k // cols) * 384))
S.save("_capchk_sheet.jpg", quality=85); print(len(outs))
