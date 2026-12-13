#!/bin/bash
echo 10 > /proc/self/autogroup; echo 800 > /proc/self/oom_score_adj
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
ulimit -v 3000000
cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rig5w
for sd in "$@"; do timeout 1800 nice -n 19 python3 val_g.py $sd 12 > val_g_s$sd.log 2>&1; done
