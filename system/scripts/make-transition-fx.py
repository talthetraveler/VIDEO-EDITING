# MAKE-TRANSITION-FX - the still layers build-edit.mjs lays over a cut for "trans": "leak" / "glitch-flash".
#   python system/scripts/make-transition-fx.py <outdir>
# Writes 1080x1920 RGBA PNGs:
#   leak_0..5.png  the Fabian & Avi light-leak burn (assets/references/sa-fabian-avi-ig-DeDBrNIosDd-2026-12-05,
#                  measured frame by frame at 26.8 s): the first frame after the cut is near-white with a warm
#                  orange/red burn rising from the bottom right, then it clears over ~5 frames (0.2 s)
#   glitch_0..4.png the Nissim VHS tear (same sheet, frames 0.12-0.28 s): grey streaky static smeared sideways in
#                  horizontal bands, laid OVER the outgoing shot (which stays visible under it), the last frame whiter
#   burn_0..1.png  the Nissim burn (sa-nissim-ig-DfXceQEiWTw-2026-12-05/transition-glitch-flash.jpg): after the
#                  white frames, ONE frame of the next shot with a hot white blob eating the right edge, then a faint one
# Built 2026-12-05. Pure numpy + PIL, ~1 s.
import os, sys
import numpy as np
from PIL import Image

OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)
W, H = 1080, 1920
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
u, v = xx / W, yy / H

def save(rgb, a, name):
    img = np.dstack([np.clip(rgb, 0, 255), np.clip(a * 255, 0, 255)]).astype(np.uint8)
    Image.fromarray(img, "RGBA").save(os.path.join(OUT, name))

# warm burn field: 1 at the bottom-right corner, falling off towards the top-left
d = np.sqrt((1.05 - u) ** 2 * 1.4 + (1.1 - v) ** 2)
warm = np.clip(1.25 - d, 0, 1)
white = np.array([255, 250, 240], np.float32)
peach = np.array([255, 208, 155], np.float32)
orange = np.array([255, 165, 95], np.float32)
for k, (core, edge) in enumerate([(0.97, 0.97), (0.94, 0.97), (0.85, 0.93), (0.68, 0.85), (0.42, 0.65), (0.18, 0.35)]):
    t = (np.clip(warm * 1.3, 0, 1) ** 1.6)[..., None]
    # a pale peach glow rising from the corner, deep orange only right in it; the rest is whitened by `core`
    col = white * (1 - t) + (peach * (1 - t ** 2) + orange * t ** 2) * t
    a = np.clip(core * (1 - warm) + edge * warm, 0, 1)
    save(col, a, f"leak_{k}.png")

for k, (r, s) in enumerate([(0.42, 1.0), (0.30, 0.45)]):
    db = np.sqrt(((u - 1.02) / 0.75) ** 2 + ((v - 0.55) / 1.0) ** 2)
    a = np.clip((r - db) / 0.12, 0, 1) * s
    save(np.broadcast_to(np.array([255, 255, 252], np.float32), (H, W, 3)), a, f"burn_{k}.png")
rng = np.random.default_rng(1205)
for k in range(5):
    h2, w2 = H // 4, W // 4                       # streaks are built at quarter size and scaled up (soft, fast)
    nz = rng.random((h2, w2)).astype(np.float32)
    L = 40                                        # horizontal smear: running mean along each row
    cs = np.cumsum(np.pad(nz, ((0, 0), (L, 0)), mode="edge"), axis=1)
    sm = (cs[:, L:] - cs[:, :-L]) / L
    sm = (sm - sm.mean()) * 2.0 + 0.6             # stretch back to strong contrast
    rows = rng.random(h2)                         # bands: some rows near-white, some dark, most grey
    band = np.repeat(rng.random(h2 // 6 + 1), 6)[:h2]
    lum = np.clip(sm + (band[:, None] - 0.5) * 0.6 + (rows[:, None] > 0.97) * 0.5, 0, 1)
    if k == 4:
        lum = np.clip(lum * 0.6 + 0.45, 0, 1)    # his last tear frame is the whitest
    alpha = np.clip(0.22 + np.repeat(rng.random(h2 // 10 + 1), 10)[:h2, None] * 0.33 + 0 * lum, 0, 1)
    g = (lum * 235 + 10)
    rgb = np.dstack([g, g * 0.99, g * 0.97])
    big = Image.fromarray(np.dstack([rgb, alpha * 255]).clip(0, 255).astype(np.uint8), "RGBA").resize((W, H), Image.BILINEAR)
    big.save(os.path.join(OUT, f"glitch_{k}.png"))
print("ok")
