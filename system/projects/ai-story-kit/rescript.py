# Re-voice only the segments whose narration changed, and keep every other segment's word timings.
# Tal 2026-11-24: "you're not doing the script writing ... start it better ... so it tells the story."
# Run inside a version folder after editing L / TEXT / PLAN in story.py:
#   python ../../ai-story-kit/rescript.py seg1 seg2 ...
# 1. deletes vo/<seg>.wav (+ el_/orig_ copies) for the named segments; voice.py makes them again (hook segments h* are one take)
# 2. runs engine.py (it rebuilds voice.wav and re-times ALL words), then puts back the saved word timings of every segment
#    that did not change (hand-fixed bite timings survive), and runs engine.py again on the merged words.json
import sys, os, json, shutil, subprocess
KIT = os.path.dirname(os.path.abspath(__file__))
segs = sys.argv[1:]
assert segs, "name the segments that changed"
if any(s.startswith("h") for s in segs):          # the hook is one take: all hook lines are voiced again together
    import importlib.util
    spec = importlib.util.spec_from_file_location("story", "story.py"); S = importlib.util.module_from_spec(spec); spec.loader.exec_module(S)
    segs = sorted(set(segs) | {n for n, _ in S.L if n.startswith("h")})
old = {s["seg"]: s for s in json.load(open("words.json", encoding="utf-8"))}
shutil.copy("words.json", "words.before-rescript.json")
for s in segs:
    for f in (f"vo/{s}.wav", f"vo/el_{s}.mp3", f"vo/orig_{s}.wav"):
        if os.path.exists(f):
            os.remove(f)
env = dict(os.environ, PYTHONUTF8="1")
r = subprocess.run([sys.executable, os.path.join(KIT, "voice.py")], env=env, capture_output=True, text=True)
print(r.stdout[-400:], r.stderr[-400:])
assert r.returncode == 0, "voice.py failed"
for run in (1, 2):
    r = subprocess.run([sys.executable, os.path.join(KIT, "engine.py")], env=env, capture_output=True, text=True)
    open("_eng.log", "w", encoding="utf-8").write(r.stdout + r.stderr)
    assert r.returncode == 0, "engine.py failed: " + (r.stdout + r.stderr)[-600:]
    if run == 1:
        new = json.load(open("words.json", encoding="utf-8"))
        merged = [old[s["seg"]] if (s["seg"] in old and s["seg"] not in segs) else s for s in new]
        json.dump(merged, open("words.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)
        os.utime("voice.wav", None)
kept = [s["seg"] for s in merged if s["seg"] not in segs]
print("re-voiced:", " ".join(segs), "| kept timings:", " ".join(kept))
