#!/bin/bash
# small analysis jobs: rules prefix, nice 19, one thread
echo 10 > /proc/self/autogroup; echo 800 > /proc/self/oom_score_adj
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
a=$(free -m | awk '/Mem:/{print $7}'); [ "$a" -gt 4000 ] || { echo "free $a MB: not started"; exit 3; }
exec timeout 5900 nice -n 19 "$@"
