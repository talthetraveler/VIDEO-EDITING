#!/bin/bash
# _unlut.sh : undo iphone-hlg-hable-to-apple.cube on the 23 clips converted from Apple's 1080p copies with it by mistake
# (LESSONS 281). Tested on IMG_1808: 2-3/255 mean from the plain hable conversion Tal picked (was 25-27 with the table).
cd "/c/Users/taldo/Downloads/videos to edit/system/projects"
INV="C\:/Users/taldo/Downloads/videos to edit/system/assets-luts/iphone-hlg-hable-to-apple.INVERSE.cube"
for f in pov-muslim-2112/src/IMG_211{0,1,2}.mp4 pov-kenya/src/IMG_180{5,6}.mp4 pov-lebanese/src/IMG_20{72,73,74,76,77}.mp4 \
         pov-yemen/src/IMG_03{01,04,05,07,08,11,17}.mp4 pov-ohio/src/IMG_0426.mp4 pov-germany/src/IMG_134{4,5,6,7}.mp4 pov-ct/src/IMG_0967.mp4; do
  [ -f "$f.unlut" ] && { echo "done already $f"; continue; }
  ffmpeg -v error -y -i "$f" -map 0 -vf "lut3d=file='$INV':interp=tetrahedral,format=yuv420p,setparams=range=tv:colorspace=bt709:color_primaries=bt709:color_trc=bt709" \
    -c:v libx264 -crf 16 -preset medium -color_range tv -c:a copy -movflags +faststart "$f.tmp.mp4" && mv "$f.tmp.mp4" "$f" && touch "$f.unlut" && echo "ok $f" || echo "FAILED $f"
done
