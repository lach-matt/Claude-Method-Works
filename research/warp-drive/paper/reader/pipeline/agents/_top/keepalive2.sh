#!/bin/bash
# Keep-alive for the coordinator: exits (and so wakes the coordinator) on anything that needs attention.
# Usage: keepalive2.sh ROUNDS   (one round = 30 s)
S=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad
RUN=$S/wpdp/runs/p1A
N=${1:-180}
a0=$(wc -l < $RUN/workers/w0.log); a1=$(wc -l < $RUN/workers/w1.log)
nl=$(ls $RUN/levels | wc -l)
for i in $(seq 1 $N); do
  pgrep -f "solver_qd_fix s1C.cfg" >/dev/null || { echo "ALERT reference gone $(date -u +%H:%M)"; exit 0; }
  n=$(pgrep -f "[w]pdp/run/worker.sh" | wc -l)
  [ "$n" -lt 2 ] && { echo "NOTE workers now $n $(date -u +%H:%M)"; tail -n 3 $RUN/workers/w0.log $RUN/workers/w1.log; exit 0; }
  b0=$(wc -l < $RUN/workers/w0.log); b1=$(wc -l < $RUN/workers/w1.log)
  new=$( { tail -n +$((a0+1)) $RUN/workers/w0.log | head -n $((b0-a0)); tail -n +$((a1+1)) $RUN/workers/w1.log | head -n $((b1-a1)); } )
  a0=$b0; a1=$b1
  bad=$(printf '%s\n' "$new" | grep -E 'failed rc=|rc=137|Traceback|Error|STOP' | grep -v 'failed 0 ')
  [ -n "$bad" ] && { echo "ALERT worker log $(date -u +%H:%M)"; printf '%s\n' "$bad" | head -5; exit 0; }
  fin=$(printf '%s\n' "$new" | grep -E 'gphi .* (done|complete)|element .* (done|complete)|batch 162/162')
  [ -n "$fin" ] && { echo "NOTE element step $(date -u +%H:%M)"; printf '%s\n' "$fin" | head -3; exit 0; }
  [ -e $RUN/DONE.json ] && { echo "ALERT DONE.json $(date -u +%H:%M)"; exit 0; }
  m=$(ls $RUN/levels | wc -l); [ "$m" -ne "$nl" ] && { echo "NOTE levels changed $(date -u +%H:%M)"; ls $RUN/levels; exit 0; }
  fr=$(df -BM --output=avail /home | tail -1 | tr -dc 0-9); [ "$fr" -lt 3000 ] && { echo "ALERT disk ${fr} MB $(date -u +%H:%M)"; exit 0; }
  av=$(free -m | awk '/^Mem:/{print $7}'); [ "$av" -lt 1500 ] && { echo "ALERT memory ${av} MB $(date -u +%H:%M)"; ps -eo pid,rss,args --sort=-rss | head -4 | cut -c1-150; exit 0; }
  sleep 30
done
echo "END keep-alive $(date -u +%H:%M) chunks $(wc -l < $RUN/chunks.log)"
