#!/bin/bash
# Tal 2026-11-23 (his Oasis video): "I like the ending screen on that video. That's the end screen we should want to do."
# Appends his gold SA logo outro (assets/brand/social-accords-outro.mp4, cut from Oasis.mov 113.80-118.80) after a render.
#   bash append-outro.sh draft.mp4 out.mp4
set -e
O=$(node "C:/Users/taldo/Downloads/videos to edit/system/scripts/make-outro.mjs")
ffmpeg -v error -y -i "$1" -i "$O" -filter_complex "[0:v]fps=30,scale=1080:1920,setsar=1,format=yuv420p[v0];[1:v]fps=30,scale=1080:1920,setsar=1,format=yuv420p[v1];[0:a]aformat=sample_rates=48000:channel_layouts=stereo[a0];[1:a]aformat=sample_rates=48000:channel_layouts=stereo[a1];[v0][a0][v1][a1]concat=n=2:v=1:a=1[v][a]" -map "[v]" -map "[a]" -c:v libx264 -crf 18 -preset fast -c:a aac -b:a 192k -movflags +faststart "$2"
