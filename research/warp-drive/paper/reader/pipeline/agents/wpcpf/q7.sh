#!/bin/bash
cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpcpf
while pgrep -f "q[456].sh" > /dev/null; do sleep 15; done
VAL_FULL=1 VAL_XCLAMP_J=16 ./job.sh logs/val2.log 5400 python3 code/val.py val/va_s2.json 2 1 1 6,8,10 coarse "-0.8196449875831604,-0.24800002574920654;-0.6617149710655212,0.6209999918937683" "-0.984375,-0.75,-0.5,-0.25,-0.046875,0.25,0.5,0.984375"
echo "$(date -u +%FT%TZ) q7 done" >> logs/q7.log
