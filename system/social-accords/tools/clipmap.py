# clipmap.py <project_dir> <Name_Clip_Map.csv>
# The exact clip/timestamp breakdown of a cut, from what assemble.py actually built (Edit_Project/build/timeline_resolved.csv)
# plus the words heard in each shot (Transcripts/*.json) and the voiceover lines laid over it.
import csv, json, os, sys
PRJ, OUT = sys.argv[1], sys.argv[2]
TLJ = sys.argv[3] if len(sys.argv) > 3 else "timeline.json"
B = os.path.join(PRJ, "Edit_Project", "build")
tl = json.load(open(os.path.join(PRJ, "Edit_Project", TLJ), encoding="utf-8"))
rows = list(csv.DictReader(open(os.path.join(B, tl["name"] + "_resolved.csv"), encoding="utf-8")))
beats = {b["id"]: b for b in tl["beats"]}
start = {r["beat"]: float(r["timeline_in"]) for r in rows}

def words(src, a, e):
    tj = os.path.join(PRJ, "Transcripts", os.path.splitext(os.path.basename(src))[0] + ".json")
    if not os.path.exists(tj): return ""
    d = json.load(open(tj, encoding="utf-8"))
    return " ".join(w["w"] for s in d["segments"] for w in s["words"] if w["s"] >= a - .05 and w["e"] <= e + .15)

vo_at = {}
for v in tl.get("vo", []):
    t = start[v["at"]] + v.get("offset", 0); vo_at.setdefault(v["at"], []).append(v)
with open(OUT, "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["#", "timeline_in", "timeline_out", "source_file", "source_in", "source_out", "sound",
                "dialogue heard (from the transcript)", "voiceover over this shot", "visual / placement"])
    for k, r in enumerate(rows, 1):
        b = beats[r["beat"]]; snd = b.get("audio", "sync"); dlg = ""
        if b.get("kind") in ("photo", "card"): snd = "-"
        elif isinstance(snd, dict):
            dlg = words(snd["src"], snd["in"], snd["in"] + b["out"] - b["in"]); snd = "sound from " + os.path.basename(snd["src"]) + f" @{snd['in']}"
        elif snd == "sync":
            dlg = words(b["src"], b["in"], b["out"])
        a, e = float(r["timeline_in"]), float(r["timeline_out"])
        vos = [v for v in tl.get("vo", []) if start[v["at"]] + v.get("offset", 0) < e and
               start[v["at"]] + v.get("offset", 0) + (v["out"] - v["in"] if v.get("src") else v.get("dur", 0)) > a]
        w.writerow([k, f"{a:.2f}", f"{e:.2f}", os.path.basename(b.get("src", "")) or "(generated card)",
                    r["source_in"], r["source_out"], snd, dlg, " / ".join(f"{v['id']}: {v['text']}" for v in vos), b.get("note", "")])
print("wrote", OUT, len(rows), "rows")
