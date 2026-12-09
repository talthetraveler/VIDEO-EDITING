#!/bin/bash
# _conv-large.sh : icloud-pov2/large/<IMG>.mp4 (Apple 1080p HLG, Dolby Vision 8.4) -> projects/<slug>/src/<IMG>.mp4, SDR BT.709.
# Tone map ONLY (hable), NO colour table: the iphone-hlg-hable-to-apple table was fitted on the ORIGINAL files and turns
# skin red-orange on these copies. Tal picked the hable-only frame on 2026-11-27 ("the middle is the correct one", LESSONS 281).
cd "/c/Users/taldo/Downloads/videos to edit/system/projects"
LUT="C\:/Users/taldo/Downloads/videos to edit/system/assets-luts/iphone-hlg-hable-to-apple.cube"
while read -r slug img; do
  [ -z "$slug" ] && continue
  mkdir -p "$slug/src"; in="icloud-pov2/large/$img.mp4"; out="$slug/src/$img.mp4"
  [ -s "$out" ] && { echo "have $out"; continue; }
  trc=$(ffprobe -v error -select_streams v:0 -show_entries stream=color_transfer -of csv=p=0 "$in" | head -1 | tr -d ", 
")
  tone=""; [ "$trc" = "arib-std-b67" ] || [ "$trc" = "smpte2084" ] && tone="zscale=t=linear:npl=100,format=gbrpf32le,zscale=p=bt709,tonemap=tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,"
  # Apple tags most clips rotation=-90; a clip tagged +90 (phone held the other way) came out UPSIDE DOWN after
  # autorotate here (IMG_1335, 1901 - 2026-11-28), so flip those 180 as well (LESSONS 283).
  rt=$(ffprobe -v error -select_streams v:0 -show_entries stream_side_data=rotation -of csv=p=0 "$in" | tr -d ", 
" | head -c 4)
  flip=""; [ "$rt" = "90" ] && flip="hflip,vflip,"
  ffmpeg -nostdin -v error -y -i "$in" -vf "${flip}scale='if(gt(iw,ih),-2,1080)':'if(gt(iw,ih),1080,-2)':flags=lanczos,${tone}format=yuv420p,setparams=range=tv:colorspace=bt709:color_primaries=bt709:color_trc=bt709" -c:v libx264 -crf 16 -preset medium -color_range tv -c:a aac -b:a 192k -movflags +faststart "$out.tmp.mp4" && mv "$out.tmp.mp4" "$out" && echo "ok $img -> $slug ($trc)" || echo "FAILED $img"
done
