"""python looksheet.py PROJECT... : the check sheet cropped to what is there + the first 6 s and the last 8 s up close -> TEMP/claude/sa/rev/<PROJECT>_{k,a,z}.jpg"""
import sys, os, subprocess
from PIL import Image
T = os.environ["TEMP"].replace("\\", "/") + "/claude/sa/"
for d in sys.argv[1:]:
    im = Image.open(f"{T}c_{d}/k.jpg"); b = im.convert("L").point(lambda p: p > 12 and 255).getbbox(); im = im.crop((0, 0, im.width, b[3])); im.thumbnail((2000, 2000)); im.save(f"{T}rev/{d}_k.jpg")
    f = f"A:/CLAUDE WORK/The_Social_Accords/{d}/{d}_PREVIEW.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-t", "6", "-i", f, "-vf", "fps=2,scale=165:-1,tile=12x1", "-frames:v", "1", f"{T}rev/{d}_a.jpg"]); subprocess.run(["ffmpeg", "-v", "error", "-y", "-sseof", "-8", "-i", f, "-vf", "fps=1.5,scale=165:-1,tile=12x1", "-frames:v", "1", f"{T}rev/{d}_z.jpg"])
    a, z = Image.open(f"{T}rev/{d}_a.jpg"), Image.open(f"{T}rev/{d}_z.jpg"); o = Image.new("RGB", (a.width, a.height + z.height + 6)); o.paste(a, (0, 0)); o.paste(z, (0, a.height + 6)); o.save(f"{T}rev/{d}_az.jpg")
