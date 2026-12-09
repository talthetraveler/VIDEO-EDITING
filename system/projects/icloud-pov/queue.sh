#!/bin/bash
# Render the iCloud POV batch one after another (one render lane; another session uses the other), then gate each:
# selfreview (cuts + rendered captions + contact sheet), capcheck (every spoken word captioned), min-shot,
# and a 360x640 copy for the chat. Results: projects/pov-<s>/CHECK.txt
cd "C:/Users/taldo/Downloads/videos to edit/system"
for s in ghana nigeria india lebanon josh muslim; do
  P=projects/pov-$s
  node scripts/build-edit.mjs pov-$s --preview > $P/build.log 2>&1
  rc=$?
  echo "pov-$s build exit $rc"
  [ $rc -ne 0 ] && continue
  OUT=$(ls $P/POV_*_V1.mp4)
  node scripts/selfreview.mjs $P/edit.json "$OUT" > $P/selfreview.txt 2>&1
  { grep -E "rendered captions|Safe to send|FIX|ends mid|cuts off" $P/selfreview.txt
    python projects/icloud-pov/capcheck.py pov-$s
    node scripts/min-shot.mjs "$OUT" 2>&1 | tail -1; } > $P/CHECK.txt 2>&1
  ffmpeg -v error -y -i "$OUT" -vf scale=360:640 -c:v libx264 -crf 32 -preset veryfast -c:a aac -b:a 64k \
    -movflags +faststart $P/preview-small.mp4
  echo "pov-$s checked"
done
echo QUEUE DONE
