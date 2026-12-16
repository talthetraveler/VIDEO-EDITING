#!/bin/bash
# podcast render lane: waits for no other hyperframes render, renders standard quality, outro, blackcheck, loudnorm -> "<slug> <ver>.mp4"
HFBIN=/c/Users/taldo/AppData/Local/npm-cache/_npx/8b1d39f893cfde56/node_modules/hyperframes/bin/hyperframes.mjs
K="C:/Users/taldo/Downloads/videos to edit/system/projects/ai-story-kit"
export PYTHONUTF8=1 TEMP=C:/Users/taldo/AppData/Local/Temp/hfq TMP=C:/Users/taldo/AppData/Local/Temp/hfq
for d in "$@"; do
  sleep $((RANDOM % 20)); while [ "$(tasklist 2>/dev/null | grep -ci chrome-headless)" -gt 0 ]; do sleep 30; done
  cd "$d" || continue; name="$(basename "$(dirname "$d")") $(basename "$d")"
  rm -f draft.mp4
  for try in 1 2; do HF_VIDEO_COVERAGE_THRESHOLD=0 PRODUCER_PAGE_NAVIGATION_TIMEOUT_MS=300000 PRODUCER_PUPPETEER_PROTOCOL_TIMEOUT_MS=600000 timeout 3600 node "$HFBIN" render -q standard -o draft.mp4 > _render.log 2>&1 && [ -s draft.mp4 ] && break; sleep 30; done
  [ -s draft.mp4 ] || { echo "PODFAIL $name render"; continue; }
  bash "$K/append-outro.sh" draft.mp4 final_draft.mp4 || { echo "PODFAIL $name outro"; continue; }
  bash "$K/blackcheck.sh" final_draft.mp4 > _blackcheck.log 2>&1 || echo "PODWARN $name blackcheck: $(head -2 _blackcheck.log | tr '\n' ' ')"
  ffmpeg -v error -y -i final_draft.mp4 -af "loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000,alimiter=limit=0.75:attack=2:release=40:level=false" -ar 48000 -c:v copy -c:a aac -b:a 192k "$name.mp4"
  ffmpeg -v error -y -i final_draft.mp4 -vf "fps=2,scale=120:-1,tile=14x10" -frames:v 1 _sheetq.jpg
  echo "PODDONE $name $(ffprobe -v error -show_entries format=duration -of csv=p=0 "$name.mp4")s"
done
