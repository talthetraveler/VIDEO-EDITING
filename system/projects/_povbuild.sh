#!/bin/bash
# _povbuild.sh <slug> : builds the approach cut (edit.json) and the hook cut (edit-hook.json) of an iCloud POV,
# captions them (preview 540x960), stamps the SA logo + 1 s outro. One render at a time, low priority.
set -u
S=$1; cd "/c/Users/taldo/Downloads/videos to edit/system"; P=projects/$S
cp $P/edit.json $P/edit-approach.json
for v in approach hook; do
  cp $P/edit-$v.json $P/edit.json
  out=$(python -c "import json;print(json.load(open('$P/edit.json',encoding='utf-8'))['out'])")
  node scripts/build-edit.mjs $S --reuse > $P/build-$v.log 2>&1 || { echo "$S $v BUILD FAILED"; tail -5 $P/build-$v.log; continue; }
  python scripts/phrase-captions.py $S preview > $P/cap-$v.log 2>&1 || { echo "$S $v CAPTIONS FAILED"; tail -5 $P/cap-$v.log; continue; }
  pv=$P/${out%_RAW.mp4}_preview.mp4
  [ -z "$(ffmpeg -v error -i $pv -f null - 2>&1 | head -1)" ] || { echo "$S $v preview corrupt, re-captioning"; python scripts/phrase-captions.py $S preview > $P/cap-$v.log 2>&1; }
  python scripts/stamp-logo.py $pv $P/${out%_RAW.mp4}_REVIEW.mp4 --width 170 --y 190 > $P/logo-$v.log 2>&1 || { echo "$S $v LOGO FAILED"; tail -5 $P/logo-$v.log; continue; }
  echo "$S $v OK $(ffprobe -v error -show_entries format=duration -of csv=p=0 $P/${out%_RAW.mp4}_REVIEW.mp4)s"
done
cp $P/edit-approach.json $P/edit.json
