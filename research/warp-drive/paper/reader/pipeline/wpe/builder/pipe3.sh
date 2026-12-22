#!/bin/sh
# WPE pipeline 3: the pointwise checks of the R1m rates: on the constraint lattice (SUB 4, 1A only: the LP's own guarantee,
# must be <= 1/1.01) and off it (SUB 5, every case). usage: pipe3.sh CASE...
S=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad
echo 10 > /proc/self/autogroup 2>/dev/null; echo 800 > /proc/self/oom_score_adj
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
J="python3 $S/wpe/jr.py"
avail() { A=$(free -m | awk 'NR==2{print $7}'); while [ "$A" -le 4000 ]; do echo "$(date +%T) avail $A MB: waiting" >> $S/wpe/jobs.log; sleep 60; A=$(free -m | awk 'NR==2{print $7}'); done; }
cd $S/wpe/r2 || exit 1
avail; $J "validate 1A pt m4_1.01 SUB4" --log $S/wpe/r2/validate_1A.log -- python3 validate.py 1A pt m4_1.01 4 4
for c in "$@"; do avail; $J "validate $c pt m4_1.01 SUB5" --log $S/wpe/r2/validate_$c.log -- python3 validate.py $c pt m4_1.01 4 5; done
echo "$(date +%m-%d\ %T) pipe3 done $*" >> $S/wpe/jobs.log
