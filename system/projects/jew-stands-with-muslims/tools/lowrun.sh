#!/bin/bash
# lowrun.sh <logfile> <cmd...> : wait for free RAM >= 1250 MB, run at Idle priority
log=$1; shift
for i in $(seq 1 180); do
  fr=$(powershell -NoProfile -c "[math]::Round((Get-CimInstance Win32_OperatingSystem).FreePhysicalMemory/1024)" | tr -d '\r')
  [ "$fr" -ge 1250 ] && break
  echo "waiting for RAM: $fr MB free" >> "$log"; sleep 10
done
echo "start (free RAM $fr MB) $(date)" >> "$log"
"$@" >> "$log" 2>&1 &
pid=$!
wpid=$(cat /proc/$pid/winpid 2>/dev/null)
[ -n "$wpid" ] && powershell -NoProfile -c "try{(Get-Process -Id $wpid).PriorityClass='Idle'}catch{}" >/dev/null 2>&1
wait $pid; rc=$?
echo "exit $rc $(date)" >> "$log"; exit $rc
