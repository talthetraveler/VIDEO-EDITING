#!/bin/bash
# re-caption a version without re-rendering beats: make-edit -> build --reuse (all beats copied) -> captions -> stamp -> chat copy
cd "C:/Users/taldo/Downloads/videos to edit/system"
slug=$1; shift
PYTHONUTF8=1 python "$@" > projects/$slug/make.log 2>&1 || { echo "MAKE FAILED"; exit 1; }
node scripts/build-edit.mjs $slug --reuse > projects/$slug/build.log 2>&1 || { echo "BUILD FAILED"; exit 1; }
PYTHONUTF8=1 python scripts/phrase-captions.py $slug preview > projects/$slug/cap.log 2>&1 || { echo "CAPTIONS FAILED"; tail -3 projects/$slug/cap.log; exit 1; }
b=$(python -c "import json,re,os;c=json.load(open('projects/$slug/edit.json',encoding='utf-8'));print(re.sub(r'_RAW$','',os.path.splitext(c['out'])[0]))")
python scripts/stamp-logo.py projects/$slug/${b}_preview.mp4 projects/$slug/${b}_review.mp4 --width 170 --y 190 >/dev/null 2>&1
ffmpeg -v error -y -i projects/$slug/${b}_review.mp4 -vf scale=360:640 -c:v libx264 -crf 30 -preset veryfast -c:a aac -b:a 64k -movflags +faststart projects/$slug/${b}_chat.mp4
echo "$b done, reused $(grep -c reused projects/$slug/build.log)"
