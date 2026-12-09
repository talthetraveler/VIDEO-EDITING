#!/bin/bash
# blackcheck.sh <render.mp4>: exit 1 if any stretch of 0.2 s or more is black (Tal 2026-11-23: "never anything empty on the screen, like empty black").
# A deliberate fade to black in the last second is allowed.
f="$1"; d=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$f")
bad=$(ffmpeg -hide_banner -i "$f" -vf "blackdetect=d=0.2:pix_th=0.10:pic_th=0.95" -an -f null - 2>&1 | grep -o "black_start:[0-9.]* black_end:[0-9.]*" | awk -v D="$d" '{split($1,a,":"); if (a[2] < D-1.0) print}')
if [ -n "$bad" ]; then echo "BLACK FRAMES in $f:"; echo "$bad"; exit 1; fi
echo "no black frames: $f"
