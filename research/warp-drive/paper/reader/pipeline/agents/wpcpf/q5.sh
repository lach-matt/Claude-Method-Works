#!/bin/bash
# queue 5: after q4, early-v float at the cells' own eight corners (TMK reused from vv_s1.json)
cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpcpf
while pgrep -f "q4.sh" > /dev/null; do sleep 15; done
VAL_FULL=1 VAL_TMK_FROM=val/vv_s1.json ./job.sh logs/valv8.log 3000 python3 code/val.py val/vv8_s1.json 1 0 0 6,8,10,12 all "-0.3005160093307495,-0.984375;0.7442479729652405,-0.984375" "-0.953125,-0.5,-0.046875,0.5"
echo "$(date -u +%FT%TZ) q5 done" >> logs/q5.log
