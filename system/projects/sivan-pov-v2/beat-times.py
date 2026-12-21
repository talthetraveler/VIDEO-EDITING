# beat-times.py : turns beat-relative times in edit.json into film seconds, from the beat files' own frame counts.
#   "capYAtBeats":   [[beat_a, rel_a, beat_b, rel_b, y]]  -> "capYAt": [[film_a, film_b, y]]
#   "musicEnvBeats": [[beat, rel, "dB" | "off"]]          -> music-env.txt  ("t:dB,t:dB,...", for music-bed.py --env)
# Why: every re-cut moved the music cues and the caption bands by hand (V2 -> V3 2026-12-21), and a hand-shifted
# time is one more thing that can land a beat early. Beats are named by their index in edit.json.
import glob, json, os, subprocess
P = os.path.dirname(os.path.abspath(__file__))
cfg = json.load(open(os.path.join(P, "edit.json"), encoding="utf-8"))
BD = sorted(glob.glob(os.path.join(P, "beats_*")), key=os.path.getmtime)[-1]
def nframes(f):
    out = subprocess.run(["ffprobe", "-v", "error", "-count_packets", "-select_streams", "v:0", "-show_entries",
                          "stream=nb_read_packets", "-of", "csv=p=0", f], capture_output=True, text=True).stdout
    return int(out.strip().strip(",").split(",")[0])
offs, t = [], 0.0
for i in range(len(cfg["beats"])):
    offs.append(t); t += nframes(os.path.join(BD, f"{i + 1:02d}.mp4")) / 30
cfg["capYAt"] = [[round(offs[a] + ra, 2), round(offs[b] + rb, 2), y] for a, ra, b, rb, y in cfg.get("capYAtBeats", [])]
env = ",".join(f"{max(0, round(offs[b] + r, 2)):g}:{v}" for b, r, v in cfg.get("musicEnvBeats", []))
open(os.path.join(P, "music-env.txt"), "w").write(env)
json.dump(cfg, open(os.path.join(P, "edit.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("beat starts:", " ".join(f"{i}:{o:.2f}" for i, o in enumerate(offs)), f"| end {t:.2f}")
print("capYAt:", cfg["capYAt"]); print("music env:", env)
