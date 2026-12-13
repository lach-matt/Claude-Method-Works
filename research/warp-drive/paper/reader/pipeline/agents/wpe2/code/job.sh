#!/bin/bash
# WP-E2 job wrapper (the brief's rules): autogroup 10, oom_score_adj 800, nice 19, one thread, no bytecode, started only
# with more than 4,000 MB available, timeout under 100 minutes (default 5,900 s; JOB_TIMEOUT to lower it).
echo 10 > /proc/self/autogroup; echo 800 > /proc/self/oom_score_adj
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
a=$(free -m | awk '/Mem:/{print $7}'); [ "$a" -gt 4000 ] || { echo "free $a MB: not started"; exit 3; }
exec timeout "${JOB_TIMEOUT:-5900}" nice -n 19 "$@"
