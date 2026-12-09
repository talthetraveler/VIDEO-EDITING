#!/bin/bash
# Rebuild index.html for one version folder without letting a re-transcription change the captions (words.json is restored).
#   bash rebuild-one.sh <version dir>
K="$(cd "$(dirname "$0")" && pwd)"; cd "$1" || exit 1
[ -f words.json ] && cp words.json _wkeep.json; touch voice.wav          # only the picture changed: the voice and its words are kept
set -a; . "$K/../../.env" 2>/dev/null; set +a
python "$K/engine.py" > _eng.log 2>&1 || { tail -5 _eng.log; exit 1; }
if ! cmp -s words.json _wkeep.json; then cp _wkeep.json words.json; touch voice.wav; python "$K/engine.py" > _eng.log 2>&1 || { tail -5 _eng.log; exit 1; }; fi
head -1 _eng.log
