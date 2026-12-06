#!/bin/sh
# R-SLAB-G: one job in code/, nice 19, one thread, ulimit 2.4 GB; usage: runjob.sh TIMEOUT LOG script args...
echo 10 > /proc/self/autogroup 2>/dev/null; echo 800 > /proc/self/oom_score_adj
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
cd "$(dirname "$0")" || exit 1
TO=$1; LOG=$2; shift 2
AV=$(free -m | awk '/^Mem:/{print $7}'); [ "$AV" -gt 4000 ] || { echo "avail $AV: not started" > "$LOG"; exit 3; }
(ulimit -v 2400000; timeout "$TO" nice -n 19 python3 ../rus.py "$@") > "$LOG" 2>&1
echo "rc $?" >> "$LOG"
