#!/bin/bash
# qa.sh - every gate on the RENDER (JSWM_V1_REVIEW.mp4)
cd "/c/Users/taldo/Downloads/videos to edit"
P=system/projects/jew-stands-with-muslims; R=$P/JSWM_V1_REVIEW.mp4
echo "== blackcheck"; bash system/projects/ai-story-kit/blackcheck.sh $R; echo "rc $?"
echo "== min-shot"; node system/scripts/min-shot.mjs $R 2>&1 | tail -30; echo "rc $?"
echo "== qa-gate"; node system/scripts/qa-gate.mjs $R --slug jew-stands-with-muslims --expect-logo 2>&1 | tail -45; echo "rc $?"
echo "== loudness"; ffmpeg -hide_banner -nostats -i $R -af ebur128=peak=true -f null - 2>&1 | grep -E "I:|Peak:" | tail -2
echo "== words"; PYTHONUTF8=1 python $P/tools/groq.py $R $P/_review/renderwords.json > /dev/null && python -X utf8 $P/tools/wordcheck.py $P/_review/renderwords.json
echo "== strips"; python -X utf8 $P/tools/cutstrips.py $R
echo "== chat"; ffmpeg -v error -y -i $R -vf scale=720:1280 -c:v libx264 -preset medium -crf 27 -maxrate 2.2M -bufsize 4M -c:a aac -b:a 128k -movflags +faststart $P/JSWM_V1_REVIEW_chat.mp4; ls -la $P/JSWM_V1_REVIEW_chat.mp4
echo QADONE
