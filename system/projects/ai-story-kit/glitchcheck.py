# Find "glitches" in a rendered story: a picture cut the PLAN did not ask for. Tal 2026-11-25 (Zar Tova 4-5 s, Yossi ~30 s):
# a source clip (a TikTok, a YouTube film) carries its own edits, and a range that crosses one shows a jump cut or a few
# frames of the neighbouring shot. The engine cannot see that, so measure the render: every scene cut is compared with the
# shot boundaries in _eng.log, and a cut more than 3 frames from any boundary is reported with the shot it sits in.
#   python glitchcheck.py <version dir>            (reads _eng.log + draft.mp4; exit 1 = glitches found)
#   python glitchcheck.py <version dir> <video>    (2026-12-09: measure <video> instead of draft.mp4 - the qa gate passes the file it gates)
import sys, os, re, subprocess
d = sys.argv[1]
VID = sys.argv[2] if len(sys.argv) > 2 else os.path.join(d, "draft.mp4")
# 2026-12-16: the NEWEST engine log, not always _eng.log - a re-gate run writes _eng_regate.log / _eng_fix.log, and reading a stale
# _eng.log flagged a planned cut as a glitch (head-covering V4: the Talmud shot moved 43.88 -> 44.82, the old plan said no cut there)
import glob
_logs = [f for f in glob.glob(os.path.join(d, "_eng*.log")) if re.search(r"^\s+[\d.]+-\s*[\d.]+\s+\w+\s+\w\s+\S+", open(f, encoding="utf-8", errors="replace").read(), re.M)]
log = open(max(_logs, key=os.path.getmtime) if _logs else os.path.join(d, "_eng.log"), encoding="utf-8").read()
shots = [(float(a), float(b), seg, k, ref) for a, b, seg, k, ref in re.findall(r"^\s+([\d.]+)-\s*([\d.]+)\s+(\w+)\s+(\w)\s+(\S+)", log, re.M)]
# the planned transitions: a "flash"/"whip"/"pan" makes a 1-2 frame picture change on purpose
FL = {}
try:
    _g = {}
    _cwd = os.getcwd(); os.chdir(d)
    exec(open("story.py", encoding="utf-8").read(), _g)
    os.chdir(_cwd)
    _n = {}
    for x in shots:
        ents = dict(_g["PLAN"]).get(x[2], [])
        k = _n.get(x[2], 0); _n[x[2]] = k + 1
        if k < len(ents) and any(w in str(ents[k][4]) for w in ("flash", "whip", "pan", "glitch", "zoomin")):
            FL[round(x[0], 3)] = ents[k][4]
except Exception as e:
    os.chdir(_cwd)
    print("  (could not read the PLAN transitions:", e, ")")
bounds = sorted({round(s[0], 3) for s in shots} | {round(s[1], 3) for s in shots})
# 2026-12-15b: a planned cut that falls BETWEEN frames lands on the frame next to it (Red Sea V2: plan 28.12, cut at 28.10; Hayun V2
# 28.84 -> 28.83, 61.57). Within one frame (1/30 s, +0.006 for the 2-decimal plan times in _eng.log) of a planned boundary = the planned cut.
PLANNED_TOL = 1 / 30 + 0.006
def _planned(t):
    return any(abs(t - b) <= PLANNED_TOL for b in bounds)
end = shots[-1][1]
out = subprocess.run(["ffmpeg", "-hide_banner", "-i", VID, "-t", f"{end:.2f}", "-an", "-vf",
                      "scale=180:-2,select='gt(scene,0.14)',metadata=print:file=-", "-f", "null", "-"],
                     capture_output=True, text=True).stdout
cuts = [(float(t), float(s)) for t, s in re.findall(r"pts_time:([\d.]+)[\s\S]*?scene_score=([\d.]+)", out)]
bad = []
for t, s in cuts:
    if min(abs(t - b) for b in bounds) <= 0.11:
        continue
    sh = next((x for x in shots if x[0] <= t < x[1]), None)
    bad.append((t, s, sh))
# a micro-shot: two picture changes within 3 frames = one or two frames of some other shot (Yossi 29.43 s: a frame of the
# source's next shot right before our cut). A white "flash" transition makes the same pair, so look before believing it.
for (t1, s1), (t2, s2) in zip(cuts, cuts[1:]):
    if t2 - t1 <= 0.105 and not any(x[0] == t1 for x in bad) and not any(abs(t1 - b) <= 0.15 for b in FL) and not _planned(t1):
        sh = next((x for x in shots if x[0] - 0.11 <= t1 < x[1]), None)
        bad.append((t1, s1, sh))
# frame level: one or two odd frames between two cuts (Yossi 29.43 s scored only 0.11 going in, under any cut threshold).
# Every frame's change score; two changes >= 0.08 within 3 frames in an otherwise still stretch = a stray frame.
allf = subprocess.run(["ffmpeg", "-hide_banner", "-i", VID, "-t", f"{end:.2f}", "-an", "-vf",
                       "scale=180:-2,select='gte(scene,0)',metadata=print:file=-", "-f", "null", "-"], capture_output=True, text=True).stdout
fs = [(float(t), float(v)) for t, v in re.findall(r"pts_time:([\d.]+)[\s\S]*?scene_score=([\d.]+)", allf)]
for i in range(5, len(fs) - 8):
    t1, v1 = fs[i]
    if v1 < 0.08:
        continue
    nxt = [j for j in range(i + 1, i + 4) if fs[j][1] >= 0.08]
    calm = sorted(v for _, v in fs[i - 5:i] + fs[i + 4:i + 9])[4]
    if nxt and calm < 0.03 and not any(abs(t1 - b) <= 0.15 for b in FL) and not any(abs(x[0] - t1) < 0.12 for x in bad) and not _planned(t1):
        sh = next((x for x in shots if x[0] - 0.11 <= t1 < x[1]), None)
        bad.append((t1, v1, sh))
bad.sort(key=lambda x: x[0])
for t, s, sh in bad:
    print(f"  GLITCH? {t:6.2f}s score {s:.2f}  inside {sh[2]} {sh[3]} {sh[4]} ({sh[0]:.2f}-{sh[1]:.2f}), {t - sh[0]:.2f}s in" if sh else f"  GLITCH? {t:.2f}s")
print(f"glitchcheck: {len(cuts)} cuts, {len(bad)} not in the plan")
sys.exit(1 if bad else 0)
