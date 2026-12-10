# flatfilm.py - the A-roll rebuilt from the source with NO jump-cut zoom (every beat at 1.0, so his hair is never cut by
# the frame edge), frame-exact to the rendered beats; video only. Used only to make the cut-out mattes.
import json, os, subprocess, glob
P = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = "A:/CLAUDE WORK/studio-data/intake/drive-1yT77/Iman.socialaccords.mp4"
OUT = "A:/CLAUDE WORK/studio-data/iman-broll/matte"
cfg = json.load(open(os.path.join(P, "edit.json"), encoding="utf-8"))
bd = sorted(glob.glob(os.path.join(P, "beats_*")), key=os.path.getmtime)[-1]
parts = []
for n, b in enumerate(cfg["beats"], 1):
    fr = int(subprocess.run(["ffprobe", "-v", "error", "-count_frames", "-select_streams", "v:0", "-show_entries", "stream=nb_read_frames",
                             "-of", "csv=p=0", f"{bd}/{n:02d}.mp4"], capture_output=True, text=True).stdout.strip())
    o = f"{OUT}/flat_{n:02d}.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{b[1]:.3f}", "-i", SRC, "-an", "-vf",
                    "fps=30,scale=1080:1920:in_range=full:out_range=tv,format=yuv420p", "-frames:v", str(fr),
                    "-c:v", "libx264", "-crf", "12", "-preset", "veryfast", o], check=True)
    parts.append(o)
with open(f"{OUT}/flat.txt", "w") as f:
    for p in parts: f.write(f"file '{p}'\n")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{OUT}/flat.txt", "-c", "copy", f"{OUT}/flat.mp4"], check=True)
print("flat", subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f"{OUT}/flat.mp4"], capture_output=True, text=True).stdout.strip())
