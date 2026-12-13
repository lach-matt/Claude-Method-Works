#!/bin/bash
# after chain2: provisional seed 1, the chunk holding RIG-LIE2's point of L for (1, D*); validate and verify
W=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpd
cd $W
while pgrep -f "pilot/chain2.sh" > /dev/null; do sleep 10; done
./job.sh $W/logs/s1b_work.log 3000 python3 wpd.py work pilot/s1 0 494 > $W/logs/s1b_work.out 2>&1
./job.sh $W/logs/s1b_val.log 900 python3 wpd.py validate pilot/s1 > $W/logs/s1b_val.out 2>&1
./job.sh $W/logs/s1b_ver.log 900 python3 wpd.py verify pilot/s1 > $W/logs/s1b_ver.out 2>&1
echo chain3 done
