#!/bin/bash
# RIG-FAST job wrapper: own autogroup at nice 10, OOM score 800 (killed before the production runs), nice 19,
# single-threaded BLAS, 3 GB address space, no bytecode writes
echo 10 > /proc/self/autogroup
echo 800 > /proc/self/oom_score_adj
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
ulimit -v 3000000
cd "$(dirname "$0")"
exec nice -n 19 python3 "$@"
