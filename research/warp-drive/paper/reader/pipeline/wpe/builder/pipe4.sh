#!/bin/sh
# WPE pipeline 4: R1c (rates fitted to the cells of a uniform cover, the R2 test run on the same cells), depth 1 then 2.
# usage: pipe4.sh DEPTH CASE...   (each job through jr.py, RSS watchdog 2400 MB)
S=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad
echo 10 > /proc/self/autogroup 2>/dev/null; echo 800 > /proc/self/oom_score_adj
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
J="python3 $S/wpe/jr.py"
avail() { A=$(free -m | awk 'NR==2{print $7}'); while [ "$A" -le 4000 ]; do echo "$(date +%T) avail $A MB: waiting" >> $S/wpe/jobs.log; sleep 60; A=$(free -m | awk 'NR==2{print $7}'); done; }
D=$1; shift
for c in "$@"; do avail; $J "r1c $c depth $D" --log $S/wpe/m/r1c_$c.log -- python3 $S/wpe/m/r1c.py $c $D; done
echo "$(date +%m-%d\ %T) pipe4 done depth $D $*" >> $S/wpe/jobs.log
