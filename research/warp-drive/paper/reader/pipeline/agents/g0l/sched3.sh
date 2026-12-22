#!/bin/sh
# runs jobs_rest3.txt under nice 19, never more than 2 G0l jobs at once (counting those already running)
G=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/g0l
cd "$G" || exit 1
while read S N U V; do
  while [ "$(pgrep -f 'g0l/level[Z].py' | wc -l)" -ge 2 ]; do sleep 15; done
  nice -n 19 sh "$G/runjob.sh" $S $N $U $V &
  echo "$(date +%T) started $S $N $U $V"
  sleep 20
done < "$G/jobs_rest3.txt"
wait
echo "$(date +%T) sched3 done"
