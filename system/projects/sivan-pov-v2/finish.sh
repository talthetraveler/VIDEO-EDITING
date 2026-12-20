#!/bin/bash
# finish.sh : after build-edit -> MD camera moves -> MD captions -> logo + 1 s outro -> music bed -> checks (Sivan V2)
cd "/c/Users/taldo/Downloads/videos to edit/system"; P=projects/sivan-pov-v2
python -X utf8 $P/make-edit.py || exit 1                      # same beats; adds "moves" + "buildOut"
node scripts/check-beats.mjs sivan-pov-v2 > $P/check-beats.log 2>&1; echo "check-beats exit $?"; tail -12 $P/check-beats.log
python -X utf8 $P/moves.py || { echo MOVES FAILED; exit 1; }   # -> SIVAN_V2_RAW.mp4, edit.json out -> it
python -X utf8 scripts/phrase-captions.py sivan-pov-v2 > $P/cap.log 2>&1 || { echo CAPTIONS FAILED; tail -8 $P/cap.log; exit 1; }
grep -E "SPOKEN|!!" $P/cap.log | head -20; tail -2 $P/cap.log
python -X utf8 scripts/capface-check.py sivan-pov-v2 | tail -12
python -X utf8 scripts/caption-sync.py $P/SIVAN_V2_CAP.mp4 sivan-pov-v2 > $P/sync.log 2>&1; echo "caption-sync exit $?"; tail -15 $P/sync.log
python -X utf8 scripts/stamp-logo.py $P/SIVAN_V2_CAP.mp4 $P/SIVAN_V2_LOGO.mp4 --width 170 --y 190 --shadow | tail -1
M="A:/CLAUDE WORK/reels/shorts/music/drive-sound-design/Background Music/Jordy/Max Richter - On the Nature of Daylight 4.mp3"
# film times = beat offsets: 12.2 "murdered" | 34.1-50.4 money hold | 60.2 hand-outs | 75.7-90.2 yellow VO | 90.2 dream
# | 108.4 hug | 114 reveal | ~128.5 end, outro after
python -X utf8 scripts/music-bed.py $P/SIVAN_V2_LOGO.mp4 "$M" $P/SIVAN_V2_FULL.mp4 --start 0.8 \
  --env "0:off,12.0:-17,34.1:-17,42:-13,50.4:-14,52:-17,60.2:-13,75.6:-9,90.0:-9,91.2:-20,100:-17,108.4:-10,113.9:-15,126:-12" || exit 1
python scripts/flash-check.py $P/SIVAN_V2_FULL.mp4; ls -la $P/*.mp4
