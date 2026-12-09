#!/bin/bash
# sheet.sh ID [step] [start] -> sheets/ID_NN.jpg (8x6 tiles, 240px)
cd "$(dirname "$0")"; id=$1; st=${2:-2}; ss=${3:-0}
ffmpeg -v error -y -ss $ss -i "clips/$id.mp4" -vf "fps=1/$st,scale=240:-2,drawtext=fontfile=arial.ttf:text='%{eif\:t+$ss\:d}':x=3:y=3:fontsize=20:fontcolor=yellow:box=1:boxcolor=black@0.7,tile=8x6" -q:v 4 "sheets/${id}_%02d.jpg"
ls sheets | grep -c "^$id"
