#!/bin/bash
# 2026-11-27 rebuild after Tal's notes: colour matched to Apple (luts), Arno hook starts on "you used to be", pop-ups
# with pictures / symbols / pop-in + sound, Mubin without the Sufis + a pop-up version. One render at a time.
cd "C:/Users/taldo/Downloads/videos to edit/system"
step() {   # step <slug> <make args...>
  local slug=$1; shift
  echo "=== $slug: $*"
  PYTHONUTF8=1 python "$@" > projects/$slug/make.log 2>&1 || { echo "$slug MAKE FAILED"; tail -3 projects/$slug/make.log; return; }
  node scripts/build-edit.mjs $slug --reuse > projects/$slug/build.log 2>&1 || { echo "$slug BUILD FAILED"; tail -5 projects/$slug/build.log; return; }
  echo "  reused: $(grep -c reused projects/$slug/build.log)  colour: $(grep -c 'colour:' projects/$slug/build.log)"
  PYTHONUTF8=1 python scripts/phrase-captions.py $slug preview > projects/$slug/cap.log 2>&1 || { echo "$slug CAPTIONS FAILED"; tail -5 projects/$slug/cap.log; return; }
  grep -E "pops|pop sounds|cues, film" projects/$slug/cap.log | head -3
  local b=$(python -c "import json,re,os;c=json.load(open('projects/$slug/edit.json',encoding='utf-8'));print(re.sub(r'_RAW$','',os.path.splitext(c['out'])[0]))")
  python scripts/stamp-logo.py projects/$slug/${b}_preview.mp4 projects/$slug/${b}_review.mp4 --width 170 --y 190 > /dev/null 2>&1 || echo "  stamp failed"
  ffmpeg -v error -y -i projects/$slug/${b}_review.mp4 -vf scale=360:640 -c:v libx264 -crf 30 -preset veryfast -c:a aac -b:a 64k -movflags +faststart projects/$slug/${b}_chat.mp4
  echo "  -> projects/$slug/${b}_chat.mp4 ($(ffprobe -v error -show_entries format=duration -of csv=p=0 projects/$slug/${b}_review.mp4) s)"
}
step pov-arno projects/pov-arno/make-edit.py hook
step pov-arno projects/pov-arno/make-edit-v2.py
step pov-arno projects/pov-arno/make-edit.py approach
step pov-mubin projects/pov-mubin/make-edit.py hook
step pov-mubin projects/pov-mubin/make-edit.py pops
step pov-black-christian projects/pov-black-christian/make-edit.py
echo QUEUE DONE
