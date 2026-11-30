#!/bin/bash
# (2,2) own part at p = 52, K = 4, on the two sigma-halves of its use region (one job at a time, memory guard)
cd $(dirname $0)
guard() { local P=$1; while kill -0 $P 2>/dev/null; do a=$(awk '/MemAvailable/ {print $2}' /proc/meminfo)
  if [ $a -lt 2621440 ]; then kill $P; echo "$(date -u) KILLED $P: MemAvailable $((a/1024)) MB" >> memguard.log; fi
  echo "$(date -u +%T) MemAvailable $((a/1024)) MB, RSS $(ps -o rss= -p $P) kB" > memguard.now; sleep 5; done; }
for h in hi lo; do
  [ -f c52_22_$h.json ] && continue
  sc=1/2; [ $h = lo ] && sc=-1/2
  nice -n 19 python3 ../../ana/cert3split.py s1A ../tab/tab_52_z.pkl 2 2 0 1 $sc 1/2 140 136 328 2.3 2.4 1.45 192 4 c52_22_$h.json > c52_22_$h.log 2>&1 &
  P=$!; echo "$h pid $P $(date -u +%T)" >> c52split.pids; guard $P; wait $P
done
echo DONE > c52split.done
