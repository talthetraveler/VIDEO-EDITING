# invert-lut.py <in.cube> <out.cube> : numerical inverse of a 3D LUT (scattered interpolation of the forward samples).
# Made 2026-11-27 to UNDO iphone-hlg-hable-to-apple.cube on clips that were wrongly converted with it (LESSONS 281)
# when the source copies were no longer on the laptop and iCloud was signed out.
import sys, numpy as np
from scipy.interpolate import griddata
src, dst = sys.argv[1], sys.argv[2]
rows = [l.split() for l in open(src) if l.strip() and l.strip()[0] in "0123456789-."]
N = round(len(rows) ** (1 / 3)); Y = np.array(rows, float)               # .cube order: r fastest, then g, then b
g = np.linspace(0, 1, N); b, gg, r = np.meshgrid(g, g, g, indexing="ij"); X = np.stack([r.ravel(), gg.ravel(), b.ravel()], 1)
q = X.copy()                                                              # the output grid, same order
inv = griddata(Y, X, q, method="linear")
bad = np.isnan(inv).any(1)
inv[bad] = griddata(Y, X, q[bad], method="nearest")
inv = np.clip(inv, 0, 1)
with open(dst, "w") as f:
    f.write(f'TITLE "inverse of {src.split("/")[-1]}"\nLUT_3D_SIZE {N}\n')
    for v in inv: f.write(f"{v[0]:.6f} {v[1]:.6f} {v[2]:.6f}\n")
print(N, "points,", int(bad.sum()), "outside the forward range (nearest)")
