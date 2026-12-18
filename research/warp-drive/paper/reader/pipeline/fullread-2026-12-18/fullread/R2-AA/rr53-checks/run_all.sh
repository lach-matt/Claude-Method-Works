#!/bin/bash
echo 10 > /proc/self/autogroup; echo 800 > /proc/self/oom_score_adj; ulimit -v 2500000;
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
cd /tmp/claude-0/s/973586964190/scratchpad/fullread/R2-AA/rr53-checks
for s in c01_constraint_data c02_seed_rows c03_next_family c04_numbers c05_margin c06_dips_numbers; do
  echo "=== $s start $(date -u)" > r2_$s.txt
  { time nice -n 19 python3 -I $s.py ; } >> r2_$s.txt 2>&1
  echo "=== exit $? end $(date -u)" >> r2_$s.txt
done
echo done > r2_ALLDONE
