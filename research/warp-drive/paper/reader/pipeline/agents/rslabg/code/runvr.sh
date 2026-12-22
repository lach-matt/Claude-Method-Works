#!/bin/sh
# R-SLAB-G: validate_r2 (copy of SLAB-G's validate_r.py with MODES/SLABS env) on one dump, K given; one job, nice 19, 1 thread
echo 10 > /proc/self/autogroup 2>/dev/null; echo 800 > /proc/self/oom_score_adj
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rslabg/code || exit 1
(ulimit -v 2400000; MODES=$3 SLABS=$4 timeout $5 nice -n 19 python3 ../rus.py validate_r2.py "$1" "$2" $6)
echo "rc $?"
