#!/bin/bash
set -e
cd "/c/Users/taldo/Downloads/videos to edit/system/projects/jew-stands-with-muslims"
echo "== phrase-captions (the one video encode)"; JSWM_FINAL=1 python -X utf8 tools/phrase-captions-jswm.py jew-stands-with-muslims 2>&1 | grep -E "cues|loudness|!!"
echo '== AAC 320k + true peak'; ffmpeg -v error -y -i JSWM_V4F_BROLL_CAP.mov -map 0:v -map 0:a -c:v copy -af 'aresample=192000,alimiter=limit=0.79:attack=2:release=60:level=false,aresample=48000' -c:a aac -b:a 320k -ar 48000 -movflags +faststart JSWM_V4_FINAL.mp4
echo done
