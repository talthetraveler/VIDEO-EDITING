#!/usr/bin/env python
"""matchcut-rank: rank clip pairs as match cuts (end of A -> start of B).

Idea from Netflix/matchcut (arXiv 2210.05766): a match cut = two shots whose
frames look alike (their best frame encoder was CLIP) and/or whose motion matches.
Their repo ships only the evaluation code over a 3 GB pre-computed embedding set,
so this re-implements the scoring on our footage: CLIP ViT-B/32 on CPU for frame
similarity, Farneback optical flow for motion direction, a tiny luminance thumbnail
for composition. Nothing leaves the machine.

Run:   python -I system/tools/matchcut-rank.py A.mp4 B.mp4@2.0-6.5 C.mp4@-4 --top 10
Clip spec: PATH or PATH@IN-OUT (seconds; either side may be blank: @3-  @-8).
Options: --top N  --edge 0.5 (sec of footage read at each cut point)  --weights clip,layout,motion
         --json  --keep-frames DIR
Score = weighted mean of: clip (cos sim of CLIP embeddings, rescaled), layout (24x24 luma
correlation), motion (flow direction x magnitude agreement; static-vs-static = neutral 0.5).
Scores are for RANKING candidates, not absolute truth. Look at the top few yourself.
"""
import argparse, itertools, json, os, shutil, subprocess, sys, tempfile, time
import numpy as np, cv2

ROOT = os.path.dirname(os.path.abspath(__file__))
VENV_PY = os.path.join(ROOT, "sd-venv", "Scripts", "python.exe")
EMBED = os.path.join(ROOT, "matchcut-embed.py")


def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")


def duration(path):
    r = run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path])
    return float(r.stdout.strip())


def parse(spec):
    if "@" in spec and not os.path.exists(spec):
        path, rng = spec.rsplit("@", 1)
    else:
        path, rng = spec, ""
    a, _, b = rng.partition("-") if rng else ("", "", "")
    d = duration(path)
    t_in = float(a) if a else 0.0
    t_out = min(float(b) if b else d, d)
    label = os.path.basename(path) + (f"@{t_in:g}-{t_out:g}" if rng else "")
    return dict(path=path, t_in=t_in, t_out=t_out, label=label)


def grab(path, start, length, outdir, tag, fps=10):
    """Extract frames at `fps` over [start, start+length], 320 px wide. Returns sorted file list."""
    pat = os.path.join(outdir, f"{tag}_%02d.png")
    run(["ffmpeg", "-v", "error", "-y", "-ss", f"{max(start, 0):.3f}", "-i", path, "-t", f"{length:.3f}",
         "-vf", f"fps={fps},scale=320:-2", pat])
    return sorted(os.path.join(outdir, f) for f in os.listdir(outdir) if f.startswith(tag + "_"))


def flow_stats(files):
    g = [cv2.cvtColor(cv2.imread(f), cv2.COLOR_BGR2GRAY) for f in files]
    g = [cv2.resize(x, (160, int(160 * x.shape[0] / x.shape[1]))) for x in g]
    vs = []
    for a, b in zip(g, g[1:]):
        fl = cv2.calcOpticalFlowFarneback(a, b, None, 0.5, 3, 15, 3, 5, 1.2, 0)
        vs.append(fl.reshape(-1, 2).mean(0))
    if not vs:
        return np.zeros(2)
    return np.mean(vs, axis=0)  # px per sample step @160 px wide


def thumb(f):
    g = cv2.cvtColor(cv2.imread(f), cv2.COLOR_BGR2GRAY)
    t = cv2.resize(g, (24, 24), interpolation=cv2.INTER_AREA).astype("float32").ravel()
    t -= t.mean()
    n = np.linalg.norm(t)
    return t / n if n > 1e-6 else t


def motion_sim(v1, v2, thr=0.25):
    m1, m2 = np.linalg.norm(v1), np.linalg.norm(v2)
    if m1 < thr and m2 < thr:
        return 0.5, "static/static"
    if m1 < thr or m2 < thr:
        return 0.25, "static/moving"
    cos = float(v1 @ v2 / (m1 * m2))
    ratio = min(m1, m2) / max(m1, m2)
    return ((cos + 1) / 2) * (0.5 + 0.5 * ratio), "dir cos %+.2f, speed ratio %.2f" % (cos, ratio)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("clips", nargs="+")
    ap.add_argument("--top", type=int, default=10)
    ap.add_argument("--edge", type=float, default=0.5)
    ap.add_argument("--weights", default="0.6,0.25,0.15", help="clip,layout,motion")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--keep-frames")
    a = ap.parse_args()
    w = [float(x) for x in a.weights.split(",")]
    w = [x / sum(w) for x in w]
    segs = [parse(s) for s in a.clips]
    if len(segs) < 2:
        sys.exit("need at least 2 clips")
    tmp = a.keep_frames or tempfile.mkdtemp(prefix="matchcut_")
    os.makedirs(tmp, exist_ok=True)
    try:
        t0 = time.time()
        for i, s in enumerate(segs):
            L = min(a.edge, max(0.2, s["t_out"] - s["t_in"]))
            s["out_files"] = grab(s["path"], s["t_out"] - L - 0.04, L, tmp, f"c{i}o")
            s["in_files"] = grab(s["path"], s["t_in"], L, tmp, f"c{i}i")
            if len(s["out_files"]) < 2 or len(s["in_files"]) < 2:
                sys.exit(f"could not read frames from {s['label']}")
            s["out_v"], s["in_v"] = flow_stats(s["out_files"]), flow_stats(s["in_files"])
            s["out_t"], s["in_t"] = thumb(s["out_files"][-1]), thumb(s["in_files"][0])
        print("frames+flow: %.1fs" % (time.time() - t0), file=sys.stderr)
        use = []
        for s in segs:
            s["out_k"], s["in_k"] = s["out_files"][-3:], s["in_files"][:3]
            use += s["out_k"] + s["in_k"]
        lst = os.path.join(tmp, "list.txt")
        open(lst, "w", encoding="utf-8").write("\n".join(use))
        npy = os.path.join(tmp, "emb.npy")
        r = run([VENV_PY, "-I", EMBED, lst, npy])
        if r.returncode:
            sys.exit("CLIP embedding failed:\n" + r.stderr[-1500:])
        print("clip: %.1fs total" % (time.time() - t0), file=sys.stderr)
        E = np.load(npy)
        idx = {f: i for i, f in enumerate(use)}

        def emb(files):
            v = E[[idx[f] for f in files]].mean(0)
            return v / np.linalg.norm(v)

        for s in segs:
            s["out_e"], s["in_e"] = emb(s["out_k"]), emb(s["in_k"])
        rows = []
        for A, B in itertools.permutations(segs, 2):
            cos = float(A["out_e"] @ B["in_e"])
            clip_s = min(max((cos - 0.5) / 0.5, 0), 1)  # same-ish frames ~0.9-1.0, unrelated ~0.5-0.75
            lay = (float(A["out_t"] @ B["in_t"]) + 1) / 2
            mot, why = motion_sim(A["out_v"], B["in_v"])
            score = w[0] * clip_s + w[1] * lay + w[2] * mot
            rows.append(dict(a=A["label"], b=B["label"], score=round(score, 4), clip_cos=round(cos, 4),
                             layout=round(lay, 3), motion=round(mot, 3), motion_note=why))
        rows.sort(key=lambda r: -r["score"])
        rows = rows[:a.top]
        if a.json:
            print(json.dumps(rows, indent=2))
        else:
            print(f"{'#':>2} {'score':>6} {'clip':>6} {'lay':>5} {'mot':>5}  A(end) -> B(start)   [motion]")
            for i, r in enumerate(rows, 1):
                print(f"{i:>2} {r['score']:>6.3f} {r['clip_cos']:>6.3f} {r['layout']:>5.2f} {r['motion']:>5.2f}  {r['a']} -> {r['b']}   [{r['motion_note']}]")
    finally:
        if not a.keep_frames:
            shutil.rmtree(tmp, ignore_errors=True)


if __name__ == "__main__":
    main()
