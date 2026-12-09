#!/bin/bash
# renderq.sh <project v1 dir> [...]: render ALREADY-BUILT stories one at a time (no prep, no engine re-run - several stories fix
# their words.json by hand), then outro, blackcheck, glitchcheck, loudnorm -14 / TP -1.5 / 48 kHz, phone copy, frame sheet and
# the finished-audio read-back. Waits while another hyperframes render is running. Main session, 2026-12-05.
K="$(cd "$(dirname "$0")" && pwd)"
export PYTHONUTF8=1 TEMP=A:/_work/tmp TMP=A:/_work/tmp
set -a; . "$K/../../.env"; set +a
for d in "$@"; do
  while [ "$(tasklist 2>/dev/null | grep -ci chrome-headless)" -gt 0 ]; do sleep 30; done
  cd "$d" || continue
  name=$(basename "$(dirname "$d")" | sed 's/^ai-story-//')
  echo "== $name $(date +%H:%M)"
  node "$K/jscheck.mjs" index.html || { echo "SKIP $name: timeline script"; continue; }
  if grep -qE "^MUSIC_(CUES|AUTO) *=" story.py; then python "$K/musicshape.py" 2>&1 | tail -1; fi
  for try in 1 2; do
    HF_VIDEO_COVERAGE_THRESHOLD=0 npx --yes hyperframes@0.8.133 render -q draft -o draft.mp4 > _render.log 2>&1 && [ -s draft.mp4 ] && break
    echo "render failed ($try): $(grep -m1 -E 'cannot|Error|error|Failed' _render.log)"; sleep 30
  done
  [ -s draft.mp4 ] || continue
  bash "$K/append-outro.sh" draft.mp4 final_draft.mp4 && bash "$K/blackcheck.sh" final_draft.mp4
  python "$K/glitchcheck.py" . 2>/dev/null | tail -4
  ffmpeg -v error -y -i final_draft.mp4 -af "loudnorm=I=-14:TP=-1.5:LRA=11" -ar 48000 -c:v copy -c:a aac -b:a 192k "$name V1.mp4"
  ffmpeg -v error -y -i "$name V1.mp4" -vf scale=720:1280 -c:v libx264 -crf 26 -preset fast -pix_fmt yuv420p -c:a copy "$name V1 (phone).mp4"
  ffmpeg -v error -y -i final_draft.mp4 -vf "fps=2,scale=120:-1,tile=14x10" -frames:v 1 _sheetq.jpg
  ffmpeg -v error -y -i "$name V1.mp4" -vn -ac 1 -ar 16000 _chk.flac && curl -s https://api.groq.com/openai/v1/audio/transcriptions \
    -H "Authorization: Bearer $GROQ_API_KEY" -F file=@_chk.flac -F model=whisper-large-v3-turbo -F response_format=verbose_json -F language=en \
    | python -c "import sys,json; d=json.load(sys.stdin); [print(f\"{s['start']:6.2f} {s['text'].strip()}\") for s in d.get('segments',[])]" > _readback.txt; rm -f _chk.flac
  echo "DONE $name: $(ffprobe -v error -show_entries format=duration -of csv=p=0 "$name V1.mp4") s"
done
