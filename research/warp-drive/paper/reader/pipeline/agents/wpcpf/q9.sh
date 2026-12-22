#!/bin/bash
# after the selftest: t4 with the vertex bound, m <= 2 at 2^-8..2^-14 and m <= 3 at 2^-10, centre (-0.0625,-0.3125,-0.9375)
cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpcpf
while pgrep -f "cpfself.py" > /dev/null; do sleep 10; done
./job.sh logs/t4v_m2.log 2400 python3 code/t4.py 1 -0.0625,-0.3125,-0.9375 8,10,12,14 2
./job.sh logs/t4v_m3.log 2400 python3 code/t4.py 1 -0.0625,-0.3125,-0.9375 10 3
echo "$(date -u +%FT%TZ) q9 done" >> logs/q9.log
