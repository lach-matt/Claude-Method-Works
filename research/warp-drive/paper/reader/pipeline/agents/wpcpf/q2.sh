#!/bin/bash
# queue 2: after q1, the stub comparison at the nodes nearest WPE's four tightest cells
cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpcpf
while pgrep -f "q1.sh" > /dev/null; do sleep 15; done
./job.sh logs/stub2_1A.log 1200 python3 code/cmpstub2.py 1 -2.0 -0.300516,0.232
./job.sh logs/stub2_2A.log 1200 python3 code/cmpstub2.py 2 -2.0 -0.819645,-0.248
./job.sh logs/stub2_1S.log 1200 python3 code/cmpstub2.py 1 -1.1 0.744248,0.417567
./job.sh logs/stub2_2S.log 1200 python3 code/cmpstub2.py 2 -1.1 -0.661715,0.621
echo "$(date -u +%FT%TZ) q2 done" >> logs/q2.log
