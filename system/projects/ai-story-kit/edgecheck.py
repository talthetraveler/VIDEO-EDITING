# edgecheck.py [index.html]: does any still picture's slide uncover the frame edge? (2026-12-16)
# A full-frame <img> is zoomed about its transform-origin (x% across) and slid sideways by GSAP x. The zoom adds
# (s-1)*1080*ox px of picture past the LEFT edge and (s-1)*1080*(1-ox) past the RIGHT; a slide right (x > 0) eats the left
# margin, a slide left the right one. Both are linear in time, so checking each tween's two ends is exact.
# Prints every exposure and exits 1 if there is one. Measured cause: head-covering V4 (x +18 at scale 1.0, 12 of 19 photos) and
# Emmanuel Acho p_kids2 (framed x 100%, slid left: black strip on the right).
import re, sys

src = open(sys.argv[1] if len(sys.argv) > 1 else "index.html", encoding="utf-8").read()
origin = {}
for m in re.finditer(r'<img id="(v\d+)"[^>]*style="([^"]*)"', src):
    o = re.search(r"transform-origin:([\d.]+)%", m.group(2))
    full = "object-position:" in m.group(2) and "transform-origin:50% 38%" not in m.group(2)          # tall windows are not full-frame
    if o and full:
        origin[m.group(1)] = float(o.group(1)) / 100
bad = 0
for m in re.finditer(r'tl\.fromTo\("#(v\d+)", \{scale:([\d.]+), x:(-?[\d.]+)\}, \{scale:([\d.]+), x:(-?[\d.]+)[^}]*\}, ([\d.]+)\);', src):
    v, s0, x0, s1, x1, t = m.group(1), *map(float, m.group(2, 3, 4, 5, 6))
    if v not in origin:
        continue
    ox = origin[v]
    for s, x, end in ((s0, x0, "start"), (s1, x1, "end")):
        left, right = (s - 1) * 1080 * ox, (s - 1) * 1080 * (1 - ox)
        if x > left + 0.5 or -x > right + 0.5:
            bad += 1
            side = "LEFT" if x > left + 0.5 else "RIGHT"
            print(f"EDGE {v} at {t:.2f} ({end}): scale {s}, x {x}, origin {ox * 100:.0f}% -> {side} edge uncovered by {max(x - left, -x - right):.1f} px")
print(f"edgecheck: {bad} exposure(s)")
sys.exit(1 if bad else 0)
