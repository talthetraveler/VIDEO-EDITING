#!/bin/bash
# renderd.sh: the ONE render runner (2026-12-06). Renders, one at a time, every folder appended to _renderqueue.txt
# (one v1 path per line) via renderq2.sh. Exits after 90 minutes with nothing queued. Append with: echo "<path>" >> _renderqueue.txt
K="$(cd "$(dirname "$0")" && pwd)"; Q="$K/_renderqueue.txt"; touch "$Q"; idle=0
while [ $idle -lt 180 ]; do
  d=$(head -1 "$Q" | tr -d '\r')
  if [ -z "$d" ]; then idle=$((idle+1)); sleep 30; continue; fi
  idle=0; tail -n +2 "$Q" > "$Q.tmp" && mv "$Q.tmp" "$Q"
  bash "$K/renderq2.sh" "$d"
done
