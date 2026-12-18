#!/bin/bash
# queue 4: after q2, (a) early-v precision of F_0 (sigma near -1, where the stub is nearly exact), m = 0 TMK and float;
# (b) the float at m <= 3 at the centre of t4's m = 3 cell
cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpcpf
while pgrep -f "q[12].sh" > /dev/null; do sleep 15; done
./job.sh logs/valv.log 2400 python3 code/val.py val/vv_s1.json 1 0 0 6,8,10,12 all "-0.3005160093307495,-0.984375;0.7442479729652405,-0.984375" "-0.953125,-0.5,-0.046875,0.5"
./job.sh logs/f3.log 2400 python3 code/ffloat.py 1 "-0.0625,-0.3125,-0.9375" 3
echo "$(date -u +%FT%TZ) q4 done" >> logs/q4.log
