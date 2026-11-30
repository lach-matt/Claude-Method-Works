#!/bin/bash
# level-0 bound ~1e-19 (orders <= 4 reported) for the pilot's p = 30 tables, one element at a time (memory)
S=/home/user/Claude-Method-Works/research/warp-drive/paper/reader/solver/cert3.py
run() { nice -n 3 python3 $S s2A ../tab_30_z.pkl $1 $2 $3 $4 $5 $6 $7 $8 192 4 c30_$1$2.json > c30_$1$2.log 2>&1; }
run 2 2 72 141 194 2.5 1.6 1.4
run 1 2 85 144 173 2.0 1.5 1.4
run 2 1 88 151 182 2.0 1.5 1.4
run 1 1 68 152 205 2.5 1.5 1.35
