#!/bin/bash
# render-watchdog.sh: kills a hyperframes render that has had no chrome-headless for 10 minutes (Naima hung 50 min, 2026-12-05,
# empty log, holding up the queue; renderq.sh then retries or moves on). Runs until there's been no render for 3 hours.
idle=0; quiet=0
while [ $quiet -lt 180 ]; do
  pid=$(powershell -NoProfile -c "(Get-CimInstance Win32_Process -Filter \"Name='node.exe'\" | ? { \$_.CommandLine -like '*hyperframes*render*' } | select -First 1).ProcessId" | tr -d '\r')
  if [ -n "$pid" ]; then
    quiet=0
    if [ "$(tasklist | grep -ci chrome-headless)" -eq 0 ]; then idle=$((idle+1)); else idle=0; fi
    if [ $idle -ge 10 ]; then echo "$(date +%H:%M) killing hung render $pid"; powershell -NoProfile -c "Stop-Process -Id $pid -Force"; idle=0; fi
  else quiet=$((quiet+1)); idle=0; fi
  sleep 60
done
