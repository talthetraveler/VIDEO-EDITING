# bash chk.sh <project folder> <name> : preview for the phone + sync, mix, words, stills at the same time
V="$1"; N="$2"; T="$(cygpath -m $TEMP)/claude/sa/c_$N"; mkdir -p "$T"; F="$V/${N}_FINAL.mp4"; cd "$V/Edit_Project"; D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$F"); BR=$(python -c "print(min(2200,int(27.0*8192/$D-128)))")
(ffmpeg -v error -y -i "$F" -vf scale=720:-2 -c:v libx264 -preset fast -threads 3 -b:v ${BR}k -maxrate $((BR*5/4))k -bufsize $((BR*2))k -pix_fmt yuv420p -c:a aac -b:a 128k -movflags +faststart "$V/${N}_PREVIEW.mp4"; echo "preview $(stat -c %s "$V/${N}_PREVIEW.mp4") bytes, $D s") &
(python -X utf8 sync.py > "$T/sync.txt" 2>&1; tail -1 "$T/sync.txt"; grep "<<" "$T/sync.txt") &
(python -X utf8 check_final.py "$T" words > "$T/words.txt" 2>&1; grep match "$T/words.txt" | tr '\n' ' ') &
(ffmpeg -v error -y -i "$F" -vf "fps=1/1.5,scale=200:-2,tile=12x9" -frames:v 1 "$T/k.jpg") &
wait
