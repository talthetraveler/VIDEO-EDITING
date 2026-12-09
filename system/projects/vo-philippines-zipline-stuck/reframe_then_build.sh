#!/bin/bash
# reframe the two raw 360 clips (whole clip, default aim = follow Tal, 540x960), then build the VO reel. Source read-only.
R="/c/Users/taldo/Downloads/videos to edit"
PY="$R/system/vendor/Autocrop-vertical/.venv/Scripts/python.exe"
T="C:/Users/taldo/Downloads/videos to edit/system/tools/insv-reframe.py"
for n in VID_20240223_121832_00_153 VID_20240223_122010_00_154; do
  src="A:/COPY 12/PHILLIPINES/360/$n.insv"
  W="A:/CLAUDE WORK/reels/shorts/work/insv/$n"; mkdir -p "$W"
  [ -f "$W/plan.json" ] || PYTHONUTF8=1 "$PY" "$T" analyze "$src" --out "$W" 2>&1 | tail -1
  [ -f "$W/$n.mp4" ] || PYTHONUTF8=1 "$PY" "$T" render "$src" --out "$W" --span all --size 540x960 --name "$n.mp4" 2>&1 | tail -1
  [ -f "$W/$n.mp4" ] || { echo "REFRAME FAILED $n"; exit 3; }
done
cd "/a/CLAUDE WORK/reels/shorts/tools" && python vo_build4.py "C:/Users/taldo/Downloads/videos to edit/system/projects/vo-philippines-zipline-stuck/edit.json"
