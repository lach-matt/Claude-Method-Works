#!/bin/sh
# usage: schedX2.sh QUEUEFILE [MAXMIN]   starts the queue's jobs through runX2.sh (each job in its own session, so in its own
# autogroup, which runX2.sh sets to nice 10; python at nice 19), never more than 2 levelX jobs at once; starts no job after
# MAXMIN minutes (default 60), writing the lines not started to QUEUEFILE.rest; then waits for its jobs.
# A queue line: SEED N USTAR VARIANT MU [VAR=VAL ...]
echo 10 > /proc/self/autogroup
G=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/g0x
cd "$G" || exit 1
Q=$1; MAX=$(( ${2:-60} * 60 )); T0=$(date +%s)
: > "$G/$Q.rest"
while read -r S N U V MU REST; do
  [ -z "$S" ] && continue
  case "$S" in \#*) continue ;; esac
  while [ "$(pgrep -f 'python3 [/]tmp.*g0x/levelX' | wc -l)" -ge 2 ]; do sleep 10; done
  if [ $(( $(date +%s) - T0 )) -ge $MAX ]; then echo "$S $N $U $V $MU $REST" >> "$G/$Q.rest"; continue; fi
  env $REST setsid sh "$G/runX2.sh" $S $N $U $V $MU &
  echo "$(date +%T) started $S $N $U $V $MU $REST" >> "$G/runs.done"
  sleep 15
done < "$G/$Q"
wait
echo "$(date +%T) $Q done ($(wc -l < "$G/$Q.rest") left)" >> "$G/runs.done"
