#!/bin/bash
# _povfinal.sh <slug> [hook|approach|main] : full-quality 1080x1920 final of one version (captions on the kept _RAW,
# SA logo + 1 s outro) -> <base>_FINAL.mp4, then Frame.io (EDITED BY CLAUDE). Prints FINAL <path> <frameio result>.
set -u
S=$1; V=${2:-hook}; cd "/c/Users/taldo/Downloads/videos to edit/system"; P=projects/$S
spec=$P/edit-$V.json; [ -f $spec ] || spec=$P/edit.json
cp $P/edit.json $P/edit.keep.json; cp $spec $P/edit.json
out=$(python -c "import json;print(json.load(open('$P/edit.json',encoding='utf-8'))['out'])"); base=${out%_RAW.mp4}
python scripts/phrase-captions.py $S > $P/capfinal-$V.log 2>&1 || { echo "$S $V CAPTIONS FAILED"; tail -3 $P/capfinal-$V.log; cp $P/edit.keep.json $P/edit.json; exit 1; }
python scripts/stamp-logo.py $P/${base}_CAP.mp4 $P/${base}_FINAL.mp4 --width 170 --y 190 > $P/logofinal-$V.log 2>&1 || { echo "$S $V LOGO FAILED"; cp $P/edit.keep.json $P/edit.json; exit 1; }
rm -f $P/${base}_CAP.mp4; cp $P/edit.keep.json $P/edit.json; rm -f $P/edit.keep.json
[ -z "$(ffmpeg -v error -i $P/${base}_FINAL.mp4 -f null - 2>&1 | head -1)" ] || { echo "$S $V FINAL CORRUPT"; exit 1; }
fio=$(node scripts/frameio-deliver.mjs $P/${base}_FINAL.mp4 --folder "SHOT IN ISRAEL / FINAL VIDEOS / APPROVED FOR TRIALS" --allow-any-folder 2>&1 | tail -2 | tr '\n' ' ')
echo "FINAL $P/${base}_FINAL.mp4 $(ffprobe -v error -show_entries format=duration -of csv=p=0 $P/${base}_FINAL.mp4)s | $fio"
