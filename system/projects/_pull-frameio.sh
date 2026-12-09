#!/bin/bash
# _pull-frameio.sh : Frame.io original -> projects/<slug>/src/<name>.mp4 (HDR -> SDR + Apple-matched LUT), original deleted
cd "/c/Users/taldo/Downloads/videos to edit/system"
LUT="C\:/Users/taldo/Downloads/videos to edit/system/assets-luts/iphone-hlg-hable-to-apple.cube"
while read -r slug id name; do
  [ -z "$slug" ] && continue
  mkdir -p "projects/$slug/src"; out="projects/$slug/src/${name%.*}.mp4"; [ -s "$out" ] && { echo "have $out"; continue; }
  [ -s "projects/$slug/src/in_$name" ] && tmp="projects/$slug/src/in_$name" && have=1 || have=0
  tmp="projects/$slug/src/in_$name"
  [ $have = 1 ] || node scripts/_frameio-get-original.mjs "$id" "$tmp" > /dev/null 2>&1 || { echo "DOWNLOAD FAILED $name"; continue; }
  trc=$(ffprobe -v error -select_streams v:0 -show_entries stream=color_transfer -of csv=p=0 "$tmp")
  if [ "$trc" = "arib-std-b67" ] || [ "$trc" = "smpte2084" ]; then tone="zscale=t=linear:npl=100,format=gbrpf32le,zscale=p=bt709,tonemap=tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,lut3d=file='$LUT':interp=tetrahedral,"; else tone=""; fi
  ffmpeg -v error -y -i "$tmp" -vf "scale='if(gt(iw,ih),-2,1080)':'if(gt(iw,ih),1080,-2)':flags=lanczos,${tone}format=yuv420p,setparams=range=tv:colorspace=bt709:color_primaries=bt709:color_trc=bt709" -c:v libx264 -crf 16 -preset medium -color_range tv -c:a aac -b:a 192k -movflags +faststart "$out.tmp.mp4" && mv "$out.tmp.mp4" "$out" && rm -f "$tmp" && echo "ok $name ($trc) $(du -m "$out" | cut -f1) MB" || echo "CONVERT FAILED $name"
done
