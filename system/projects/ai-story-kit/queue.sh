#!/bin/bash
# Render several prepared projects ONE AT A TIME (memory is tight with agents running), append Tal's outro, check, make a phone copy.
#   bash queue.sh <project dir> [<project dir> ...]     each dir already holds index.html
K="$(cd "$(dirname "$0")" && pwd)"
for d in "$@"; do
  cd "$d" || continue
  echo "== $d"
  node "$K/jscheck.mjs" index.html || { echo "SKIPPED: broken timeline script"; continue; }
  if grep -qE "^MUSIC_(CUES|AUTO) *=" story.py || [ -f sfx/music_lo_flat.wav ]; then PYTHONUTF8=1 python "$K/musicshape.py" > _music.log 2>&1 < /dev/null || { echo "SKIPPED: musicshape failed: $(tail -2 _music.log)"; continue; }; tail -2 _music.log; fi          # music shape from story.py MUSIC_CUES (after engine, before render); no cues = untouched
  for try in 1 2; do
    npx --yes hyperframes@0.8.133 render -q draft -o draft.mp4 > _render.log 2>&1 && [ -s draft.mp4 ] && break
    echo "render failed (try $try): $(grep -m1 -E 'cannot|Error|error' _render.log)"; sleep 20
  done
  [ -s draft.mp4 ] || continue
  bash "$K/append-outro.sh" draft.mp4 final_draft.mp4 && bash "$K/blackcheck.sh" final_draft.mp4
  python "$K/glitchcheck.py" . | tail -12          # stray frames / source cuts (LESSONS 266): look at every flag before sending
  ffmpeg -v error -y -i final_draft.mp4 -vf scale=720:1280 -c:v libx264 -crf 26 -preset fast -c:a aac -b:a 128k small.mp4
  ffmpeg -hide_banner -nostats -i final_draft.mp4 -af ebur128 -f null - 2>&1 | grep -E "I:.*LUFS" | tail -1
  ffprobe -v error -show_entries format=duration -of csv=p=0 final_draft.mp4
done
