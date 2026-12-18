#!/bin/bash
# queue: wait for the m=3 measurement, then the stub comparison for the four cases (one job at a time)
cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpcpf
while pgrep -f "code/t4.py 1 -0.0625,-0.3125,-0.9375 10 3" > /dev/null; do sleep 15; done
for c in "1 -2.0" "2 -2.0" "1 -1.1" "2 -1.1"; do
  set -- $c
  ./job.sh logs/stub_$1_$2.log 1200 python3 code/cmpstub.py $1 $2 120 7
done
echo "$(date -u +%FT%TZ) q1 done" >> logs/q1.log
