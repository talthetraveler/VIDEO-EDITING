# v2assets.py - every still asset V2 needs, drawn or prepared once -> scratch jswm/media/v2/
#   star_david.png   Tal's blue interlaced Star of David (src_v2/star_of_david_blue.png), white keyed out, thin white outline + shadow
#   crescent.png     its pair: the standard star-and-crescent, flat green #008000, drawn in code, same height/outline/shadow
#   swastika.png     the emblem sticker Tal asked for on "swastika" (red field, white disc, black swastika at 45 deg), drawn in code
#   gunman.png       the Telegraph photo: headline cropped off, the masthead inpainted out, lanczos x2 + light sharpen (NO name anywhere)
#   mosque.png       FOX6 drone frame of the Milwaukee Islamic Dawah Center, daylight, the whole sign readable
#   david.png        Tal's wider family photo of David Alston by the MILWAUKEE ISLAMIC sign, lanczos + light sharpen
#   clip_npr.png / clip_pbs.png  the real article screenshots cropped to headline + byline/date (share buttons painted out)
#   sub_drop.wav     an own-synth sub-drop (sine 95 -> 32 Hz, 0.9 s) - the library's sub-drops live on the offline A: drive
import math, os, subprocess, json
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFilter, ImageOps
P = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
J = "C:/Users/taldo/AppData/Local/Temp/claude/1b32f1a5c62b844e/d805ccf2-05d2-4875-8beb-cf55318cf9c8/scratchpad/jswm"
O = J + "/media/v2"; os.makedirs(O, exist_ok=True)
H = 420                                                     # symbol height (drawn big, scaled down by the fx)


def outline_shadow(im, ow=10, blur=14, sh=0.55):
    """thin white outline (dilated alpha) + soft drop shadow, on a padded canvas"""
    pad = ow + blur * 2 + 10
    a = im.split()[3]
    can = Image.new("RGBA", (im.width + 2 * pad, im.height + 2 * pad), (0, 0, 0, 0))
    big = Image.new("L", can.size, 0); big.paste(a, (pad, pad))
    dil = big.filter(ImageFilter.MaxFilter(2 * ow + 1))
    shadow = Image.new("RGBA", can.size, (0, 0, 0, 0)); shadow.putalpha(dil.point(lambda v: int(v * sh)))
    shadow = shadow.filter(ImageFilter.GaussianBlur(blur))
    out = Image.new("RGBA", can.size, (0, 0, 0, 0)); out.alpha_composite(shadow, (6, 12))
    white = Image.new("RGBA", can.size, (255, 255, 255, 0)); white.putalpha(dil); out.alpha_composite(white)
    lay = Image.new("RGBA", can.size, (0, 0, 0, 0)); lay.paste(im, (pad, pad), im); out.alpha_composite(lay)
    return out


# 1. Star of David: key the white out of Tal's file, keep his blue
s = Image.open(P + "/src_v2/star_of_david_blue.png").convert("RGBA")       # transparent outside the strokes already
arr = np.asarray(s).astype(np.float32)
alpha = arr[..., 3] * np.clip((255 - arr[..., 0]) / 255.0, 0, 1)               # and any white keyed out too (white -> 0)
st = Image.new("RGBA", s.size, (0, 0, 255, 0)); st.putalpha(Image.fromarray(alpha.astype(np.uint8)))
st = st.resize((int(st.width * H / st.height), H), Image.LANCZOS)
outline_shadow(st).save(O + "/star_david.png")

# 2. star-and-crescent, flat green #008000, opening right, star ~40 % of the height, one point aimed right
W2, H2 = 2000, 1760
k = 4
cr = Image.new("L", (W2 * k // 2, H2 * k // 2), 0); d = ImageDraw.Draw(cr)
R = H2 * k / 4                                              # outer radius (height = 2R)
cx, cy = R + 20, cr.height / 2
d.ellipse([cx - R, cy - R, cx + R, cy + R], fill=255)
r2 = R * 0.80; ox = R * 0.36                                # inner cut-out offset right: the stroke is ~1/6 of the width at the left
d.ellipse([cx + ox - r2, cy - r2, cx + ox + r2, cy + r2], fill=0)
sr = R * 0.80 * 0.5                                         # star outer radius: star height ~ 0.4 of the crescent height
scx = cx + ox + r2 * 0.35
pts = []
for i in range(10):
    a = math.radians(i * 36)                                # i=0 -> pointing straight right
    rr = sr if i % 2 == 0 else sr * 0.382
    pts.append((scx + rr * math.cos(a), cy + rr * math.sin(a)))
d.polygon(pts, fill=255)
bb = cr.getbbox(); cr = cr.crop(bb)
g = Image.new("RGBA", cr.size, (0, 128, 0, 0)); g.putalpha(cr)
g = g.resize((int(g.width * H / g.height), H), Image.LANCZOS)
outline_shadow(g).save(O + "/crescent.png")

# 3. the emblem sticker (condemnation context: brief, small, never full screen)
E = 600; em = Image.new("RGBA", (int(E * 1.5), E), (221, 0, 0, 255)); d = ImageDraw.Draw(em)
ecx, ecy, dr = em.width / 2, E / 2, E * 0.36
d.ellipse([ecx - dr, ecy - dr, ecx + dr, ecy + dr], fill=(255, 255, 255, 255))
sw = Image.new("L", (E, E), 0); ds = ImageDraw.Draw(sw)
u = E * 0.072                                               # stroke width
L = E * 0.25                                                # arm half-length
c = E / 2
ds.rectangle([c - u / 2, c - L, c + u / 2, c + L], fill=255); ds.rectangle([c - L, c - u / 2, c + L, c + u / 2], fill=255)
ds.rectangle([c - u / 2, c - L, c + L * 0.75, c - L + u], fill=255)        # top arm -> right
ds.rectangle([c + L - u, c - u / 2, c + L, c + L * 0.75], fill=255)        # right arm -> down
ds.rectangle([c - L * 0.75, c + L - u, c + u / 2, c + L], fill=255)        # bottom arm -> left
ds.rectangle([c - L, c - L * 0.75, c - L + u, c + u / 2], fill=255)        # left arm -> up
sw = sw.rotate(45, resample=Image.BICUBIC)
blk = Image.new("RGBA", (E, E), (0, 0, 0, 255)); blk.putalpha(sw)
em.alpha_composite(blk, (int(ecx - E / 2), int(ecy - E / 2)))
em.save(O + "/swastika.png")


def sharpen(im):
    return im.filter(ImageFilter.UnsharpMask(radius=1.6, percent=70, threshold=2))


# 4. gunman photo: drop the headline (y >= ~458), inpaint the masthead letters (bright pixels in its box)
g0 = cv2.imread(P + "/src_v2/attacker_telegraph.png")
g0 = g0[0:452, 0:472]                                     # headline (y >= ~458) and the masthead's right-edge bar cropped off
hsv = cv2.cvtColor(g0, cv2.COLOR_BGR2GRAY)
mask = np.zeros(hsv.shape, np.uint8)
x0, y0, x1, y1 = 212, 18, 472, 96
roi = hsv[y0:y1, x0:x1]
mask[y0:y1, x0:x1] = (roi > 200).astype(np.uint8) * 255
mask = cv2.dilate(mask, np.ones((5, 5), np.uint8), iterations=2)
g1 = cv2.inpaint(g0, mask, 6, cv2.INPAINT_TELEA)
cv2.imwrite(O + "/_gunman_mask.png", mask)
gi = Image.fromarray(cv2.cvtColor(g1, cv2.COLOR_BGR2RGB))
gi = sharpen(gi.resize((gi.width * 2, gi.height * 2), Image.LANCZOS)); gi.save(O + "/gunman.png")
json.dump({"patch": [257 * 2, 280 * 2], "patch_r": 34 * 2, "size": gi.size}, open(O + "/gunman.json", "w"))

# 5. mosque: the FOX6 drone frame where the whole sign reads (daylight, police in the lot)
MW = "C:/Users/taldo/Downloads/videos to edit/system/projects/ai-story-milwaukee-mosque/v2/src/fx_drone.mp4"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "6.5", "-i", MW, "-frames:v", "1", "-vf", "crop=1880:1000:23:0", O + "/mosque.png"], check=True)

# 6. David: Tal's wider copy, upscaled cleanly
dv = Image.open(P + "/src_v2/david_alston_sign.webp").convert("RGB")
dv = sharpen(dv.resize((dv.width * 2, dv.height * 2), Image.LANCZOS)); dv.save(O + "/david.png")

# 7. article clippings (real screenshots, cropped; only the share buttons painted out)
n = Image.open(J + "/web/npr.png").convert("RGB").crop((0, 140, 1080, 535))
ImageDraw.Draw(n).rectangle([700, 300, 1080, 395], fill=(255, 255, 255)); n.save(O + "/clip_npr.png")
json.dump({"rects": {"mosque was targeted": [{"x": 365, "y": 158 - 140, "w": 615, "h": 86}]}}, open(O + "/clip_npr.png.json", "w"))
p_ = Image.open(J + "/web/pbs.png").convert("RGB").crop((0, 1135, 1080, 1520)); p_.save(O + "/clip_pbs.png")
json.dump({"rects": {"attacked Jews because they are Jews": [{"x": 300, "y": 1298 - 1135, "w": 732, "h": 60}, {"x": 40, "y": 1370 - 1135, "w": 223, "h": 60}]}},
          open(O + "/clip_pbs.png.json", "w"))

# 8. own-synth sub-drop
sr_ = 48000; t = np.arange(int(sr_ * 0.9)) / sr_
f = 95 * (32 / 95) ** (t / 0.9)
ph = 2 * np.pi * np.cumsum(f) / sr_
y = np.sin(ph) * np.exp(-t * 3.2) * np.minimum(1, t / 0.006)
y = (y / np.abs(y).max() * 0.9 * 32767).astype(np.int16)
import wave
w = wave.open(O + "/sub_drop.wav", "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr_); w.writeframes(y.tobytes()); w.close()
print("assets ->", O)
