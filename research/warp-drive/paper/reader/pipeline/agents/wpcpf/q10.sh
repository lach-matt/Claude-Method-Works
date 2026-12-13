#!/bin/bash
# after q9: the parity diagnostic (m <= 2), then addq part A
cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpcpf
while pgrep -f "q9.sh" > /dev/null; do sleep 10; done
./job.sh logs/diagpar.log 1200 python3 code/diagpar.py 2
./addqA.sh
echo "$(date -u +%FT%TZ) q10 done" >> logs/q10.log
