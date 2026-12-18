#!/bin/sh
# PREFLIGHT: one scan job, guarded. usage: job.sh CASE SLO SHI STEP XS TAG [TIMEOUT_S]
cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/pflt/k3scan || exit 1
echo 10 > /proc/self/autogroup; echo 800 > /proc/self/oom_score_adj
A=$(free -m | awk 'NR==2{print $7}'); [ "$A" -gt 4000 ] || { echo "$(date +%T) avail $A MB: not starting $6" >> jobs.done; exit 3; }
echo "$(date +%T) start $1 $6 avail $A" >> jobs.done
ulimit -v 2500000
env PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 timeout ${7:-5400} nice -n 19 python3 scan.py "$1" "$2" "$3" "$4" "$5" "$6" > "scan_$1_$6.log" 2>&1
echo "$(date +%T) end $1 $6 rc $?" >> jobs.done
