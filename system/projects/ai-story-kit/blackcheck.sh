#!/bin/bash
# blackcheck.sh <render.mp4>: exit 1 if the render has an EMPTY screen (Tal 2026-11-23: "never anything empty on the screen,
# like empty black"). A deliberate fade to black in the last second is allowed.
#   1) black:      0.2 s or more where 95 % of the picture is black (the old blackcheck.sh rule, unchanged)
#   2) near-black: 0.5 s or more where 92 % of the picture is black - a dark card with a few small icons or a small caption on it
#                  (2026-12-15 audit: Hedy 3.75-6.03 icons on black, Buffett 34.0-35.4 black card before "$72 BILLION").
#                  92 % is measured: those two are 95-100 % dark; a real low-key picture (Hedy's noir silhouette) is ~86 %.
f="$1"; d=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$f")
scan() { ffmpeg -hide_banner -i "$f" -vf "blackdetect=d=$1:pix_th=0.10:pic_th=$2" -an -f null - 2>&1 | grep -o "black_start:[0-9.]* black_end:[0-9.]*" | awk -v D="$d" '{split($1,a,":"); if (a[2] < D-1.0) print}'; }
bad=$(scan 0.2 0.95); near=$(scan 0.5 0.92)
if [ -n "$bad$near" ]; then
  echo "BLACK FRAMES in $f:"; [ -n "$bad" ] && echo "$bad"
  [ -n "$near" ] && { echo "NEAR-BLACK (92% dark, >= 0.5 s):"; echo "$near"; }
  exit 1
fi
echo "no black frames: $f"
