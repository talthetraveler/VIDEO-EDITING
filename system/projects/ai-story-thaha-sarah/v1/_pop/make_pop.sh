# Cut-out pop-in (Tal 2026-12-05, from his Arno & Mubin reel): the person, background removed, lands over a darkened
# background of their world with a white flash on the silhouette at frames P, P+3, P+5. No glitch, no shot transition.
#   make_pop.sh <bg src> <bg start> <bg crop> <cutout.mov> <x> <y> <P frames> <out.mp4>
set -e
BG="$1"; BS="$2"; BC="$3"; CUT="$4"; X="$5"; Y="$6"; P="$7"; OUT="$8"
f1=$P; f2=$((P+3)); f3=$((P+5))
ffmpeg -v error -y -ss "$BS" -t 2.2 -i "$BG" -i "$CUT" -filter_complex "\
[0:v]$BC,scale=720:1280,setsar=1,fps=30,eq=brightness=-0.07:saturation=0.85,gblur=sigma=2.5[bg];\
[1:v]fps=30,format=rgba,lut=a='if(lt(val,150),0,val)',split[c][w];\
[w]lutrgb=r='val*0.25+190':g='val*0.25+190':b='val*0.25+195'[wh];\
[bg][c]overlay=$X:$Y:enable='gte(n,$f1)'[a];\
[a][wh]overlay=$X:$Y:enable='eq(n,$f1)+eq(n,$f2)+eq(n,$f3)',format=yuv420p[o]" -map "[o]" -t 2.15 -r 30 -c:v libx264 -crf 14 "$OUT"
