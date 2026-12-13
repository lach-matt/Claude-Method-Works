#!/bin/sh
# usage: schedU.sh QUEUEFILE   runs its jobs (each at nice 19 via runU.sh), never more than 2 levelU jobs at once
G=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/g0u
cd "$G" || exit 1
while read S N U V A5 A6; do
  [ -z "$S" ] && continue
  case "$S" in \#*) continue ;; esac
  while [ "$(pgrep -f 'g0u/levelU.py' | wc -l)" -ge 2 ]; do sleep 15; done
  sh "$G/runU.sh" $S $N $U $V $A5 $A6 &
  echo "$(date +%T) started $S $N $U $V $A5 $A6"
  sleep 20
done < "$G/$1"
wait
echo "$(date +%T) $1 done"
