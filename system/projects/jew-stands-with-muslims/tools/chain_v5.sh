#!/bin/bash
# chain_final.sh - V5 (Tal notes 2026-12-19): lossless composite -> captions with THE one lossy video encode (x264 slow crf 14, high)
# -> AAC 320k + true-peak limiter (the one lossy audio encode). Same plan as V4 (v5final.json = v4.json + lossless + 4K snaps).
set -e
PJ="/c/Users/taldo/Downloads/videos to edit/system/projects/jew-stands-with-muslims"
cd "$PJ"
python -X utf8 - <<'PY'
import json
P = "C:/Users/taldo/Downloads/videos to edit/system/projects/jew-stands-with-muslims/"
e = json.load(open(P + "edit.json", encoding="utf-8")); e["out"] = "JSWM_V5F_BROLL_RAW.mov"
json.dump(e, open(P + "edit.json", "w", encoding="utf-8"), indent=1, ensure_ascii=False)
PY
echo "== fx"; python -X utf8 tools/v2seg.py v5final.json
echo "== v5comp (lossless)"; python -X utf8 tools/v5comp.py v5final.json
echo "== nocap windows"; python -X utf8 - <<'PY'
import json, os
P = "C:/Users/taldo/Downloads/videos to edit/system/projects/jew-stands-with-muslims/"
v = json.load(open(P + "v5final.json", encoding="utf-8"))
f = P + v["out"]
r = {"source": v["out"], "sourceSize": os.path.getsize(f), "output": v["out"],
     "windows": [{"i": 900 + j, "kind": "v4final", "at": a, "to": b, "nocap": True} for j, (a, b) in enumerate(v["nocap"])],
     "_note": "JSWM V4 FINAL: written by tools/chain_final.sh from v5final.json nocap"}
json.dump(r, open(P + "inserts.resolved.json", "w", encoding="utf-8"), indent=1)
print(len(r["windows"]), "nocap windows")
PY
echo "== phrase-captions (the one video encode)"; JSWM_FINAL=1 python -X utf8 tools/phrase-captions-jswm.py jew-stands-with-muslims 2>&1 | grep -E "cues|loudness|!!"
echo '== AAC 320k + true peak'; ffmpeg -v error -y -i JSWM_V5F_BROLL_CAP.mov -map 0:v -map 0:a -c:v copy -af 'aresample=192000,alimiter=limit=0.79:attack=2:release=60:level=false,aresample=48000' -c:a aac -b:a 320k -ar 48000 -movflags +faststart JSWM_V5_FINAL.mp4
echo done
