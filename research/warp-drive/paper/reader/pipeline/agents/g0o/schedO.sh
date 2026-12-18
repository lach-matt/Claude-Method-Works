#!/bin/sh
# runs jobsO.txt (each job at nice 19 via runO.sh), never more than 2 G0m jobs at once
G=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/g0o
cd "$G" || exit 1
while read S N U V; do
  while [ "$(pgrep -f 'g0o/level[O].py' | wc -l)" -ge 2 ]; do sleep 15; done
  sh "$G/runO.sh" $S $N $U $V &
  echo "$(date +%T) started $S $N $U $V"
  sleep 20
done < "$G/jobsO.txt"
wait
echo "$(date +%T) schedO done"
