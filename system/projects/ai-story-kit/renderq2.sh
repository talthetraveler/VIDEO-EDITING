#!/bin/bash
# renderq2.sh <project v1 dir> [...]: render ALREADY-BUILT stories one at a time (no prep, no engine re-run - several stories fix
# their words.json by hand), then outro, blackcheck, glitchcheck, loudnorm -14 / TP -1.5 / 48 kHz, phone copy, frame sheet and
# the finished-audio read-back. Waits while another hyperframes render is running. Main session, 2026-12-05.
# renderq2.sh (2026-12-15, ENGINE-FIX-2026-12-15.md): (1) renders ONLY a folder whose index.html was written by engine.py
# and passed its GLITCH GATE (timeline.json "gate" stamp, with story.py and index.html unchanged since); (2) the outro is
# append-outro.sh (no judder, no audio drop at the join); (3) blackcheck.sh also fails a NEAR-black stretch >= 0.5 s.
# A failed check still stops the video: no "<name> V1.mp4" is made (the 2026-12-06 runner shipped Hedy past a failed blackcheck).
# 2026-12-16: a queue line "POD:<podcast clip dir>" renders a podcast clip through the podcast lane instead (one render runner for both)
if [[ "$1" == POD:* ]]; then exec bash "$(cd "$(dirname "$0")" && pwd)/podlane.sh" "${1#POD:}"; fi
HFBIN=/c/Users/taldo/AppData/Local/npm-cache/_npx/8b1d39f893cfde56/node_modules/hyperframes/bin/hyperframes.mjs   # 0.8.133 DIRECT: npx render hung 3x with an empty log (2026-12-05/06; npx cache lock when another npx runs)
K="$(cd "$(dirname "$0")" && pwd)"
export PYTHONUTF8=1 TEMP=C:/Users/taldo/AppData/Local/Temp/hfq TMP=C:/Users/taldo/AppData/Local/Temp/hfq
set -a; . "$K/../../.env"; set +a
for d in "$@"; do
  while [ "$(tasklist 2>/dev/null | grep -ci chrome-headless)" -gt 0 ]; do sleep 30; done
  cd "$d" || continue
  name=$(basename "$(dirname "$d")" | sed 's/^ai-story-//')
  VER=$(basename "$d" | sed -n 's/^v\([0-9][0-9]*\)$/V\1/p'); VER=${VER:-V1}          # 2026-12-15b: the version folder names the file (.../v3 -> "<slug> V3.mp4"); not a vN folder -> V1
  echo "== $name $(date +%H:%M)"
  python -c "
import json,hashlib,sys
g=json.load(open('timeline.json',encoding='utf-8')).get('gate') or {}
ok=g.get('version','').startswith('2026-12-15') and g.get('story_sha1')==hashlib.sha1(open('story.py','rb').read()).hexdigest() and g.get('index_sha1')==hashlib.sha1(open('index.html','rb').read()).hexdigest()
sys.exit(0 if ok else 1)" || { echo "SKIP $name: index.html was not built (or was changed after) engine.py's GLITCH GATE - run engine.py first"; echo "$(date '+%F %T') SKIPPED $d: no glitch-gate stamp" >> "$K/_renderfailed.log"; continue; }
  node "$K/jscheck.mjs" index.html || { echo "SKIP $name: timeline script"; continue; }
  python "$K/edgecheck.py" index.html > _edgecheck.log || { echo "SKIP $name: a photo slide uncovers the frame edge ($(tail -1 _edgecheck.log)) - re-run engine.py"; echo "$(date '+%F %T') SKIPPED $d: edgecheck" >> "$K/_renderfailed.log"; continue; }          # 2026-12-16
  # HyperFrames' own gate (Tal 2026-12-06 "you should be using hyperframes to do this"): lint + runtime + layout + WCAG contrast.
  timeout 900 node "$HFBIN" check . --samples 24 --timeout 120000 --json > _hfcheck.json 2>/dev/null
  python -c "import json,sys;from collections import Counter;d=json.load(open('_hfcheck.json',encoding='utf-8'));e=[(k,f.get('code'),round(f.get('time') or 0,2),(f.get('message') or '')[:110]) for k in ('lint','runtime','layout','contrast') for f in d.get(k,{}).get('findings',[]) if f.get('severity')=='error'];print('hf check:',('browser SKIPPED, ' if d.get('browserSkipped') else '')+str(len(e))+' errors');[print('  ',*x) for x in e[:12]];sys.exit(1 if any(x[0]=='lint' for x in e) else 0)" || { echo "SKIP $name: hyperframes lint error"; continue; }
  if grep -qE "^MUSIC_(CUES|AUTO) *=" story.py; then python "$K/musicshape.py" 2>&1 | tail -1; fi
  # quality standard, not draft: draft = ultrafast CRF 28 + JPEG-80 frames, then a 2nd encode for the phone (glitch suspect 2026-12-06)
  rm -f draft.mp4          # a failed render must never fall back to an old draft (hanukkah 2026-12-06)
  # 2026-12-07 Malala V2: both tries died at frame 3403/4002 "Runtime.callFunctionOn timed out" (calibration set protocolTimeout 30 s) while 5 builders loaded the CPU -> 10 min CDP timeout, 60 min cap
  for try in 1 2; do
    HF_VIDEO_COVERAGE_THRESHOLD=0 PRODUCER_PAGE_NAVIGATION_TIMEOUT_MS=300000 PRODUCER_PUPPETEER_PROTOCOL_TIMEOUT_MS=600000 timeout 3600 node "$HFBIN" render -q standard -o draft.mp4 > _render.log 2>&1 && [ -s draft.mp4 ] && break
    echo "render failed ($try): $(grep -m1 -E 'cannot|Error|error|Failed' _render.log)"; sleep 30
  done
  [ -s draft.mp4 ] || continue
  bash "$K/append-outro.sh" draft.mp4 final_draft.mp4 || { echo "FAILED $name: append-outro"; echo "$(date '+%F %T') FAILED $d: append-outro" >> "$K/_renderfailed.log"; continue; }
  # 2026-12-09 (QA gate): blackcheck and glitchcheck GATE the render. Before this they were advisory (`&&` into nothing,
  # `| tail -4`), so a black or glitching render came out as "<name> V1.mp4" looking finished. Now a failure is named
  # "<name> V1 FAILED-QA.mp4", written to _QA-FAILED.txt and $K/_renderfailed.log, and gets no phone copy or read-back.
  qafail=""
  bash "$K/blackcheck.sh" final_draft.mp4 > _blackcheck.log 2>&1 || qafail="blackcheck: $(head -3 _blackcheck.log | tr '\n' ' ')"
  PYTHONPATH="$PWD" python "$K/glitchcheck.py" . > _glitchcheck.log 2>&1; gc=$?; tail -4 _glitchcheck.log          # 2026-12-15: PYTHONPATH so a story.py that imports a helper in its own folder (_retime) loads
  if [ $gc -ne 0 ]; then
    if grep -q "^glitchcheck:" _glitchcheck.log; then qafail="$qafail glitchcheck: $(grep -c 'GLITCH?' _glitchcheck.log) cut(s) not in the plan"
    else echo "  glitchcheck could not run (exit $gc) - UNCHECKED, see _glitchcheck.log; qa-gate.mjs re-runs it before any upload"; fi
  fi
  if [ -n "$qafail" ]; then
    ffmpeg -v error -y -i final_draft.mp4 -af "loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000,alimiter=limit=0.75:attack=2:release=40:level=false" -ar 48000 -c:v copy -c:a aac -b:a 192k "$name $VER FAILED-QA.mp4"
    ffmpeg -v error -y -i final_draft.mp4 -vf "fps=2,scale=120:-1,tile=14x10" -frames:v 1 _sheetq.jpg
    echo "$(date '+%F %T') $qafail" > _QA-FAILED.txt
    echo "$(date '+%F %T') FAILED $d: $qafail" >> "$K/_renderfailed.log"
    echo "FAILED QA $name: $qafail  ->  \"$name $VER FAILED-QA.mp4\" (not a finished $VER; fix and re-queue)"
    continue
  fi
  rm -f _QA-FAILED.txt
  ffmpeg -v error -y -i final_draft.mp4 -af "loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000,alimiter=limit=0.75:attack=2:release=40:level=false" -ar 48000 -c:v copy -c:a aac -b:a 192k "$name $VER.mp4"
  ffmpeg -v error -y -i "$name $VER.mp4" -vf scale=720:1280:flags=lanczos -c:v libx264 -crf 19 -maxrate 4M -bufsize 8M -preset slow -pix_fmt yuv420p -c:a copy "$name $VER (phone).mp4"
  ffmpeg -v error -y -i final_draft.mp4 -vf "fps=2,scale=120:-1,tile=14x10" -frames:v 1 _sheetq.jpg
  ffmpeg -v error -y -i "$name $VER.mp4" -vn -ac 1 -ar 16000 _chk.flac && curl -s https://api.groq.com/openai/v1/audio/transcriptions \
    -H "Authorization: Bearer $GROQ_API_KEY" -F file=@_chk.flac -F model=whisper-large-v3-turbo -F response_format=verbose_json -F language=en \
    | python -c "import sys,json; d=json.load(sys.stdin); [print(f\"{s['start']:6.2f} {s['text'].strip()}\") for s in d.get('segments',[])]" > _readback.txt; rm -f _chk.flac
  echo "DONE $name: $(ffprobe -v error -show_entries format=duration -of csv=p=0 "$name $VER.mp4") s"
done
