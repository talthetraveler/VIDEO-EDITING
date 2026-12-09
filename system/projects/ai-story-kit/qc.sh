#!/bin/bash
# qc.sh <slug>: the post-render checks before a video is sent / uploaded (2026-12-06)
P="/c/Users/taldo/Downloads/videos to edit/system/projects"; K="$P/ai-story-kit"; s="$1"; cd "$P/ai-story-$s/v1" || exit 1
echo "== $s $(ffprobe -v error -show_entries format=duration -of csv=p=0 "$s V1.mp4" | cut -c1-5)s $(ffmpeg -hide_banner -i "$s V1.mp4" -af ebur128 -f null - 2>&1 | grep -E '^\s+I:' | tail -1 | tr -s ' ') phone $(($(stat -c %s "$s V1 (phone).mp4")/1000000))MB"
python "$K/framescan.py" "$s V1 (phone).mp4" timeline.json | sed 's/^/  /'
python "$K/cutscan.py" draft.mp4 timeline.json | sed 's/^/  /'
python -c "
import re
h=open('index.html',encoding='utf-8').read()
c=sorted((float(a),float(a)+float(d)) for a,d in re.findall(r'<div id=\"c\d+\" class=\"clip\" data-start=\"([\d.]+)\" data-duration=\"([\d.]+)\"',h))
print('  caption y:', sorted(set(re.findall(r'class=\"tfl rf[^\"]*\" style=\"top:(\d+)px',h))), '| overlaps:', [round(c[k+1][0],2) for k in range(len(c)-1) if c[k][1]>c[k+1][0]+0.02])"
echo "  overruns: $(grep -c 'WARNING overrun' _eng.log)  joins: $(grep -c 'auto-joined' _eng.log)"
