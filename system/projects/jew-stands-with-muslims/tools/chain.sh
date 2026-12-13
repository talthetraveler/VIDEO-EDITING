#!/bin/bash
# chain.sh - v1.json -> JSWM_V1_REVIEW.mp4 : v5comp (B-roll, overlays, SFX, music) -> nocap windows -> phrase captions -> logo + 1 s gold outro -> true peak
set -e
PJ="/c/Users/taldo/Downloads/videos to edit/system/projects/jew-stands-with-muslims"
cd "$PJ"
echo "== v5comp"; python -X utf8 tools/v5comp.py v1.json
echo "== nocap windows"; python -X utf8 - <<'PY'
import json, os
P = "C:/Users/taldo/Downloads/videos to edit/system/projects/jew-stands-with-muslims/"
v = json.load(open(P + "v1.json", encoding="utf-8"))
f = P + v["out"]
r = {"source": v["out"], "sourceSize": os.path.getsize(f), "output": v["out"],
     "windows": [{"i": 900 + j, "kind": "v1", "at": a, "to": b, "nocap": True} for j, (a, b) in enumerate(v["nocap"])],
     "_note": "JSWM V1: written by tools/chain.sh from v1.json nocap (hook text, red boxes)"}
json.dump(r, open(P + "inserts.resolved.json", "w", encoding="utf-8"), indent=1)
print(len(r["windows"]), "nocap windows")
PY
echo "== phrase-captions"; python -X utf8 tools/phrase-captions-jswm.py jew-stands-with-muslims 2>&1 | tail -80
cd "/c/Users/taldo/Downloads/videos to edit"
echo "== stamp-logo"; python -X utf8 system/scripts/stamp-logo.py system/projects/jew-stands-with-muslims/JSWM_V1_BROLL_CAP.mp4 system/projects/jew-stands-with-muslims/JSWM_V1_REVIEW_LOGO.mp4 --width 170 --y 190
echo '== true-peak'; ffmpeg -v error -y -i system/projects/jew-stands-with-muslims/JSWM_V1_REVIEW_LOGO.mp4 -map 0:v -map 0:a -c:v copy -af 'aresample=192000,alimiter=limit=0.79:attack=2:release=60:level=false,aresample=48000' -c:a aac -b:a 192k -ar 48000 -movflags +faststart system/projects/jew-stands-with-muslims/JSWM_V1_REVIEW.mp4 && rm -f system/projects/jew-stands-with-muslims/JSWM_V1_REVIEW_LOGO.mp4
echo done
