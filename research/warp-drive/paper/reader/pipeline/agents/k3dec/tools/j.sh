#!/bin/sh
# K3-DEC job wrapper: the brief's job rules for every command I run (after the 02:21 incident).  usage: j.sh TIMEOUT_S CMD...
echo 10 > /proc/self/autogroup 2>/dev/null; echo 800 > /proc/self/oom_score_adj
A=$(free -m | awk 'NR==2{print $7}'); [ "$A" -gt 4000 ] || { echo "j.sh: available $A MB <= 4000: not starting"; exit 3; }
ulimit -v 2500000
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
T=$1; shift
exec timeout "$T" nice -n 19 "$@"
