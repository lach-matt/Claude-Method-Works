#!/bin/bash
# level-0 certification (with all derivative orders <= 4 reported) of the pilot's p = 30 tables, two at a time
S=/home/user/Claude-Method-Works/research/warp-drive/paper/reader/solver/cert3.py
run() { nice -n 3 python3 $S s2A ../tab_30_z.pkl $1 $2 $3 $4 $5 $6 $7 $8 192 4 c30_$1$2.json > c30_$1$2.log 2>&1; }
run 1 2 91 155 187 2.0 1.5 1.4 &
run 2 2 79 155 214 2.5 1.6 1.4 &
wait
run 1 1 73 165 223 2.5 1.5 1.35 &
run 2 1 95 163 196 2.0 1.5 1.4 &
wait
