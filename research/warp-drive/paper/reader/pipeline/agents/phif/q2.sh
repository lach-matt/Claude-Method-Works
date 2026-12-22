#!/bin/bash
# usage: q2.sh JOBFILE STOP_AFTER_S -- q.sh, but starts no new job once STOP_AFTER_S seconds have passed (so that an
# outer timeout under 100 minutes does not cut a job); each line: NAME TIMEOUT_S script args...
S=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad
T0=$(date +%s)
while read -r name to rest; do
  [ -z "$name" ] && continue
  [ "${name:0:5}" = "#STOP" ] && break
  [ "${name:0:1}" = "#" ] && continue
  log=$S/phif/out/$name.log
  grep -q '^EXIT 0' $log 2>/dev/null && continue
  [ $(( $(date +%s) - T0 )) -gt $2 ] && { echo "$(date +%T) q2: stop-after reached before $name" >> $S/phif/out/queue.log; break; }
  until [ $(free -m | awk '/Mem/{print $7}') -gt 4000 ]; do sleep 20; done
  echo "$(date +%T) start $name" >> $S/phif/out/queue.log
  $S/phif/run.sh $log $to $rest
  echo "$(date +%T) done $name: $(tail -2 $log | tr '\n' ' ')" >> $S/phif/out/queue.log
done < $1
