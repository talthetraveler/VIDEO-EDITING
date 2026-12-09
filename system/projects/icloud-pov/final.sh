#!/bin/bash
# Full-quality render of the 8 iCloud POV videos + Social Accords logo top right (small, above the pill title) + outro.
cd "C:/Users/taldo/Downloads/videos to edit/system"
for s in ghana nigeria india lebanon josh muslim lovefeast haifa; do
  P=projects/pov-$s; U=$(echo $s | tr a-z A-Z)
  node scripts/build-edit.mjs pov-$s > $P/build-final.log 2>&1 || { echo "pov-$s BUILD FAILED"; continue; }
  OUT=$P/POV_${U}_V1.mp4
  node scripts/selfreview.mjs $P/edit.json "$OUT" > $P/selfreview-final.txt 2>&1; echo "pov-$s selfreview exit $?"
  python scripts/stamp-logo.py "$OUT" $P/POV_${U}_FINAL.mp4 --width 170 --y 190 || { echo "pov-$s STAMP FAILED"; continue; }
  ffmpeg -v error -y -ss 2 -i $P/POV_${U}_FINAL.mp4 -frames:v 1 -vf scale=540:-2 $P/final-still.png
  echo "pov-$s done $(ffprobe -v error -select_streams v -show_entries stream=width,height -of csv=p=0 $P/POV_${U}_FINAL.mp4)"
done
echo ALL DONE
