#!/bin/sh
# runs jobsU.txt (each job at nice 19 via runU.sh), never more than 2 G0m jobs at once
G=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/g0n
cd "$G" || exit 1
while read S N U V; do
  while [ "$(pgrep -f 'g0n/level[U].py' | wc -l)" -ge 2 ]; do sleep 15; done
  sh "$G/runU.sh" $S $N $U $V &
  echo "$(date +%T) started $S $N $U $V"
  sleep 20
done < "$G/jobsU.txt"
wait
echo "$(date +%T) schedU done"
