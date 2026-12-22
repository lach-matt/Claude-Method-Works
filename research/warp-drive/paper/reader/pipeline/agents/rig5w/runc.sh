#!/bin/sh
# usage: runc.sh LOG TIMEOUT "python-args1" "python-args2" ...  (sequential python3 runs, one job at a time, the brief's preamble)
echo 10 > /proc/self/autogroup; echo 800 > /proc/self/oom_score_adj
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
ulimit -v 3000000
cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rig5w || exit 1
LOG=$1; TO=$2; shift; shift
for A in "$@"; do
  echo "=== python3 $A  ($(date -u +%H:%M:%S))" >> "$LOG"
  timeout $TO nice -n 19 python3 $A >> "$LOG" 2>&1
  echo "=== exit $? ($(date -u +%H:%M:%S))" >> "$LOG"
done
echo "=== queue done" >> "$LOG"
