#!/bin/bash
# usage: q.sh JOBFILE  -- each line: NAME TIMEOUT_S script args...; runs them one at a time through run.sh, skipping a
# job whose log already has an EXIT line, waiting for > 4000 MB available before each; stops at the first line
# beginning with '#STOP'
S=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad
while read -r name to rest; do
  [ -z "$name" ] && continue
  [ "${name:0:5}" = "#STOP" ] && break
  [ "${name:0:1}" = "#" ] && continue
  log=$S/phif/out/$name.log
  grep -q '^EXIT 0' $log 2>/dev/null && continue
  until [ $(free -m | awk '/Mem/{print $7}') -gt 4000 ]; do sleep 20; done
  echo "$(date +%T) start $name" >> $S/phif/out/queue.log
  $S/phif/run.sh $log $to $rest
  echo "$(date +%T) done $name: $(tail -2 $log | tr '\n' ' ')" >> $S/phif/out/queue.log
done < $1
