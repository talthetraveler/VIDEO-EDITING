# Shared by the POV walk-up specs (projects/pov-*/make-edit.py), 2026-11-26. formats/pov-walk-up.md section 0.
#   import sys; sys.path.insert(0, ".."); from _pov_common import Spec
#   S = Spec({"1885": "local-...", ...}); S.B("1885", "first words", "last words", after=0, on=None|"him"|"deep")
# A beat is found by its first and last words in the WhisperX-aligned transcript (tidy_beats then sets the cut).
# FRAMING FOLLOWS THE SPEAKER (Tal 2026-11-26, on Arno: "when Arno is speaking, the camera needs to move to him ...
# or zoom in on him"): Tal's lines stay on the wide POV; the stranger's lines (on="him") push in on THEIR FACE,
# measured with face-eyes.py and cached in faces.json - never a guessed centre. A line over 5 s pushes slowly
# (1.15 -> 1.30), a shorter one is a static 1.22 punch, on="deep" (the emotional reveal) goes 1.22 -> 1.38.
# Lines under 1.2 s are not pushed (no flash shots: min-shot.mjs) - merge them into the wide question instead.
import json, os, re, subprocess
HERE = os.path.dirname(os.path.abspath(__file__))
T = os.path.join(HERE, "_frameio", "cache", "transcripts")
norm = lambda s: re.sub(r"[^a-z0-9']", "", s.lower().replace("’", "'"))

class Spec:
    def __init__(self, ids, faces="faces.json"):
        self.ID, self._W, self.faces_path = ids, {}, faces
        self.FACES = json.load(open(faces, encoding="utf-8")) if os.path.exists(faces) else {}
        self.SRC = json.load(open(os.path.join(HERE, "_frameio", "cache", "local-sources.json"), encoding="utf-8"))

    def words(self, c):
        if c not in self._W:
            d = json.load(open(os.path.join(T, self.ID[c] + ".json"), encoding="utf-8"))
            assert d.get("aligned"), f"{c} is not WhisperX-aligned (run tools/align-cache.py)"
            self._W[c] = [w for w in d["words"] if norm(w["word"])]
        return self._W[c]

    def find(self, W, phrase, after):
        p = [norm(x) for x in phrase.split()]
        for i in range(len(W) - len(p) + 1):
            if W[i]["start"] >= after - 0.05 and all(norm(W[i + k]["word"]) == p[k] for k in range(len(p))):
                return i
        near = " ".join(w["word"] for w in W if after - 2 <= w["start"] <= after + 25)
        raise SystemExit(f"not found after {after}: {phrase!r}\n   words there: {near[:300]}")

    def face(self, cid, a, z):
        k = f"{cid}:{a:.2f}-{z:.2f}"
        if k not in self.FACES:
            s = self.SRC[cid]; src = s["path"] if isinstance(s, dict) else s
            r = subprocess.run(["python", os.path.join(HERE, "..", "scripts", "face-eyes.py"), src, str(a), str(z), "5"],
                               capture_output=True, text=True)
            try:
                self.FACES[k] = json.loads(r.stdout.strip().splitlines()[-1])
            except Exception:
                self.FACES[k] = {"found": 0}
            json.dump(self.FACES, open(self.faces_path, "w", encoding="utf-8"), indent=1)
        return self.FACES[k]

    def B(self, c, first, last, after=0.0, on=None, **opt):
        W = self.words(c); i = self.find(W, first, after); j = self.find(W, last, W[i]["start"]) + len(last.split()) - 1
        a, z = round(W[i]["start"], 2), round(W[j]["end"], 2)
        o = {"nocap": True, **opt}
        if on and z - a >= 1.2:
            f = self.face(self.ID[c], a, z)
            if f.get("found", 0) >= 2:
                zz = [1.22, 1.38] if on == "deep" else [1.15, 1.30] if z - a > 5 else [1.22, 1.22]
                o.update({"z": zz, "manual": True, "x": round(f["cx"], 3), "y": round(min(0.8, f["eyeY"] + 0.12), 3)})
            else:
                print(f"  !! no face found for {c} {a}-{z}: left wide")
        return [self.ID[c], a, z, 0.5, " ".join(w["word"] for w in W[i:j + 1]), None, o]

def resolve_pops(cfg):
    """A pop may name its beat by the beat's first words instead of a number (numbers shift between versions)."""
    for p in cfg.get("pops") or []:
        if isinstance(p.get("beat"), str):
            k = [i for i, b in enumerate(cfg["beats"]) if b[4].lower().startswith(p["beat"].lower())]
            assert k, f"pop: no beat starts with {p['beat']!r}"
            p["beat"] = k[0] + 1
    return cfg

def report(cfg):
    for b in cfg["beats"]:
        zz = ("P%.2f" % b[6]["z"][1]) if b[6].get("z") else "     "
        print(f"{b[0][-6:]} {b[1]:7.2f}-{b[2]:7.2f} {b[2]-b[1]:5.1f}s {zz} {b[4][:90]}")
    print(f"{len(cfg['beats'])} beats, {sum(b[2] - b[1] for b in cfg['beats']):.1f} s")
