#!/bin/bash
# 2026-11-27: full-quality FINALS of the three POVs Tal approved for trial reels (via the main session): Arno hook,
# Mubin hook, Black Christian V1. Shared colour table (iphone-hlg-hable-to-apple.cube) from the specs - no per-clip swap.
# build-edit --reuse -> phrase-captions FULL (1080x1920, crf 19) -> stamp-logo (logo + 1 s outro) -> *_FINAL.mp4 -> gates.
cd "C:/Users/taldo/Downloads/videos to edit/system"
G="C:/Users/taldo/AppData/Local/Temp/claude/1b32f1a5c62b844e/ff88d2ab-8fc7-4eb1-ab2c-0faaee0d8925/scratchpad/gate"
fin() {   # fin <slug> <make args...>
  local slug=$1; shift
  echo "=== $slug: $*"
  PYTHONUTF8=1 python "$@" > projects/$slug/make.log 2>&1 || { echo "  MAKE FAILED"; tail -3 projects/$slug/make.log; return; }
  node scripts/build-edit.mjs $slug --reuse > projects/$slug/build-final.log 2>&1 || { echo "  BUILD FAILED"; tail -5 projects/$slug/build-final.log; return; }
  echo "  reused $(grep -c reused projects/$slug/build-final.log), colour $(grep -c 'colour:' projects/$slug/build-final.log)"
  PYTHONUTF8=1 python scripts/phrase-captions.py $slug > projects/$slug/cap-final.log 2>&1 || { echo "  CAPTIONS FAILED"; tail -5 projects/$slug/cap-final.log; return; }
  local b=$(python -c "import json,re,os;c=json.load(open('projects/$slug/edit.json',encoding='utf-8'));print(re.sub(r'_RAW$','',os.path.splitext(c['out'])[0]))")
  python scripts/stamp-logo.py projects/$slug/${b}_CAP.mp4 projects/$slug/${b}_FINAL.mp4 --width 170 --y 190 > /dev/null 2>&1 || { echo "  STAMP FAILED"; return; }
  echo "  FINAL projects/$slug/${b}_FINAL.mp4 $(ffprobe -v error -select_streams v:0 -show_entries stream=width,height,pix_fmt -of csv=p=0 projects/$slug/${b}_FINAL.mp4) $(ffprobe -v error -show_entries format=duration -of csv=p=0 projects/$slug/${b}_FINAL.mp4)s"
  echo "  $(node scripts/min-shot.mjs projects/$slug/${b}_FINAL.mp4 2>&1 | tail -1)"
  echo "  loudness $(ffmpeg -hide_banner -nostats -i projects/$slug/${b}_FINAL.mp4 -af ebur128=peak=true -f null - 2>&1 | grep -E '^\s+I:' | tr -s ' ')"
  cp projects/$slug/cues.json "$G/${b}_F_cues.json"
  ffmpeg -v error -y -i projects/$slug/${b}_FINAL.mp4 -vn -ac 1 -ar 16000 "$G/${b}_F.wav"
  python tools/whisperx-align.py "$G/${b}_F.wav" --language en --out "$G/${b}_F.json" > /dev/null 2>&1
  echo "  gate: $(python "$G/cmp.py" "$G/${b}_F.json" "$G/${b}_F_cues.json" | head -1)"
  python "$G/cmp.py" "$G/${b}_F.json" "$G/${b}_F_cues.json" | sed -n '3,40p' > "$G/${b}_F_flags.txt"
}
fin pov-arno projects/pov-arno/make-edit.py hook
fin pov-mubin projects/pov-mubin/make-edit.py hook
fin pov-black-christian projects/pov-black-christian/make-edit.py
echo FINALS DONE
