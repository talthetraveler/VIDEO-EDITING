# engine -> words fix -> engine (the hand-fixed c0 words survive); run in this folder with the .env loaded
set -e
python ../../ai-story-kit/engine.py > _eng.log 2>&1
python fix_words.py
touch voice.wav
python ../../ai-story-kit/engine.py > _eng.log 2>&1
grep -i "warn\|PACE\|total" _eng.log
