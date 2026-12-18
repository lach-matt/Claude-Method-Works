#!/bin/sh
# WPE pipeline 2a: R1m for the given cases (m/r1m.py SUB 4, MARGIN 1.01). Sequential, each job through jr.py (RSS watchdog
# 2400 MB). usage: pipe2.sh CASE...
S=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad
echo 10 > /proc/self/autogroup 2>/dev/null; echo 800 > /proc/self/oom_score_adj
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
J="python3 $S/wpe/jr.py"
avail() { A=$(free -m | awk 'NR==2{print $7}'); while [ "$A" -le 4000 ]; do echo "$(date +%T) avail $A MB: waiting" >> $S/wpe/jobs.log; sleep 60; A=$(free -m | awk 'NR==2{print $7}'); done; }
for c in "$@"; do avail; $J "r1m $c 4 1.01" --log $S/wpe/m/r1m_$c.log -- python3 $S/wpe/m/r1m.py $c 4 1.01; done
echo "$(date +%m-%d\ %T) pipe2 done $*" >> $S/wpe/jobs.log
