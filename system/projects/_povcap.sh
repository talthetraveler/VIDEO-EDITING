#!/bin/bash
# _povcap.sh <slug> : caption-only re-run of both versions on the kept _RAW files (no re-cut), then logo + 1 s outro.
# Checks the preview decodes cleanly before stamping (2026-11-27: a preview came out with garbled bytes under load).
set -u
S=$1; cd "/c/Users/taldo/Downloads/videos to edit/system"; P=projects/$S
cp $P/edit.json $P/edit-approach.json
for v in approach hook; do
  [ -f $P/edit-$v.json ] || continue
  cp $P/edit-$v.json $P/edit.json
  out=$(python -c "import json;print(json.load(open('$P/edit.json',encoding='utf-8'))['out'])")
  pv=$P/${out%_RAW.mp4}_preview.mp4
  for try in 1 2; do
    python scripts/phrase-captions.py $S preview > $P/cap-$v.log 2>&1 || { echo "$S $v CAPTIONS FAILED"; tail -5 $P/cap-$v.log; break; }
    if [ -z "$(ffmpeg -v error -i $pv -f null - 2>&1 | head -1)" ]; then break; fi
    echo "$S $v preview corrupt, retry $try"
  done
  python scripts/stamp-logo.py $pv $P/${out%_RAW.mp4}_REVIEW.mp4 --width 170 --y 190 > $P/logo-$v.log 2>&1 || { echo "$S $v LOGO FAILED"; tail -3 $P/logo-$v.log; continue; }
  echo "$S $v OK $(ffprobe -v error -show_entries format=duration -of csv=p=0 $P/${out%_RAW.mp4}_REVIEW.mp4)s"
done
cp $P/edit-approach.json $P/edit.json
