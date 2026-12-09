#!/bin/bash
# Picture strips around every glitchcheck flag: 9 frames each (-4..+4 frames). bash glitchsheet.sh <version dir> <out.png>
d=$1; out=$2; tmp=$(mktemp -d); i=0
for t in $(python "$(dirname "$0")/glitchcheck.py" "$d" | grep -o "GLITCH? *[0-9.]*" | awk '{print $2}'); do
  s=$(python -c "print(max(0,$t-0.135))")
  ffmpeg -v error -y -ss $s -i "$d/draft.mp4" -vf "scale=144:256,tile=9x1" -frames:v 1 "$tmp/r$(printf %02d $i).png"; i=$((i+1))
done
[ $i -gt 0 ] && ffmpeg -v error -y -i "$tmp/r%02d.png" -vf "tile=1x$i" -frames:v 1 "$out"; rm -rf "$tmp"; echo "$i strips"
