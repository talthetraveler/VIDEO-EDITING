# sheet.sh in.mp4 out.jpg "f1+f2+..." cols [width]  -> tile of the chosen frame numbers (in order)
IN="$1"; OUT="$2"; FR="$3"; C="${4:-5}"; WD="${5:-360}"
SEL=$(echo "$FR" | tr '+' '\n' | sed 's/.*/eq(n\,&)/' | paste -sd+ )
N=$(echo "$FR" | tr '+' '\n' | wc -l); R=$(( (N + C - 1) / C ))
ffmpeg -v error -y -i "$IN" -vf "select='$SEL',scale=$WD:-2,tile=${C}x${R}:padding=4:color=yellow" -fps_mode vfr -frames:v 1 "$OUT"
