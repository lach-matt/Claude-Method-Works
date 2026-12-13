#!/bin/bash
# R-K3-DEC job wrapper: autogroup 10, oom_score_adj 800, ulimit -v 2.5 GB, nice 19, one thread, no bytecode, free check, timeout.
# usage: j.sh TIMEOUT_S cmd...
echo 10 > /proc/self/autogroup; echo 800 > /proc/self/oom_score_adj; ulimit -v 2500000
av=$(free -m | awk '/^Mem/{print $7}'); if [ "$av" -le 4000 ]; then echo "refused: only $av MB available"; exit 9; fi
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
T=$1; shift
exec timeout $T nice -n 19 "$@"
