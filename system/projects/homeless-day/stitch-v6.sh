#!/bin/bash
# stitch-v6.sh <beats_dir> <out.mp4> [preview]  - beats + selfie + black fades + captions + audio mix
set -e
cd "/c/Users/taldo/Downloads/videos to edit/system"
P=projects/homeless-day; R=$P/_review; ROOT="C:/Users/taldo/Downloads/videos to edit/system"; BD="$1"; OUT="$2"
mkdir -p $R/fade
fade() { # fade <n> <in|out>
  d=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$BD/$1.mp4")
  if [ "$2" = out ]; then st=$(python -c "print(round($d-0.5,3))"); vf="fade=t=out:st=$st:d=0.5"; af="afade=t=out:st=$st:d=0.5"; else vf="fade=t=in:st=0:d=0.5"; af="afade=t=in:st=0:d=0.5"; fi
  ffmpeg -v error -y -i "$BD/$1.mp4" -vf "$vf" -af "$af" -c:v libx264 -preset veryfast -crf 14 -pix_fmt yuv420p -c:a aac -b:a 192k -ar 48000 -ac 2 "$R/fade/$1.mp4"
}
fade 07 out; fade 08 in; fade 09 out; fade 10 in
N=$(ls "$BD"/*.mp4 | wc -l)
{ for i in $(seq -w 1 $N); do
    case $i in 07|08|09|10) echo "file '$ROOT/$R/fade/$i.mp4'";; *) echo "file '$ROOT/$BD/$i.mp4'";; esac
    [ "$i" = "02" ] && echo "file '$ROOT/$P/selfie-beat.mp4'"
  done; } > $P/concat-v6.txt
PYTHONUTF8=1 python $P/make-cues.py "$BD" > $R/cues.txt
ffmpeg -v error -y -f concat -safe 0 -i $P/concat-v6.txt -vn -ac 2 -ar 48000 $R/speech6.wav
python - <<'PY'
import numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt
sr=48000; T0=9.7667; CL=3.1667; D=sf.info("projects/homeless-day/_review/speech6.wav").duration
out=np.zeros((int(D*sr)+sr,2)); rng=np.random.default_rng(7)
def whoosh(dur,peak_at,f0,f1,gain):
    n=int(dur*sr); t=np.arange(n)/sr; x=rng.standard_normal(n); y=np.zeros(n)
    for k in range(8):
        a,b=k*n//8,(k+1)*n//8; fc=f0*(f1/f0)**((k+0.5)/8)
        y[a:b]=sosfilt(butter(2,[fc*0.6,min(fc*1.7,sr/2-100)],btype="band",fs=sr,output="sos"),x)[a:b]
    y=y*np.exp(-0.5*((t/dur-peak_at)/0.2)**2); y/=np.abs(y).max()+1e-9
    pan=np.linspace(0.3,0.7,n); return np.stack([y*(1-pan),y*pan],1)*gain*2
def put(x,at): i=int(at*sr); out[i:i+len(x)]+=x
put(whoosh(0.42,0.72,500,5000,0.10),T0-0.30); put(whoosh(0.40,0.75,700,6000,0.10),T0+CL-0.30)
sf.write("projects/homeless-day/_review/sfx6.wav",out[:int(D*sr)],sr)
PY
FC="[0:a][1:a]amix=inputs=2:duration=first:dropout_transition=0:normalize=0,alimiter=limit=0.89:attack=3:release=60"
J=$(ffmpeg -hide_banner -nostats -y -i $R/speech6.wav -i $R/sfx6.wav -filter_complex "$FC,loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json" -f null - 2>&1 | sed -n '/^{/,/^}/p'); g(){ echo "$J" | grep "$1" | grep -o '[-0-9.]*' | head -1; }
ffmpeg -v error -y -i $R/speech6.wav -i $R/sfx6.wav -filter_complex "$FC,loudnorm=I=-14:TP=-1.5:LRA=11:measured_I=$(g input_i):measured_TP=$(g input_tp):measured_LRA=$(g input_lra):measured_thresh=$(g input_thresh):offset=$(g target_offset):linear=true" -ar 48000 $R/mix6.wav
INS=$(python - <<'PY'
import json
c=json.load(open("projects/homeless-day/cues-v6.json",encoding="utf-8"))["cues"]
print(" ".join('-i "%s"'%x["file"] for x in c))
PY
)
LAST=$(cat $R/overlay.last); NA=$(python -c "import json;print(len(json.load(open('projects/homeless-day/cues-v6.json',encoding='utf-8'))['cues'])+1)")
if [ "$3" = preview ]; then TAIL=";${LAST}scale=540:960[vo]"; ENC="-c:v libx264 -preset veryfast -crf 26"; else TAIL=";${LAST}null[vo]"; ENC="-c:v libx264 -preset medium -crf 19 -color_range tv -colorspace bt709"; fi
{ cat $R/overlay.ffscript; echo "$TAIL"; } > $R/overlay.full
eval ffmpeg -v error -y -f concat -safe 0 -i $P/concat-v6.txt $INS -i $R/mix6.wav -/filter_complex $R/overlay.full -map "[vo]" -map $NA:a $ENC -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart -shortest "\"$OUT\""
echo "stitched $OUT"
