# Every spoken word of a beat should appear in that beat's rendered captions (LESSONS 238).
#   python capcheck.py pov-ghana      (reads projects/<slug>/edit.json + selfreview.txt section 2b)
# Prints each beat's words that no caption shows. Filler ("uh", "um") and the captionFix spellings are allowed for.
import json, re, sys
from pathlib import Path

P = Path(__file__).resolve().parent.parent
norm = lambda w: re.sub(r"[^a-z0-9']", "", w.lower())
SKIP = {"", "uh", "um", "hmm", "mm"}

for slug in sys.argv[1:]:
    cfg = json.loads((P / slug / "edit.json").read_text(encoding="utf-8"))
    fix = {norm(f["match"]): norm(f["to"]) for f in cfg.get("captionFix", []) if f.get("to") and " " not in f["match"]}
    shown = {}
    sec = (P / slug / "selfreview.txt").read_text(encoding="utf-8").split("2b.", 1)[1].split("\n3.", 1)[0]
    for m in re.finditer(r"^\s*(\d\d)\s+[\d.]+-[\d.]+\s+(.+)$", sec, re.M):
        shown.setdefault(int(m.group(1)), []).extend(norm(w) for w in m.group(2).split())
    bad = 0
    for i, b in enumerate(cfg["beats"], 1):
        said = [fix.get(norm(w), norm(w)) for w in b[4].split()]
        have = list(shown.get(i, []))
        miss = []
        for w in said:
            if w in SKIP:
                continue
            if w in have:
                have.remove(w)
            else:
                miss.append(w)
        if miss:
            bad += 1
            print(f"{slug} beat {i:02d} missing: {' '.join(miss)}")
    print(f"{slug}: {len(cfg['beats'])} beats, {bad} with words not captioned")
