"""Contact sheet of a rendered carousel: python carousel-sheet.py <slides_dir> -> _sheet.jpg (review only).
Video slides (NN.mp4, 2026-12-04) show the frame 30% into the clip."""
import sys, pathlib, subprocess, tempfile
from PIL import Image
d = pathlib.Path(sys.argv[1])
fs = sorted(list(d.glob("[0-9][0-9].png")) + list(d.glob("[0-9][0-9].mp4")), key=lambda f: f.stem)
w, h, cols = 540, 675, 3
rows = (len(fs) + cols - 1) // cols
sheet = Image.new("RGB", (cols * w + (cols - 1) * 12, rows * h + (rows - 1) * 12), "white")


def frame(f):
    if f.suffix != ".mp4":
        return Image.open(f).convert("RGB")
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0",
                                str(f)], capture_output=True, text=True).stdout)
    tmp = pathlib.Path(tempfile.gettempdir(), f"sheet_{f.stem}.png")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{dur * 0.3:.2f}", "-i", str(f), "-frames:v", "1",
                    str(tmp)], check=True)
    im = Image.open(tmp).convert("RGB")
    tmp.unlink()
    return im


for i, f in enumerate(fs):
    sheet.paste(frame(f).resize((w, h)), ((i % cols) * (w + 12), (i // cols) * (h + 12)))
out = d.parent / "_sheet.jpg"; sheet.save(out, quality=88); print(out)
