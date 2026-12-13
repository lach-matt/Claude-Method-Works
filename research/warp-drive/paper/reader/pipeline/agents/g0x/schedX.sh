#!/bin/sh
# usage: schedX.sh QUEUEFILE   runs its jobs (each at nice 19 via runX.sh), never more than 2 levelX jobs at once.
# A queue line: SEED N USTAR VARIANT MU [VAR=VAL ...]
echo 10 > /proc/self/autogroup
G=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/g0x
cd "$G" || exit 1
while read S N U V MU REST; do
  [ -z "$S" ] && continue
  case "$S" in \#*) continue ;; esac
  while [ "$(pgrep -f 'g0x/levelX.py' | wc -l)" -ge 2 ]; do sleep 10; done
  env $REST sh "$G/runX.sh" $S $N $U $V $MU &
  echo "$(date +%T) started $S $N $U $V $MU $REST" >> "$G/runs.done"
  sleep 15
done < "$G/$1"
wait
echo "$(date +%T) $1 done" >> "$G/runs.done"
