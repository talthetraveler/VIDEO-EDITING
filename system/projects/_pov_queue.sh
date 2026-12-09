#!/bin/bash
# One render at a time for the POV walk-ups (2026-11-26). Waits for any running pov-mubin build/captions to end, then
# builds each version in turn with --reuse (unchanged beats are copied, only new ones render) and its captioned preview.
cd "C:/Users/taldo/Downloads/videos to edit/system"
busy() { powershell -NoProfile -Command "@(Get-CimInstance Win32_Process -Filter \"Name='node.exe' OR Name='python.exe'\" | Where-Object { \$_.CommandLine -match 'pov-mubin' -and \$_.CommandLine -match 'build-edit|phrase-captions' }).Count" | tr -d '\r'; }
while [ "$(busy)" != "0" ]; do sleep 20; done
step() {   # step <slug> <make-cmd...>
  local slug=$1; shift
  echo "=== $slug: $*"
  PYTHONUTF8=1 "$@" > projects/$slug/make.log 2>&1 || { echo "$slug MAKE FAILED"; tail -3 projects/$slug/make.log; return; }
  node scripts/build-edit.mjs $slug --reuse > projects/$slug/build.log 2>&1 || { echo "$slug BUILD FAILED"; tail -5 projects/$slug/build.log; return; }
  grep -c "reused" projects/$slug/build.log | sed 's/^/  beats reused: /'
  PYTHONUTF8=1 python scripts/phrase-captions.py $slug preview > projects/$slug/cap.log 2>&1 || { echo "$slug CAPTIONS FAILED"; tail -5 projects/$slug/cap.log; return; }
  tail -1 projects/$slug/cap.log | head -c 200; echo
  local out=$(python -c "import json,re,os;c=json.load(open('projects/$slug/edit.json',encoding='utf-8'));print(re.sub(r'_RAW$','',os.path.splitext(c['out'])[0])+'_preview.mp4')")
  echo "  -> projects/$slug/$out"
}
step pov-arno python projects/pov-arno/make-edit.py hook
step pov-arno python projects/pov-arno/make-edit-v2.py
step pov-arno python projects/pov-arno/make-edit.py approach
step pov-mubin python projects/pov-mubin/make-edit.py hook
step pov-black-christian python projects/pov-black-christian/make-edit.py
echo QUEUE DONE
