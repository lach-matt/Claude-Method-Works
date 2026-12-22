#!/bin/sh
# DZ-FIX: thin-box enclosures at levelJ's grid points, seed 1 then seed 2 (resumable checkpoints)
D=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/dzfix
cd "$D" || exit 1
echo 10 > /proc/self/autogroup; echo 800 > /proc/self/oom_score_adj
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
for s in "$@"; do
  echo "$(date +%T) encl start s$s" >> runs.done
  nice -n 19 python3 encl.py $s 555 >> encl_s$s.log 2>&1
  echo "$(date +%T) encl end s$s rc $?" >> runs.done
done
