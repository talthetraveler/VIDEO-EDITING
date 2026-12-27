#!/bin/bash
# joins the three picture parts + sound. bash join.sh  -> ../Muslim_From_Jaffa_V4_FINAL.mp4 + low-res preview
cd "$(dirname "$0")"; printf "file 'build/seg_0000.mp4'\nfile 'build/seg_0830.mp4'\nfile 'build/seg_1660.mp4'\n" > seg.txt
ffmpeg -v error -y -f concat -safe 0 -i seg.txt -i build/mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -shortest -movflags +faststart ../Muslim_From_Jaffa_V4_REVIEW.mp4
ffmpeg -v error -y -i ../Muslim_From_Jaffa_V4_REVIEW.mp4 -vf scale=720:1280:flags=lanczos -c:v libx264 -preset medium -crf 24 -maxrate 2400k -bufsize 4800k -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart ../Muslim_From_Jaffa_V4_preview.mp4
ls -la ../*.mp4; ffprobe -v error -show_entries stream=codec_type,duration,nb_frames,color_range -of csv=p=0 ../Muslim_From_Jaffa_V4_REVIEW.mp4
