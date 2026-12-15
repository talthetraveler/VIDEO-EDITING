# facesheet.py (2026-12-15): the face-box contact sheet for engine.py's caption placement (Tal 2026-12-13: captions never
# cover a face - "prove it with a contact sheet"). Run in a version folder AFTER engine.py (it reads _facegate.json):
#   python facesheet.py [out.jpg] [N]
# One panel per caption the engine had to place over a picture with a face: the picture as the shot frames it (cover crop at the
# shot's own x; the slow push-in is not drawn), every measured face box (red; the hair/chin margins are what the engine kept clear),
# the name label if any (yellow), where the look WANTED the caption (grey band) and where the engine PUT it (green band).
# A moved caption shows grey and green apart; an unmoved one shows only green. Built from the source picture, NOT a render.
import sys, json, subprocess, io, os
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import faces as FC

out = sys.argv[1] if len(sys.argv) > 1 else "_facesheet.jpg"
N = int(sys.argv[2]) if len(sys.argv) > 2 else 12
g = json.load(open("_facegate.json", encoding="utf-8"))
geo, slots = g["shotgeo"], [c for c in g["capslots"] if c["faces"] or c["chips"]]
moved = [c for c in slots if c.get("y") != c["y0"]]          # includes REFUSED ones (no "y": drawn red at y0)
pick = (moved + [c for c in slots if c not in moved])[:N]
BOX = {"": (0, 0, 1080, 1920), "tall": (0, 330, 1080, 1590), "band": (0, 420, 1080, 810), "wide": (0, 600, 1080, 608), "inset": (130, 600, 820, 615), "win": (40, 400, 1000, 1040)}


def frame(sg):
    t = sg["ts"][1] if len(sg["ts"]) > 1 else sg["ts"][0]
    args = ["ffmpeg", "-v", "error"] + ([] if t is None else ["-ss", f"{t:.3f}"]) + ["-i", sg["path"], "-frames:v", "1", "-f", "image2pipe", "-vcodec", "png", "-"]
    im = Image.open(io.BytesIO(subprocess.run(args, capture_output=True).stdout)).convert("RGB")
    ex, ey, ew, eh = BOX.get(sg["mode"], BOX[""])
    px, py = (.5, .5) if sg["mode"] in ("band", "win", "wide", "inset") else ((sg["x"] / 100, .5) if sg["mode"] == "tall" else (sg["x"] / 100, .30))
    w, h = im.size
    s = max(ew / w, eh / h)
    im = im.resize((max(1, round(w * s)), max(1, round(h * s))))
    ox, oy = round((im.size[0] - ew) * px), round((im.size[1] - eh) * py)
    can = Image.new("RGB", (1080, 1920), (20, 20, 20))
    can.paste(im.crop((ox, oy, ox + ew, oy + eh)), (ex, ey))
    return can


panels = []
for c in pick:
    sh = next((str(q) for q in c["shots"] if str(q) in geo), None)
    if sh is None:
        continue
    can = frame(geo[sh])
    d = ImageDraw.Draw(can, "RGBA")
    for x1, y1, x2, y2 in c["faces"]:
        d.rectangle((x1, y1, x2, y2), outline=(255, 40, 40, 255), width=6)
    for x1, y1, x2, y2 in c["chips"]:
        d.rectangle((x1, y1, x2, y2), outline=(255, 220, 0, 255), width=6)
    xa, xb = c["x"]
    if "y" in c and c.get("y") != c["y0"]:
        d.rectangle((xa, c["y0"] - c["half"], xb, c["y0"] + c["half"]), fill=(160, 160, 160, 110), outline=(200, 200, 200, 255), width=4)
    y = c.get("y", c["y0"])
    ok = "y" in c
    d.rectangle((xa, y - c["half"], xb, y + c["half"]), fill=(40, 220, 90, 120) if ok else (255, 0, 0, 90), outline=(40, 255, 90, 255) if ok else (255, 0, 0, 255), width=5)
    d.rectangle((0, 0, 1080, 90), fill=(0, 0, 0, 170))
    d.text((20, 20), f"{c['what'][:44]} @{c['a']:.2f}  " + (f"y {c['y0']}->{y}" if ok else "REFUSED"), fill=(255, 255, 255, 255), font_size=40)
    panels.append(can.resize((270, 480)))
if not panels:
    sys.exit("no captions over faces to show")
cols = min(6, len(panels))
rows = (len(panels) + cols - 1) // cols
sheet = Image.new("RGB", (cols * 270, rows * 480), (0, 0, 0))
for k, p in enumerate(panels):
    sheet.paste(p, ((k % cols) * 270, (k // cols) * 480))
sheet.save(out, quality=88)
print(f"{out}: {len(panels)} panels ({len(moved)} moved captions of {len(slots)} placed over faces)")
