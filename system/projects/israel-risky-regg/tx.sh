#!/bin/bash
# Transcribe every Risky Regg clip with Groq large-v3 (word timings), cached per clip. Source is read-only.
D="A:/COPY 12/israel/VLOG OF HITHCIKING WITH RISKY REGG"
K=$(grep -E '^GROQ_API_KEY=' "C:/Users/taldo/Downloads/videos to edit/system/.env" | cut -d= -f2- | tr -d '"\r')
for f in "$D"/*.MP4 "$D"/*.mp4 "$D"/*.MOV; do
  [ -f "$f" ] || continue
  n=$(basename "$f"); n=${n%.*}
  [ -s "tx/$n.json" ] && continue
  ffmpeg -v error -y -i "$f" -vn -ac 1 -ar 16000 -b:a 32k "tx/$n.mp3" </dev/null || { echo "AUDIO FAIL $n"; continue; }
  for try in 1 2 3; do
    curl -s https://api.groq.com/openai/v1/audio/transcriptions -H "Authorization: Bearer $K" -F file=@"tx/$n.mp3" -F model=whisper-large-v3 -F response_format=verbose_json -F "timestamp_granularities[]=segment" -F "timestamp_granularities[]=word" > "tx/$n.json"
    grep -q '"text"' "tx/$n.json" && break; sleep 20
  done
  grep -q '"text"' "tx/$n.json" && echo "ok $n" || echo "FAIL $n $(head -c 200 tx/$n.json)"
  rm -f "tx/$n.mp3"
done
echo ALLDONE
