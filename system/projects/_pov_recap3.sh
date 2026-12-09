#!/bin/bash
# Runs after _pov_recap2.sh finishes Mubin: stops recap2 before its long Arno renders, does Antonio (4 stretches re-timed
# with fix-words.py, caption-only + the re-timed beats), then the three Arno versions. Only processes of these scripts
# / pov-arno are stopped - never another session's builds.
cd "C:/Users/taldo/Downloads/videos to edit/system"
T="C:/Users/taldo/AppData/Local/Temp/claude/1b32f1a5c62b844e/ff88d2ab-8fc7-4eb1-ab2c-0faaee0d8925/tasks/bfnzf0hlo.output"
until grep -q "=== pov-arno" "$T" || grep -q "RECAP DONE" "$T"; do sleep 10; done
powershell -NoProfile -Command "Get-CimInstance Win32_Process | Where-Object { \$_.CommandLine -match '_pov_recap2|build-edit.mjs pov-arno|pov-arno\\\\tmp_' } | ForEach-Object { Stop-Process -Id \$_.ProcessId -Force -ErrorAction SilentlyContinue; 'stopped ' + \$_.ProcessId }"
sleep 3
rm -rf projects/pov-arno/beats_* projects/pov-arno/tmp_*        # only the aborted run's own folders (Arno has no reusable beats)
sed -n '/^G=/,/^}$/p;/^step() {/,/^}$/p' projects/_pov_recap2.sh > /tmp/_pov_fns_$$.sh
sed -n '/^perclip() {/,/^}$/p' projects/_pov_recap2.sh >> /tmp/_pov_fns_$$.sh
source /tmp/_pov_fns_$$.sh
step pov-black-christian perclip projects/pov-black-christian/make-edit.py
step pov-arno shared projects/pov-arno/make-edit.py hook
step pov-arno shared projects/pov-arno/make-edit-v2.py
step pov-arno shared projects/pov-arno/make-edit.py approach
echo RECAP3 DONE
