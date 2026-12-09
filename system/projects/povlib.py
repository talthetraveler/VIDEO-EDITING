# povlib.py - the shared beat builder for Tal's iCloud POV walk-ups (2026-11-26), lifted from the POV session's
# pov-arno/make-edit.py so every POV is built the same way: WhisperX-aligned words, Tal's lines WIDE, the guest's
# lines pushed in on THEIR face (face-eyes.py, cached per project in faces.json), look C karaoke + pill title.
#   from povlib import Pov ;  p = Pov("pov-france") ; p.B("1483", "first words", "last words", on="them") ...
import json, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
T = os.path.join(HERE, "_frameio/cache/transcripts/")
norm = lambda s: re.sub(r"[^a-z0-9']", "", s.lower())

class Pov:
    def __init__(self, slug):
        self.slug = slug; self.dir = os.path.join(HERE, slug)
        self.SRCF = json.load(open(os.path.join(HERE, "_frameio/cache/local-sources.json"), encoding="utf-8"))
        # a project may also cut clips that sit in the shared iCloud pool (projects/pov-pool/src), so a batch is converted
        # and transcribed once before it is split into stories (2026-11-28)
        self.ID = {v["name"].split(".")[0].replace("IMG_", ""): k for k, v in self.SRCF.items() if isinstance(v, dict) and v.get("slug") == "pov-pool"}
        self.ID.update({v["name"].split(".")[0].replace("IMG_", ""): k for k, v in self.SRCF.items() if isinstance(v, dict) and v.get("slug") == slug})
        self.fp = os.path.join(self.dir, "faces.json")
        self.FACES = json.load(open(self.fp, encoding="utf-8")) if os.path.exists(self.fp) else {}
        self._W = {}
    def words(self, c):
        if c not in self._W:
            d = json.load(open(T + self.ID[c] + ".json", encoding="utf-8"))
            assert d.get("aligned"), f"{c} not WhisperX-aligned"
            self._W[c] = [w for w in d["words"] if norm(w["word"])]
        return self._W[c]
    @staticmethod
    def find(W, phrase, after):
        p = [norm(x) for x in phrase.split()]
        for i in range(len(W) - len(p) + 1):
            if W[i]["start"] >= after - 0.05 and all(norm(W[i + k]["word"]) == p[k] for k in range(len(p))):
                return i
        raise SystemExit(f"not found after {after}: {phrase!r}")
    def face(self, cid, a, z):
        k = f"{cid}:{a:.2f}-{z:.2f}"
        if k not in self.FACES:
            r = subprocess.run(["python", os.path.join(HERE, "../scripts/face-eyes.py"), self.SRCF[cid]["path"], str(a), str(z), "5"], capture_output=True, text=True)
            try: self.FACES[k] = json.loads(r.stdout.strip().splitlines()[-1])
            except Exception: self.FACES[k] = {"found": 0}
            json.dump(self.FACES, open(self.fp, "w", encoding="utf-8"), indent=1)
        return self.FACES[k]
    def B(self, c, first, last, after=0.0, on=None, a_in=None, a_out=None, **opt):
        """on="them": the guest speaks -> push in on their face ("deep" = the emotional reveal). None: Tal speaks -> wide.
        opt overrides the push (e.g. y=0.35 when the head is cut at the top); a_in / a_out = measured in/out points (kept by tidy)."""
        W = self.words(c); i = self.find(W, first, after); j = self.find(W, last, W[i]["start"]) + len(last.split()) - 1
        a, z = round(W[i]["start"], 2), round(W[j]["end"], 2)
        if a_in is not None:
            a = a_in; opt["keepIn"] = True
        if a_out is not None:                            # a measured out-point (QA energy check), kept by tidy
            z = a_out; opt["keepOut"] = True
        o = {"nocap": True}
        if on and z - a < 1.2:                          # a push under 1.2 s reads as a flash (POV session recipe, 2026-11-27)
            on = None
        if on:
            f = self.face(self.ID[c], a, z)
            if f.get("found", 0) >= 2:
                zz = [1.22, 1.38] if on == "deep" else ([1.15, 1.30] if z - a > 5 else [1.22, 1.22])
                o.update({"z": zz, "manual": True, "x": round(f["cx"], 3), "y": round(min(0.8, f["eyeY"] + 0.12), 3)})
            else:
                print(f"  !! no face found for {c} {a}-{z}: left wide")
        o.update(opt)
        return [self.ID[c], a, z, 0.5, " ".join(w["word"] for w in W[i:j + 1]), None, o]
    def write(self, beats, title, out, fix=None, name="edit.json", **extra):
        cfg = {"_brief": "Tal 2026-11-26: his iCloud POV walk-ups in the style of his reference reels (formats/pov-walk-up.md look C).",
               "layout": "vertical", "snap": False, "autoFrame": False, "grade": False, "denoise": 10,
               "captionStyle": "karaoke", "karaokeCase": "spoken", "karaokeItalic": True, "karaokeOutline": True,
               "karaokeWords": 3, "capSize": 74, "capColor": [252, 254, 0], "capY": 0.623,
               "captionFix": {"israel": "Israel", "jewish": "Jewish", "jews": "Jews", "muslim": "Muslim", "muslims": "Muslims",
                              "christian": "Christian", "shabbat shalom": "Shabbat shalom", **(fix or {})},
               "title": title, "titleStyle": "pill", "titleSize": 46, "titleY": 260, "titleHold": 3.0, "out": out, **extra}
        sys.path.insert(0, os.path.join(HERE, "../scripts")); from tidy_beats import tidy
        cfg["beats"] = tidy(beats)
        json.dump(cfg, open(os.path.join(self.dir, name), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        tot = sum(b[2] - b[1] for b in cfg["beats"])
        for b in cfg["beats"]:
            print(f"{b[0][-6:]} {b[1]:7.2f}-{b[2]:7.2f} {b[2]-b[1]:5.1f}s {('P%.2f' % b[6]['z'][1]) if b[6].get('z') else '     '} {b[4][:80]}")
        print(f"{len(cfg['beats'])} beats, {tot:.1f} s -> {name}")
