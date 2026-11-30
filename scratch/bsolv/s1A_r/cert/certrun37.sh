#!/bin/bash
cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/bsolv/s1A_r/cert
while kill -0 3431 2>/dev/null; do sleep 20; done
run() { nice -n 5 python3 /home/user/Claude-Method-Works/research/warp-drive/paper/reader/solver/cert3.py s1A ../tab/tab_37_z.pkl $1 $2 $3 $4 $5 $6 $7 $8 192 3 c37_$1$2.json > c37_$1$2.log 2>&1; }
run 1 1 82 170 244 2.5 1.6 1.4
run 1 2 100 176 252 2.2 1.6 1.4
run 2 1 86 208 330 2.5 1.5 1.3
echo DONE > certrun37.done
