#!/bin/bash
# bash one.sh <key> : letters + picture + sound -> <project>/<NAME>_REVIEW.mp4 (1080p) + <NAME>_preview.mp4 (under 28 MB, for the phone)
cd "$(dirname "$0")"; K=$1; N=$(python -X utf8 -c "from specs import S; print(S['$K']['new'])"); P="../../$N"; t=$SECONDS
python -X utf8 letters.py $K && python -X utf8 film.py $K 2>/dev/null || { echo "$K PICTURE FAILED"; exit 1; }
python -X utf8 sound.py $K 2>&1 | grep -v WARN || exit 1
[ -f "$P/build/mix.wav" ] || { echo "$K NO SOUND"; exit 1; }
ffmpeg -v error -y -i "$P/build/pic.mp4" -i "$P/build/mix.wav" -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -shortest -movflags +faststart "$P/${N}_REVIEW.mp4"
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$P/${N}_REVIEW.mp4"); R=$(python -c "print(int(min(2300,26.5*8192/$D-150)))")
ffmpeg -v error -y -i "$P/${N}_REVIEW.mp4" -vf scale=720:1280:flags=lanczos -c:v libx264 -preset medium -crf 23 -maxrate ${R}k -bufsize $((R*2))k -threads 4 -pix_fmt yuv420p -c:a aac -b:a 128k -movflags +faststart "$P/${N}_preview.mp4"
rm -f "$P/build/raw.wav"; echo "$K READY ${D}s $(du -m "$P/${N}_preview.mp4" | cut -f1)MB in $((SECONDS-t))s"
