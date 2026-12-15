#!/bin/bash
# Tal 2026-11-23 (his Oasis video): "I like the ending screen on that video. That's the end screen we should want to do."
# Appends his gold SA logo outro after a render.   bash append-outro.sh draft.mp4 out.mp4
# 2026-12-15 (AUDIT-2026-12-15 item 4), two fixes:
#  - JUDDER: the outro comes from make-outro.mjs (30 different frames a second; the old one repeated every 6th frame).
#  - AUDIO DROP-OUT AT THE JOIN (Chiune 70.48, Red Sea 57.48, Save a Child's Heart 72.72, Ladany 71.41): a HyperFrames draft's audio
#    ends ~20 ms before its picture (Chiune: video 70.500, audio 70.480) and concat fills the gap with SILENCE = a hard cut to
#    nothing right at the join. The draft's audio is now padded/trimmed to exactly its picture length and eased out over its
#    last 0.12 s, so the music hands over to the outro's sound instead of snapping off.
set -e
O=$(node "C:/Users/taldo/Downloads/videos to edit/system/scripts/make-outro.mjs")
V=$(ffprobe -v error -select_streams v:0 -show_entries stream=duration -of csv=p=0 "$1")
[ -n "$V" ] || V=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$1")
F=$(python -c "print(f'{max(0.0, $V - 0.12):.3f}')")
X=$(python -c "print(f'{max(0.0, $V - 0.35):.3f}')")          # 2026-12-15: 0.35 s cross-fade into the outro (Tal: the hard cut + white flash read as a glitch)
ffmpeg -v error -y -i "$1" -i "$O" -filter_complex "[0:v]fps=30,scale=1080:1920,setsar=1,format=yuv420p[v0];[1:v]fps=30,scale=1080:1920,setsar=1,format=yuv420p[v1];[0:a]aformat=sample_rates=48000:channel_layouts=stereo,apad,atrim=0:$V,asetpts=PTS-STARTPTS[a0];[1:a]aformat=sample_rates=48000:channel_layouts=stereo[a1];[v0][v1]xfade=transition=fade:duration=0.35:offset=$X[v];[a0][a1]acrossfade=d=0.35:c1=tri:c2=tri[a]" -map "[v]" -map "[a]" -c:v libx264 -crf 18 -preset fast -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart "$2"
