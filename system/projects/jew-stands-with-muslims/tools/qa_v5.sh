#!/bin/bash
cd "/c/Users/taldo/Downloads/videos to edit"
P=system/projects/jew-stands-with-muslims; R=$P/JSWM_V5_FINAL.mp4
echo "== probe"; ffprobe -v error -show_entries stream=codec_name,profile,width,height,pix_fmt,color_range,color_space,bit_rate,r_frame_rate,nb_frames:format=duration,size,bit_rate -of compact $R
echo "== vs V4 frames"; ffprobe -v error -count_frames -select_streams v:0 -show_entries stream=nb_read_frames -of csv=p=0 $P/JSWM_V4_FINAL.mp4; ffprobe -v error -count_frames -select_streams v:0 -show_entries stream=nb_read_frames -of csv=p=0 $R
echo "== blackcheck"; bash system/projects/ai-story-kit/blackcheck.sh $R; echo "rc $?"
echo "== min-shot"; node system/scripts/min-shot.mjs $R 2>&1 | tail -30; echo "rc $?"
echo "== qa-gate"; node system/scripts/qa-gate.mjs $R --slug jew-stands-with-muslims 2>&1 | tail -45; echo "rc $?"
echo "== loudness"; ffmpeg -hide_banner -nostats -i $R -af ebur128=peak=true -f null - 2>&1 | grep -E "I:|Peak:" | tail -2
echo "== words"; PYTHONUTF8=1 python $P/tools/groq.py $R $P/_review/finalwords.json > /dev/null && python -X utf8 $P/tools/wordcheck.py $P/_review/finalwords.json
echo "== strips"; python -X utf8 $P/tools/cutstrips.py $R v5final.json
echo "== chat"; ffmpeg -v error -y -i $R -vf scale=720:1280:flags=lanczos -c:v libx264 -preset medium -crf 25 -maxrate 2.6M -bufsize 5M -c:a aac -b:a 128k -movflags +faststart $P/JSWM_V5_FINAL_chat.mp4; ls -la $P/JSWM_V5_FINAL_chat.mp4
echo "== faces"; python -X utf8 $P/tools/facesheet.py $R $P/v5final.json
echo QADONE
