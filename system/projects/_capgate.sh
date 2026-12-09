#!/bin/bash
# _capgate.sh <slug> : measure every karaoke word of the HOOK review against the FINAL audio (WhisperX on the render)
S="C:/Users/taldo/AppData/Local/Temp/claude/1b32f1a5c62b844e/d805ccf2-05d2-4875-8beb-cf55318cf9c8/scratchpad"
cd "/c/Users/taldo/Downloads/videos to edit/system"; s=$1; f=$(ls -t projects/$s/*HOOK_REVIEW*.mp4 2>/dev/null | head -1); [ -z "$f" ] && f=$(ls -t projects/$s/*_REVIEW*.mp4 | head -1)
ffmpeg -v error -y -i "$f" -vn -ac 1 -ar 16000 $S/${s}_g.wav
python tools/whisperx-align.py $S/${s}_g.wav --language en --out $S/${s}_g.json > /dev/null 2>&1
echo "== $s"; python $S/cmp.py $S/${s}_g.json projects/$s/cues.json | head -3
