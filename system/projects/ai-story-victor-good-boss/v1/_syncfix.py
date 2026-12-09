# SNAPCUTS moves cuts onto word onsets but keeps each shot's media offset, so a cut back INTO an in-sync bite
# ("b_<seg>_0.mp4@2.9") can land up to 0.3 s early or late -> lip sync off. Run after engine.py: it rewrites every bite
# offset in story.py to the shot's real start inside its segment (timeline.json). Run engine.py again afterwards
# (offsets do not change the snapped cut times, so the second build is final). Prints what it moved.
import json, re
TL = json.load(open("timeline.json", encoding="utf-8"))
T, shots = TL["T"], TL["shots"]
s = open("story.py", encoding="utf-8").read()
moved = 0
for st, en, k, ref, x, fl, seg in shots:
    m = re.match(r"b_(\w+?)_0\.mp4@([\d.]+)$", ref)
    if not m or m.group(1) != seg or float(m.group(2)) == 0:
        continue
    real = round(st - T[seg][0], 2)
    if abs(real - float(m.group(2))) > 0.015:
        old = f'"{ref}"'
        new = f'"b_{seg}_0.mp4@{real}"'
        assert s.count(old) == 1, ref
        s = s.replace(old, new)
        moved += 1
        print(f"{seg}: {ref} -> @{real}")
open("story.py", "w", encoding="utf-8").write(s)
print("syncfix:", moved, "offsets moved")
