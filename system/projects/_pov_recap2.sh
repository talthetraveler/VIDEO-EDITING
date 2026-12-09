#!/bin/bash
# 2026-11-27: re-caption the six POV versions with the karaoke timing fix (phrase-captions 7e4cced) WITHOUT re-rendering
# the cut. The specs now point "luts" at the shared table, which would change the build signature and re-render every
# beat (~2 h); this run swaps each clip's per-clip table back in edit.json (what the current renders were built with)
# so build-edit --reuse copies every beat. Finals use the shared table. Each version is gated on its own final audio.
cd "C:/Users/taldo/Downloads/videos to edit/system"
G="C:/Users/taldo/AppData/Local/Temp/claude/1b32f1a5c62b844e/ff88d2ab-8fc7-4eb1-ab2c-0faaee0d8925/scratchpad/gate"
perclip() {  # point edit.json luts at icloud-pov2/luts/IMG_xxxx.cube for every clip id (as the existing beats were built)
  python - "$1" <<'EOF'
import json, os, sys
p = f"projects/{sys.argv[1]}/edit.json"; e = json.load(open(p, encoding="utf-8"))
src = json.load(open("projects/_frameio/cache/local-sources.json", encoding="utf-8"))
for cid in list((e.get("luts") or {})):
    s = src[cid]; name = os.path.splitext(os.path.basename(s["path"] if isinstance(s, dict) else s))[0]
    e["luts"][cid] = f"../icloud-pov2/luts/{name}.cube"
json.dump(e, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
EOF
}
step() {   # step <slug> <perclip|shared> <make args...>
  local slug=$1; local lut=$2; shift 2
  echo "=== $slug: $*"
  PYTHONUTF8=1 python "$@" > projects/$slug/make.log 2>&1 || { echo "  MAKE FAILED"; tail -3 projects/$slug/make.log; return; }
  [ "$lut" = perclip ] && perclip $slug   # perclip = reuse existing beats; shared = the better table (full render)
  node scripts/build-edit.mjs $slug --reuse > projects/$slug/build.log 2>&1 || { echo "  BUILD FAILED"; tail -5 projects/$slug/build.log; return; }
  echo "  beats reused: $(grep -c reused projects/$slug/build.log) of $(python -c "import json;print(len(json.load(open('projects/$slug/edit.json',encoding='utf-8'))['beats']))")"
  PYTHONUTF8=1 python scripts/phrase-captions.py $slug preview > projects/$slug/cap.log 2>&1 || { echo "  CAPTIONS FAILED"; tail -5 projects/$slug/cap.log; return; }
  local b=$(python -c "import json,re,os;c=json.load(open('projects/$slug/edit.json',encoding='utf-8'));print(re.sub(r'_RAW$','',os.path.splitext(c['out'])[0]))")
  python scripts/stamp-logo.py projects/$slug/${b}_preview.mp4 projects/$slug/${b}_review.mp4 --width 170 --y 190 > /dev/null 2>&1 || echo "  stamp failed"
  ffmpeg -v error -y -i projects/$slug/${b}_review.mp4 -vf scale=360:640 -c:v libx264 -crf 30 -preset veryfast -c:a aac -b:a 64k -movflags +faststart projects/$slug/${b}_chat.mp4
  cp projects/$slug/cues.json "$G/${b}_cues.json"
  ffmpeg -v error -y -i projects/$slug/${b}_review.mp4 -vn -ac 1 -ar 16000 "$G/${b}.wav"
  python tools/whisperx-align.py "$G/${b}.wav" --language en --out "$G/${b}.json" > /dev/null 2>&1
  echo "  gate: $(python "$G/cmp.py" "$G/${b}.json" "$G/${b}_cues.json" | head -1)"
  python "$G/cmp.py" "$G/${b}.json" "$G/${b}_cues.json" | sed -n '3,40p' > "$G/${b}_flags.txt"
}
step pov-mubin perclip projects/pov-mubin/make-edit.py hook
step pov-mubin perclip projects/pov-mubin/make-edit.py pops
step pov-arno shared projects/pov-arno/make-edit.py hook
step pov-arno shared projects/pov-arno/make-edit-v2.py
step pov-arno shared projects/pov-arno/make-edit.py approach
echo RECAP DONE
