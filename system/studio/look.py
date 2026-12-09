# look.py - a 2-second "how will it look" still for Tal's studio: the first shot of the edit, the title card and one
# caption line, drawn by the SAME renderers the real render uses (make-title.py, render-caption.py).
#   python system/studio/look.py <spec.json> <out.png> [caption text]
import json, os, subprocess, sys, tempfile
from PIL import Image

SYS = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
spec, out = sys.argv[1], sys.argv[2]
sample = sys.argv[3] if len(sys.argv) > 3 else "this is how your captions look"
cfg = json.load(open(spec, encoding="utf-8"))
tmp = tempfile.mkdtemp(prefix="look_")

# 1. the picture: the first beat's source at its middle, cropped to 9:16 (or the review render if the source is gone)
SRC = json.load(open(os.path.join(SYS, "projects/_frameio/cache/local-sources.json"), encoding="utf-8"))
frame = os.path.join(tmp, "f.png")
b = (cfg.get("beats") or [[None]])[0]
src = SRC.get(b[0], {}).get("path") if isinstance(SRC.get(b[0]), dict) else None
t = (b[1] + b[2]) / 2 if src and len(b) > 2 else 4.0
if not src or not os.path.exists(src):
    proj = os.path.dirname(spec)
    rev = [f for f in os.listdir(proj) if f.endswith("_REVIEW.mp4")]
    src = os.path.join(proj, rev[0]) if rev else None
if not src:
    Image.new("RGB", (1080, 1920), (40, 40, 40)).save(frame)
else:
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(t), "-i", src, "-frames:v", "1", "-vf",
                    "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920", frame], check=True)
img = Image.open(frame).convert("RGBA")

# 2. the title, exactly as build-edit draws it
if cfg.get("title"):
    tp = os.path.join(tmp, "t.png")
    args = ["python", os.path.join(SYS, "scripts/make-title.py"), cfg["title"], tp, str(cfg.get("titleSize", 52))]
    if cfg.get("titleFont") or cfg.get("titleMode"):
        args.append(cfg.get("titleFont") or "arial")
    if cfg.get("titleMode"):
        args.append(cfg["titleMode"])
    subprocess.run(args, check=True, capture_output=True)
    ti = Image.open(tp).convert("RGBA")
    img.alpha_composite(ti, ((1080 - ti.width) // 2, int(cfg.get("titleY", 150))))

# 3. one caption line, exactly as phrase-captions draws it
style = cfg.get("captionStyle", "tal")
size = cfg.get("capSize", 74 if style == "karaoke" else 52)
item = {"text": sample, "keepcase": True}
if style == "karaoke":
    item.update({"style": "karaoke", "key": 1, "color": cfg.get("capColor"), "case": cfg.get("karaokeCase", "upper"),
                 "italic": cfg.get("karaokeItalic", False), "outline": cfg.get("karaokeOutline", False), "font": cfg.get("capFont")})
elif style == "povsub":
    item.update({"style": "povsub", "size": size})
else:
    item.update({"style": "classic" if style == "classic" else "tal", "color": cfg.get("capColor")})
cd = os.path.join(tmp, "c")
meta = json.loads(subprocess.run(["python", os.path.join(SYS, "scripts/render-caption.py"), cd, "940", str(size)],
                                 input=json.dumps([item]).encode("utf-8"), capture_output=True).stdout.decode("utf-8").strip())
if meta and meta[0]:
    ci = Image.open(meta[0]["file"]).convert("RGBA")
    cy = meta[0].get("cy") or ci.height / 2
    img.alpha_composite(ci, ((1080 - ci.width) // 2, int(cfg.get("capY", 0.66) * 1920 - cy)))

# 4. the logo where stamp-logo puts it (170 wide, y 190)
logo = os.path.join(os.path.dirname(SYS), "assets/brand/social-accords-logo.png")
if os.path.exists(logo):
    lg = Image.open(logo).convert("RGBA")
    lg = lg.resize((170, round(lg.height * 170 / lg.width)))
    img.alpha_composite(lg, (1080 - 170 - 44, 190))
img.convert("RGB").resize((540, 960)).save(out, quality=90)
print(out)
