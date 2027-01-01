#!/usr/bin/env python
"""THE STORYBOARD GATE. Tal, 2027-01-02: before rendering any video he sees the whole video on one or two pages, and approves.

  python storyboard.py make    <project>/storyboard.json          -> Storyboard_1.jpg (_2.jpg), timings, automatic flags, benchmark
  python storyboard.py approve <project>/storyboard.json "<Tal's own words>"
  python storyboard.py check   <project>/storyboard.json          -> exit 0 approved, 3 not approved or changed since

build-edit.mjs runs the same check (lib/storyboard-gate.mjs), so an unapproved board cannot become a full render.
ONE LINE IS NEVER ONE SHOT (his words): a line holds several shots, each its own picture.

storyboard.json: {"title","format","music","music_ok","voice_recorded","rate":2.9,"his_words":"what Tal wrote himself",
 "viewer":["what a cold viewer would leave at -> what was changed"],
 "lines":[{"who":"VO|CAM|REAL|NONE","say":"words","sec":3.2 (REAL/NONE; VO is timed from the words),"cap":"","sound":"","feel":"","tal_sec":seconds of a REAL line that are Tal himself,
   "shots":[{"src":"clip or picture","t":1.5,"d":1.0 (else shares the line),"what":"short label","crop":[cx,cy,zoom],
     "kind":"hook|story|travel|cam|emotion|talk","from":"yours|online|graphic|film","credit":"owner","flag":"weak: ..."}]}]}
"""
import hashlib, importlib, json, statistics, subprocess, sys, time
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageOps

sys.path.insert(0, str(Path(__file__).parent))
# his lengths, 2027-01-02: "creative guidelines to test", so outside = a flag to look at, never an error
LEN = {"hook": (.5, 1.5), "story": (1, 2.5), "travel": (.5, 2), "cam": (2, 4), "emotion": (3, 6), "talk": (0, 99)}
# the two benchmark videos he sent, counted 2027-01-01 (formats/host-explainer.md 3)
BENCH = {"shots a minute": (40, 43), "middle shot length": (1.1, 1.2), "other people talking, %": (13, 18)}
COL = {"yours": "#2E7D5B", "online": "#C2571F", "graphic": "#3D6FD9", "film": "#7A4FC0"}
TAG = {"yours": "your footage", "online": "found online", "graphic": "graphic", "film": "you still film this"}
WHO = {"VO": "VOICEOVER", "CAM": "YOU TO CAMERA", "REAL": "REAL VOICE", "NONE": "NO WORDS"}


def font(s, b=True):
    for p in (["C:/Windows/Fonts/seguisb.ttf", "C:/Windows/Fonts/arialbd.ttf"] if b else ["C:/Windows/Fonts/segoeui.ttf", "C:/Windows/Fonts/arial.ttf"]):
        if Path(p).exists(): return ImageFont.truetype(p, s)
    return ImageFont.load_default(s)


def clean(b): return {k: ([{a: c for a, c in l.items() if a[0] != "_"} | {"shots": [{a: c for a, c in s.items() if a[0] != "_"} for s in l["shots"]]} for l in v] if k == "lines" else v) for k, v in b.items() if k != "approval"}
def digest(b): return hashlib.sha256(json.dumps(clean(b), sort_keys=True, ensure_ascii=False).encode()).hexdigest()[:16]


def timed(b):
    t, n = 0.0, 0
    for l in b["lines"]:
        d = l.get("sec") or max(1.0, len(l.get("say", "").split()) / b.get("rate", 2.9) + .25)
        fixed = sum(s.get("d", 0) for s in l["shots"]); free = [s for s in l["shots"] if not s.get("d")]
        d = max(d, fixed + .5 * len(free)); l["_a"], l["_d"] = t, d if free else max(d, fixed)
        k = 1 if free else l["_d"] / fixed
        for s in l["shots"]:
            n += 1; s["_n"], s["_a"] = n, t; s["_d"] = s["d"] * k if s.get("d") else (l["_d"] - fixed) / len(free); t += s["_d"]
    return t


def numbers(b, total):
    S = [s for l in b["lines"] for s in l["shots"]]
    return {"shots a minute": len(S) / total * 60, "middle shot length": statistics.median(s["_d"] for s in S), "other people talking, %": sum(l["_d"] - l.get("tal_sec", 0) for l in b["lines"] if l["who"] == "REAL") / total * 100}


def auto(b, total):
    """What a machine can see. What is BORING is written by hand in "viewer", after reading the board as a stranger."""
    S = [s for l in b["lines"] for s in l["shots"]]; G, used = [], {}
    for s in S:
        F = s["_f"] = [s["flag"]] if s.get("flag") else []
        lo, hi = LEN[s.get("kind", "story")]
        if not lo - .05 <= s["_d"] <= hi + .05: F.append(f"{s['_d']:.1f} s, your guide says {lo} to {hi}")
        if s["from"] == "film": F.append("missing: film this")
        elif not s.get("src") or not Path(s["src"]).exists(): F.append("missing: no picture")
        if s.get("src"):
            k = (s["src"], round(float(s.get("t", 0))))
            if k in used: F.append(f"same picture as {used[k]}")
            used.setdefault(k, s["_n"])
    for l in b["lines"]:
        if l["who"] == "VO" and len(l["shots"]) == 1 and l["_d"] > 2.5 and l["shots"][0].get("kind") != "emotion": l["shots"][0]["_f"].append("one shot for a whole line")
    if not b.get("voice_recorded"): G.append("Your voice is not recorded yet, so the times are estimates")
    if not b.get("music_ok"): G.append("Music is not final: " + b.get("music", "nothing chosen"))
    own = sorted({s["credit"] for s in S if s.get("credit")})
    if own: G.append("These clips are not ours, they belong to: " + ", ".join(own))
    g = [s for s in S if s["from"] == "graphic"]
    if len(g) > 3: G.append(f"{len(g)} graphics, is there real footage instead?")
    if not any(l["who"] == "REAL" for l in b["lines"]): G.append("Nobody but you speaks")
    try:
        vc = importlib.import_module("voice-check")
        for n, t, w in vc.check([(i + 1, l["say"]) for i, l in enumerate(b["lines"]) if l.get("say") and l["who"] in ("VO", "CAM")], b.get("his_words", "")): G.append(f"Voice check, “{t[:38]}…”: {'; '.join(w)}")
    except Exception as e: G.append(f"Voice check did not run: {e}")
    return G


def still(s, W, H, tmp):
    if not s.get("src") or not Path(s["src"]).exists():
        im = Image.new("RGB", (W, H), "#241b36"); d = ImageDraw.Draw(im); c = W // 2
        d.ellipse((c - 45, 120, c + 45, 210), fill="#8d6bd0"); d.pieslice((c - 90, 225, c + 90, 480), 180, 360, fill="#8d6bd0"); return im
    p = Path(s["src"])
    if p.suffix.lower() in (".mp4", ".mov", ".mkv"):
        o = tmp / (hashlib.md5(f"{p}{s.get('t', 0)}".encode()).hexdigest() + ".jpg")
        if not o.exists(): subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(s.get("t", 0)), "-i", str(p), "-frames:v", "1", "-vf", "scale=-2:900", "-q:v", "3", str(o)], check=True)
        p = o
    im = ImageOps.exif_transpose(Image.open(p)).convert("RGB")
    cx, cy, z = s.get("crop") or (.5, .5, 1); r = W / H; h = im.height * z; w = h * r
    if w > im.width: w, h = im.width, im.width / r
    x = min(max(cx * im.width - w / 2, 0), im.width - w); y = min(max(cy * im.height - h / 2, 0), im.height - h)
    return im.crop((int(x), int(y), int(x + w), int(y + h))).resize((W, H), Image.LANCZOS)


def wrap(d, s, f, w):
    L = [""]
    for k in s.split():
        q = (L[-1] + " " + k).strip()
        if d.textlength(q, font=f) <= w: L[-1] = q
        else: L.append(k)
    return L


mmss = lambda t: f"{int(t // 60)}:{t % 60:04.1f}"


def make(path):
    b = json.loads(path.read_text("utf8")); L = b["lines"]; total = timed(b); G = auto(b, total); N = numbers(b, total); n = sum(len(l["shots"]) for l in L)
    tmp = path.parent / "_sb"; tmp.mkdir(exist_ok=True)
    M, GAP, C, W, H = 30, 12, 6, 236, 420; PW = 2 * M + C * W + (C - 1) * GAP
    pr = ImageDraw.Draw(Image.new("RGB", (9, 9))); fs, fd, fl, fw = font(38), font(25, False), font(21), font(22, False)
    def width(l): n = min(C, max(2, len(l["shots"]))); return n if len(l.get("say", "")) < 34 * n else min(C, n + 1)
    def block(l, c):
        BW = c * W + (c - 1) * GAP
        say = f"“{l['say']}”" if l["who"] == "REAL" else l.get("say", ""); head = [(x, fs, "#fff", 48) for x in (wrap(pr, say, fs, BW) if say else [])]
        tail = [(x, fd, c, 34) for lab, c in (("sound", "#8fd3ff"), ("feel", "#FACC27")) if l.get(lab) for x in wrap(pr, {"sound": "Sound: ", "feel": "Why: "}[lab] + l[lab], fd, BW)]
        rows = []
        for k in range(0, len(l["shots"]), C):
            R = []
            for s in l["shots"][k:k + C]: R.append((s, [(x, fw, "#e8ebf0") for x in wrap(pr, s.get("what", ""), fw, W - 4)] + [(x, fl, "#FF8A7A") for f in s["_f"] for x in wrap(pr, f, fl, W - 4)]))
            rows.append((R, H + 8 + 28 * max(len(t) for _, t in R) + 10))
        return head, rows, tail, 44 + sum(x[3] for x in head) + sum(h for _, h in rows) + sum(x[3] for x in tail) + 34
    rowsL, cur, used = [], [], 0
    for i, l in enumerate(L):
        c = width(l)
        if cur and used + c > C: rowsL.append(cur); cur, used = [], 0
        cur.append((i, used, c)); used += c
    rowsL.append(cur); B = {i: block(L[i], c) for q in rowsL for i, _, c in q}; RH = [max(B[i][3] for i, _, _ in q) for q in rowsL]; half = sum(RH) / 2; cut, acc = len(RH), 0
    for i, x in enumerate(RH):
        if acc + x / 2 > half: cut = i; break
        acc += x
    pages = [range(0, cut), range(cut, len(RH))] if sum(RH) > 3600 else [range(len(RH))]; out = []
    for pg, P in enumerate(pages):
        last = pg == len(pages) - 1; fb = font(28, False)
        foot = [("WHAT A STRANGER WOULD LEAVE AT, AND WHAT I CHANGED", b.get("viewer", [])), ("MISSING OR STILL OPEN", G)] if last else []
        fh = sum(60 + sum(40 * len(wrap(pr, "• " + x, fb, PW - 2 * M - 20)) for x in v) for _, v in foot)
        top = 262; im = Image.new("RGB", (PW, top + sum(RH[q] for q in P) + fh + 30), "#111318"); d = ImageDraw.Draw(im)
        d.text((M, 18), b["title"], font=font(54), fill="#fff"); d.text((PW - M, 36), f"page {pg + 1} of {len(pages)}", font=font(28), fill="#9aa3b2", anchor="ra")
        d.text((M, 92), f"about {total:.0f} seconds, {n} shots, {b.get('format', '')}", font=font(30, False), fill="#c9ced8")
        d.text((M, 132), "yours now / your 2 best:   " + "    ".join(f"{k} {N[k]:.1f} / {v[0]}-{v[1]}" for k, v in BENCH.items()), font=font(24, False), fill="#FACC27")
        for l in L:
            for s in l["shots"]:
                x0, x1 = M + s["_a"] / total * (PW - 2 * M), M + (s["_a"] + s["_d"]) / total * (PW - 2 * M); d.rectangle((x0 + 1, 176, max(x0 + 2, x1 - 1), 206), fill=COL[s["from"]] if any(l is L[i] for q in P for i, _, _ in rowsL[q]) else "#343a46")
        x = M
        for k in COL:
            if any(s["from"] == k for l in L for s in l["shots"]): d.rectangle((x, 220, x + 22, 242), fill=COL[k]); d.text((x + 30, 215), TAG[k], font=font(23, False), fill="#c9ced8"); x += 60 + pr.textlength(TAG[k], font=font(23, False))
        y = top
        for q in P:
            d.line((M, y - 8, PW - M, y - 8), fill="#343a46", width=2); y0 = y
            for i, col, _ in rowsL[q]:
                l, (head, rows, tail, _), X, y = L[i], B[i], M + col * (W + GAP), y0
                d.text((X, y), f"{mmss(l['_a'])}   {WHO[l['who']]}", font=font(24), fill="#9aa3b2"); y += 38
                for t, f, c, h in head: d.text((X, y), t, font=f, fill=c); y += h
                y += 6
                for R, h in rows:
                    for k, (s, T) in enumerate(R):
                        x = X + k * (W + GAP); im.paste(still(s, W, H, tmp), (x, y)); d.rectangle((x, y + H - 7, x + W - 1, y + H - 1), fill=COL[s["from"]])
                        if s["_f"]: d.rectangle((x - 3, y - 3, x + W + 2, y + H + 2), outline="#FF5C4D", width=5)
                        d.rounded_rectangle((x + 8, y + 8, x + 58, y + 52), 10, fill="#FACC27"); d.text((x + 33, y + 29), str(s["_n"]), font=font(29), fill="#111", anchor="mm")
                        t = f"{s['_d']:.1f} s"; w = d.textlength(t, font=fl); d.rounded_rectangle((x + W - w - 24, y + 8, x + W - 8, y + 42), 8, fill="#000"); d.text((x + W - w - 16, y + 10), t, font=fl, fill="#fff")
                        for j, (t, f, c) in enumerate(T): d.text((x + 2, y + H + 6 + 28 * j), t, font=f, fill=c)
                    y += h
                for t, f, c, h in tail: d.text((X, y), t, font=f, fill=c); y += h
            y = y0 + RH[q]
        for t, v in foot:
            d.text((M, y), t, font=font(30), fill="#FF8A7A"); y += 48
            for z in v:
                for q in wrap(pr, "• " + z, fb, PW - 2 * M - 20): d.text((M, y), q, font=fb, fill="#fff"); y += 40
            y += 12
        o = path.parent / f"Storyboard_{pg + 1}.jpg"; im.save(o, quality=86); out.append(o)
    for l in L:
        print(f"{mmss(l['_a'])} {l['who']:<4} {l['_d']:.1f}s {l.get('say', '')[:80]}")
        for s in l["shots"]: print(f"   {s['_n']:>2} {s['_d']:.1f}s {s.get('what', '')}" + "".join(f"  ! {f}" for f in s["_f"]))
    print("\n".join("! " + g for g in G)); print({k: round(v, 1) for k, v in N.items()}, f"{total:.1f} s, id {digest(b)}"); print(*out, sep="\n")


def check(path):
    b = json.loads(path.read_text("utf8")); a = b.get("approval")
    if not a: print("STORYBOARD NOT APPROVED: send the pages to Tal and wait for his yes"); return 3
    if a["id"] != digest(b): print("STORYBOARD CHANGED after his approval: send the new pages"); return 3
    print(f"storyboard approved {a['when']}: {a['words']}"); return 0


if __name__ == "__main__":
    if len(sys.argv) < 3 or sys.argv[1] not in ("make", "approve", "check"): sys.exit(__doc__)
    p = Path(sys.argv[2]); cmd = sys.argv[1]
    if cmd == "make": make(p)
    elif cmd == "check": sys.exit(check(p))
    else:
        if len(sys.argv) < 4 or not sys.argv[3].strip(): sys.exit("approve needs Tal's own words, as he wrote them")
        b = json.loads(p.read_text("utf8")); b["approval"] = {"when": time.strftime("%Y-%m-%d %H:%M"), "words": sys.argv[3], "id": digest(b)}
        p.write_text(json.dumps(b, ensure_ascii=False, indent=1), "utf8"); check(p)
