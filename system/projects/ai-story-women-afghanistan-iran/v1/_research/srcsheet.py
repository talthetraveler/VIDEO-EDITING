# srcsheet.py: every src/*.mp4 in the cwd -> one labelled frame at 15% and 85% of its length, tiled 10 across (sheets in _srccheck/)
import os, glob, subprocess
from PIL import Image, ImageDraw, ImageFont
os.makedirs("_srccheck", exist_ok=True)
fs = sorted(glob.glob("src/*.mp4"))
ft = ImageFont.truetype("C:/Windows/Fonts/arial.ttf", 18)
tiles = []
for f in fs:
    d = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f], capture_output=True, text=True).stdout)
    for p in (0.15, 0.85):
        o = f"_srccheck/_t.jpg"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{d * p:.2f}", "-i", f, "-frames:v", "1", "-vf", "scale=-2:300", o])
        im = Image.open(o).convert("RGB")
        c = Image.new("RGB", (170, 300), "black"); c.paste(im.resize((min(170, im.width), 300)), (0, 0))
        ImageDraw.Draw(c).text((3, 3), os.path.basename(f)[:-4] + f" {p:.2f}", fill="yellow", font=ft, stroke_width=2, stroke_fill="black")
        tiles.append(c)
per = 30
for k in range(0, len(tiles), per):
    sh = Image.new("RGB", (170 * 10, 300 * 3), "gray")
    for j, t in enumerate(tiles[k:k + per]):
        sh.paste(t, ((j % 10) * 170, (j // 10) * 300))
    sh.save(f"_srccheck/sheet{k // per + 1}.jpg", quality=85)
print(len(fs), "clips", (len(tiles) + per - 1) // per, "sheets")
