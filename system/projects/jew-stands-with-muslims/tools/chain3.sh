#!/bin/bash
# chain2.sh - v3.json -> JSWM_V3_REVIEW.mp4 : v5comp -> nocap windows -> phrase captions (y 0.73) -> true peak. NO SA logo, NO outro (Tal).
set -e
PJ="/c/Users/taldo/Downloads/videos to edit/system/projects/jew-stands-with-muslims"
cd "$PJ"
echo "== v5comp"; python -X utf8 tools/v5comp.py v3.json
echo "== nocap windows"; python -X utf8 - <<'PY'
import json, os
P = "C:/Users/taldo/Downloads/videos to edit/system/projects/jew-stands-with-muslims/"
v = json.load(open(P + "v3.json", encoding="utf-8"))
f = P + v["out"]
r = {"source": v["out"], "sourceSize": os.path.getsize(f), "output": v["out"],
     "windows": [{"i": 900 + j, "kind": "v2", "at": a, "to": b, "nocap": True} for j, (a, b) in enumerate(v["nocap"])],
     "_note": "JSWM V3: written by tools/chain3.sh from v3.json nocap"}
json.dump(r, open(P + "inserts.resolved.json", "w", encoding="utf-8"), indent=1)
print(len(r["windows"]), "nocap windows")
PY
echo "== phrase-captions"; python -X utf8 tools/phrase-captions-jswm.py jew-stands-with-muslims 2>&1 | tail -80
echo '== true-peak'; ffmpeg -v error -y -i JSWM_V3_BROLL_CAP.mp4 -map 0:v -map 0:a -c:v copy -af 'aresample=192000,alimiter=limit=0.79:attack=2:release=60:level=false,aresample=48000' -c:a aac -b:a 192k -ar 48000 -movflags +faststart JSWM_V3_REVIEW.mp4
echo done
