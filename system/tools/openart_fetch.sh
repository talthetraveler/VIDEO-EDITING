#!/bin/bash
# openart_fetch.sh <cdn url> <out.mp4|out.png>: download an OpenArt result; videos are conformed to 1080x1920, 30 fps, no audio.
set -e
u="$1"; o="$2"; t="${o%.*}._dl"
curl -s -o "$t" "$u"
case "$o" in
  *.mp4) ffmpeg -v error -y -i "$t" -an -vf "scale=1080:1920:flags=lanczos,fps=30,format=yuv420p" -c:v libx264 -crf 18 "$o"; rm "$t";;
  *) mv "$t" "$o";;
esac
echo "$o $(stat -c %s "$o")"
