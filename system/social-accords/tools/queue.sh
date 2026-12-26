# bash queue.sh NAME... : one after the other, never two renders at once: build, then every check
for N in "$@"; do V="A:/CLAUDE WORK/The_Social_Accords/$N"; cd "$V/Edit_Project" || continue
 if [ -f "$V/${N}_FINAL.mp4" ] && [ -n "$RECAP" ]; then python -X utf8 ../../_tools/recap.py $N > build.log 2>&1; else python -X utf8 build.py > build.log 2>&1; fi; RC=$?
 echo "=== $N build exit $RC"; grep -E "DONE|Error|assert" build.log | tail -3; [ $RC = 0 ] && bash "$TEMP/claude/sa/chk.sh" "$V" $N; echo; done
