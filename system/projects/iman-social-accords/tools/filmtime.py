# filmtime.py [--beats] : every word of the take with its FILM time (beat offsets from the rendered beats when present,
# else from edit.json in/out). Used to place B-roll and inserts on the word.
import json, os, glob, subprocess, sys
P = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
cfg = json.load(open(os.path.join(P, "edit.json"), encoding="utf-8"))
tr = json.load(open(r"C:/Users/taldo/Downloads/videos to edit/system/projects/_frameio/cache/transcripts/local-eb9dbf333715d631.json", encoding="utf-8"))
bd = sorted(glob.glob(os.path.join(P, "beats_*")), key=os.path.getmtime)
bd = [d for d in bd if len(glob.glob(d + "/[0-9][0-9].mp4")) == len(cfg["beats"])]
def dur(f): return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f], capture_output=True, text=True).stdout)
off, rows = 0.0, []
for n, b in enumerate(cfg["beats"], 1):
    d = dur(f"{bd[-1]}/{n:02d}.mp4") if bd else b[2] - b[1]
    rows.append((n, off, b[1], b[2], d)); off += d
if "--beats" in sys.argv:
    for n, o, a, b, d in rows: print(f"beat {n:2d} film {o:6.2f}-{o+d:6.2f} ({d:.2f})  src {a:.2f}-{b:.2f}")
    print("film", round(off, 2)); sys.exit()
out = []
for w in tr["words"]:
    for n, o, a, b, d in rows:
        if a - 0.01 <= w["start"] < b:
            out.append(dict(w=w["word"].strip(), t=round(o + w["start"] - a, 2), e=round(o + w["end"] - a, 2), beat=n)); break
json.dump(out, open(os.path.join(P, "filmwords.json"), "w"), indent=0)
print(" ".join(f"{x['w']}@{x['t']}" for x in out))
