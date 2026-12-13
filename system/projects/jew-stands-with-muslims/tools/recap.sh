#!/bin/bash
# recap.sh - captions-only rebuild: phrase captions -> logo + outro -> true peak (JSWM_V1_BROLL_RAW.mp4 unchanged)
set -e
cd "/c/Users/taldo/Downloads/videos to edit/system/projects/jew-stands-with-muslims"
python -X utf8 tools/phrase-captions-jswm.py jew-stands-with-muslims 2>&1 | tail -80
cd "/c/Users/taldo/Downloads/videos to edit"
python -X utf8 system/scripts/stamp-logo.py system/projects/jew-stands-with-muslims/JSWM_V1_BROLL_CAP.mp4 system/projects/jew-stands-with-muslims/JSWM_V1_REVIEW_LOGO.mp4 --width 170 --y 190
ffmpeg -v error -y -i system/projects/jew-stands-with-muslims/JSWM_V1_REVIEW_LOGO.mp4 -map 0:v -map 0:a -c:v copy -af 'aresample=192000,alimiter=limit=0.79:attack=2:release=60:level=false,aresample=48000' -c:a aac -b:a 192k -ar 48000 -movflags +faststart system/projects/jew-stands-with-muslims/JSWM_V1_REVIEW.mp4 && rm -f system/projects/jew-stands-with-muslims/JSWM_V1_REVIEW_LOGO.mp4
echo done
