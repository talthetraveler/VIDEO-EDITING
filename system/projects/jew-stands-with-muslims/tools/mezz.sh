#!/bin/bash
# THE ONLY PLACE THE LOOK LIVES. The HLG source is tone-mapped ONCE into JSWM_SDR_MEZZ.mov (1080x1920, bt709 tv, CRF 16);
# everything else (A-roll, punch-ins, stills) is cut from the mezzanine. To change the look: edit tools/look.txt, re-run
# this, then tools/aroll.py and the chain - the cut does not change.
# Current look = option B (coordinator / Tal 2026-12-13): mobius npl=203 + white walls (rr 0.90, bb 1.14) + contrast 1.08.
# Rejected: the Apple table (LESSONS 281, skin magenta-red here), plain hable npl=100, plain mobius (too warm/beige).
cd "/c/Users/taldo/Downloads/videos to edit/system/projects/jew-stands-with-muslims"
LOOK=$(tr -d '\r\n' < tools/look.txt)
ffmpeg -v error -y -i IMG_2872.MOV -map 0:v:0 -map 0:a:0 -vf "$LOOK,scale=1080:1920:flags=lanczos,format=yuv420p,setparams=range=tv:colorspace=bt709:color_primaries=bt709:color_trc=bt709" -c:v libx264 -preset medium -crf 16 -pix_fmt yuv420p -color_range tv -colorspace bt709 -color_primaries bt709 -color_trc bt709 -r 30 -c:a pcm_s16le -ar 48000 JSWM_SDR_MEZZ.tmp.mov && mv JSWM_SDR_MEZZ.tmp.mov JSWM_SDR_MEZZ.mov
