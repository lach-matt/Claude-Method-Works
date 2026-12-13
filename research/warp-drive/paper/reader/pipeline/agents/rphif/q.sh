#!/bin/bash
# R-PHI-F queue: each line NAME TIMEOUT [KEY=VAL ...] -- script args; one at a time; skip if log has EXIT 0
D=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rphif
cd $D
while read -r name to rest; do
  [ -z "$name" ] && continue
  [ "${name:0:1}" = "#" ] && continue
  log=$D/out/$name.log
  grep -q '^EXIT 0' $log 2>/dev/null && continue
  until [ $(free -m | awk '/Mem/{print $7}') -gt 4000 ]; do sleep 20; done
  echo "$(date +%T) start $name" >> $D/out/queue.log
  $D/run.sh $log $to $rest
  echo "$(date +%T) done $name: $(tail -2 $log | tr '\n' ' ')" >> $D/out/queue.log
done < $1
