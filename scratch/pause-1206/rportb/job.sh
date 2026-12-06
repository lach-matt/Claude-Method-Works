#!/bin/sh
# usage: job.sh CWD LOG TIMEOUT "python-args" ...  (sequential, one job at a time, the brief's preamble)
echo 10 > /proc/self/autogroup; echo 800 > /proc/self/oom_score_adj
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
ulimit -v 2500000
CWD=$1; LOG=$2; TO=$3; shift; shift; shift
cd "$CWD" || exit 1
AV=$(free -m | awk '/Mem:/{print $7}')
if [ "$AV" -le 4000 ]; then echo "=== refused: available $AV MB" >> "$LOG"; exit 2; fi
for A in "$@"; do
  echo "=== python3 $A  ($(date -u +%H:%M:%S), avail $(free -m | awk '/Mem:/{print $7}') MB)" >> "$LOG"
  timeout $TO nice -n 19 python3 $A >> "$LOG" 2>&1
  echo "=== exit $? ($(date -u +%H:%M:%S))" >> "$LOG"
done
echo "=== queue done" >> "$LOG"
