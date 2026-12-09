#!/bin/bash
# _pov-auto.sh <slug> <IMG names...> : wait until those converted clips are in <slug>/src, then transcribe (Groq), align
# (WhisperX), cut (make-edit, approach + hook), render (_povbuild.sh) and measure captions (_capgate.sh).
cd "/c/Users/taldo/Downloads/videos to edit/system/projects"; s=$1; shift
for img in "$@"; do until [ -s "$s/src/$img.mp4" ]; do sleep 20; done; done
cd ..; node scripts/transcribe-local.mjs projects/$s/src --slug $s > projects/$s/tr.log 2>&1
ids=$(python -c "
import json;d=json.load(open('projects/_frameio/cache/local-sources.json',encoding='utf-8'))
print(' '.join(k for k,v in d.items() if isinstance(v,dict) and v.get('slug')=='$s'))")
python tools/align-cache.py $ids > projects/$s/align.log 2>&1
cd projects; python $s/make-edit.py > $s/make.log 2>&1; python $s/make-edit.py --hook >> $s/make.log 2>&1
echo "== $s cut: $(grep -E 'beats,|not found|Error|Traceback' $s/make.log | tr '\n' ' ')"
grep -q "not found\|Traceback" $s/make.log && { echo "$s: CUT FAILED - see make.log"; exit 1; }
bash _povbuild.sh $s; bash _capgate.sh $s
