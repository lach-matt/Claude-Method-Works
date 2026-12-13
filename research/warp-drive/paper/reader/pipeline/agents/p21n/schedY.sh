#!/bin/sh
# usage: schedV.sh QUEUEFILE   runs its jobs (each at nice 19 via runY.sh), never more than 2 levelX jobs at once.
# A queue line: SEED N USTAR VARIANT MU [VAR=VAL ...] (extra env for runY.sh, e.g. G0V_SUF=_w5 G0V_NWD=0.5)
G=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/p21n
cd "$G" || exit 1
while read S N U V MU REST; do
  [ -z "$S" ] && continue
  case "$S" in \#*) continue ;; esac
  while [ "$(pgrep -f 'p21n/levelY.py' | wc -l)" -ge 2 ]; do sleep 10; done
  env $REST sh "$G/runY.sh" $S $N $U $V $MU &
  echo "$(date +%T) started $S $N $U $V $MU $REST"
  sleep 15
done < "$G/$1"
wait
echo "$(date +%T) $1 done" >> "$G/runs.done"
echo "$(date +%T) $1 done"
