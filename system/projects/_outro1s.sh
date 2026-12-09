#!/bin/bash
# Tal 2026-11-26 "new rule, the ending screens should only be one second": re-join the 1 s outro onto every reviewed video, replace on Frame.io.
P="C:/Users/taldo/Downloads/videos to edit/system/projects"; SYS="C:/Users/taldo/Downloads/videos to edit/system"; F="SHOT IN ISRAEL/FINAL VIDEOS/FOR MONTANA TO REVIEW"
dur(){ ffprobe -v error -show_entries format=duration -of csv=p=0 "$1"; }
# ffmpeg/node inside the loop read stdin and ATE rows of the list (2026-11-26): the list comes in on fd 3
while IFS=$'	' read -r d n id <&3; do
  cd "$P/$d" || { echo "FAIL $d no dir"; continue; }
  python -c "import sys;sys.exit(0 if abs($(dur final_draft.mp4)-$(dur draft.mp4)-1.0)<0.08 else 1)" && { echo "SKIP $d already 1 s"; continue; }
  bash "$P/ai-story-kit/append-outro.sh" draft.mp4 final_1s.mp4 || { echo "FAIL $d outro"; continue; }
  a=$(dur draft.mp4); b=$(dur final_1s.mp4)
  ok=$(python -c "print(abs($b-$a-1.0)<0.08)")
  [ "$ok" = "True" ] || { echo "FAIL $d length draft=$a final=$b"; continue; }
  bash "$P/ai-story-kit/blackcheck.sh" final_1s.mp4 | grep -q "no black" || { echo "FAIL $d blackcheck"; continue; }
  mv -f final_1s.mp4 final_draft.mp4
  cd "$SYS"
  url=$(node scripts/frameio-deliver.mjs "projects/$d/final_draft.mp4" --name "$n" --folder "$F" --allow-any-folder 2>&1 | grep -o "view/[0-9a-f-]*" | cut -d/ -f2)
  [ -n "$url" ] || { echo "FAIL $d upload"; continue; }
  fs=$(node scripts/_frameio-file-info.mjs $url 2>/dev/null | grep -o "size [0-9]*" | awk '{print $2}'); ls_=$(stat -c %s "projects/$d/final_draft.mp4")
  [ "$fs" = "$ls_" ] || { echo "FAIL $d verify $fs vs $ls_ (new $url, old $id kept)"; continue; }
  node scripts/_frameio-delete-one.mjs $id --yes --expect "$n" >/dev/null 2>&1 && echo "OK $d $a+1s new=$url" || echo "FAIL $d delete old $id (new $url is up)"
done 3< <(sed -n "${1:-1},${2:-999}p" "$P/_outro1s.tsv")
