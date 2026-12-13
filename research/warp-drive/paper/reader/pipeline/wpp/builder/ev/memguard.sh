#!/bin/sh
# WPP: watch the python3 levelM_wpp.py descendants of the chain1 sh PID $1; record the max VmHWM; kill (by exact PID)
# a python3 child of mine whose VmHWM passes 2,500 MB. Writes to memguard_$2.txt.
P=$1; T=$2; MX=0
while kill -0 "$P" 2>/dev/null; do
  for c in $(pgrep -f "levelM_wpp.py" ); do
    # only my own descendants: walk the parent chain up to $P
    q=$c; ok=0; for i in 1 2 3 4 5 6 7 8; do q=$(awk '/^PPid:/{print $2}' /proc/$q/status 2>/dev/null); [ "$q" = "$P" ] && { ok=1; break; }; [ -z "$q" ] && break; done
    [ $ok = 1 ] || continue
    h=$(awk '/^VmHWM:/{print int($2/1024)}' /proc/$c/status 2>/dev/null); [ -n "$h" ] || continue
    [ "$h" -gt "$MX" ] && MX=$h
    if [ "$h" -gt 2500 ]; then echo "$(date +%T) KILL $c VmHWM $h MB" >> memguard_$T.txt; kill "$c"; fi
  done
  echo "$(date +%T) maxVmHWM_MB $MX" > memguard_$T.max
  sleep 15
done
