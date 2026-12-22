#!/bin/sh
# usage: schedT.sh QUEUEFILE   runs its jobs (each at nice 19 via runT.sh): never more than 2 levelT jobs at once, and only 1 while the
# post-processing of the seed-1 reference solver (bsolv/s1A_r/post.status: started, not done) is running
G=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/g0t
P=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/bsolv/s1A_r/post.status
cd "$G" || exit 1
cap() { echo 2; }   # the coordinator (19:52): at most two nice-19 jobs while B-SOLV post-processes on up to two cores
while read S N U V A5 A6; do
  while [ "$(pgrep -f 'g0t/levelT.py' | wc -l)" -ge "$(cap)" ]; do sleep 15; done
  sh "$G/runT.sh" $S $N $U $V $A5 $A6 &
  echo "$(date +%T) started $S $N $U $V $A5 $A6"
  sleep 20
done < "$G/$1"
wait
echo "$(date +%T) $1 done"
