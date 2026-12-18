#!/bin/bash
# queue 6: after q5, WPE's four tightest cells (1A, 1S; 2A, 2S), m <= 1 TMK and float, levels 6, 8, 10, eight corners
cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpcpf
while pgrep -f "q[45].sh" > /dev/null; do sleep 15; done
VAL_FULL=1 ./job.sh logs/val1.log 5400 python3 code/val.py val/va_s1.json 1 1 1 6,8,10 coarse "-0.3005160093307495,0.23199999332427979;0.7442479729652405,0.41756701469421387" "-0.984375,-0.75,-0.5,-0.25,-0.046875,0.25,0.5,0.984375"
echo "$(date -u +%FT%TZ) q6 done" >> logs/q6.log
