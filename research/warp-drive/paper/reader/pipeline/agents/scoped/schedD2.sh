#!/bin/sh
# usage: schedD.sh QUEUEFILE   runs its jobs one at a time (each at nice 19 via runD2.sh). A line: SEED N USTAR VARIANT MU [VAR=VAL ...]
G=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/scoped
cd "$G" || exit 1
while read S N U V MU REST; do
  [ -z "$S" ] && continue
  case "$S" in \#*) continue ;; esac
  echo "$(date +%T) started $S $N $U $V $MU $REST"
  env $REST sh "$G/runD2.sh" $S $N $U $V $MU
done < "$G/$1"
echo "$(date +%T) $1 done" >> "$G/runs.done"
echo "$(date +%T) $1 done"
