#!/bin/sh
# runs jobsL2.txt (each job at nice 19 via runL.sh), never more than 2 G0m jobs at once
G=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/g0p
cd "$G" || exit 1
while read S N U V; do
  while [ "$(pgrep -f 'g0p/level[LQ].py' | wc -l)" -ge 2 ]; do sleep 15; done
  sh "$G/runL.sh" $S $N $U $V &
  echo "$(date +%T) started $S $N $U $V"
  sleep 20
done < "$G/jobsL2.txt"
wait
echo "$(date +%T) schedL2 done"
