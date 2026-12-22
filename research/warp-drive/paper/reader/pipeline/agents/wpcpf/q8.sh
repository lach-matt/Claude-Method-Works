#!/bin/bash
# after q5b: early-v TMK again with the vertex bound (cpf.VertexAcc), floats reused from vv8
cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpcpf
while pgrep -f "q5b.sh" > /dev/null; do sleep 10; done
VAL_FULL=1 VAL_FLOAT_FROM=val/vv8_s1.json ./job.sh logs/valv9.log 2400 python3 code/val.py val/vv9_s1.json 1 0 0 6,8,10,12 all "-0.3005160093307495,-0.984375;0.7442479729652405,-0.984375" "-0.953125,-0.5,-0.046875,0.5"
echo "$(date -u +%FT%TZ) q8 done" >> logs/q8.log
