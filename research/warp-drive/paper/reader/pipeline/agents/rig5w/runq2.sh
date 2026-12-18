#!/bin/sh
# usage: runq.sh LOG "args1" "args2" ...   (sequential bnbW runs, one job at a time, the job preamble of the brief)
echo 10 > /proc/self/autogroup; echo 800 > /proc/self/oom_score_adj
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
ulimit -v 3000000
cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rig5w || exit 1
LOG=$1; shift
for A in "$@"; do
  echo "=== bnbW2.py $A" >> "$LOG"
  timeout 2400 nice -n 19 python3 bnbW2.py $A >> "$LOG" 2>&1
  echo "=== exit $?" >> "$LOG"
done
echo "=== queue done" >> "$LOG"
