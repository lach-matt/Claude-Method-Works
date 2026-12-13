#!/bin/sh
# WPE pipeline 1 (after the B0 dumps of all four cases): step-3 margins, R1 build, the u-control, light coupling decomposition,
# then R2 validation parts v1,v2,base,pt per case. Sequential: one job at a time, each through jr.py (RSS watchdog 2400 MB,
# CPU and VmHWM to wpe/jobs.log). usage: pipe1.sh CASE...
S=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad
echo 10 > /proc/self/autogroup 2>/dev/null; echo 800 > /proc/self/oom_score_adj
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
J="python3 $S/wpe/jr.py"
avail() { A=$(free -m | awk 'NR==2{print $7}'); while [ "$A" -le 4000 ]; do echo "$(date +%T) avail $A MB: waiting" >> $S/wpe/jobs.log; sleep 60; A=$(free -m | awk 'NR==2{print $7}'); done; }
cd $S/wpe/m || exit 1
for c in "$@"; do avail; $J "margins $c" --log $S/wpe/m/margins_$c.log -- python3 margins.py $c; done
for c in "$@"; do avail; $J "build_r1 $c" --log $S/wpe/r1/build_r1_$c.log -- python3 $S/wpe/r1/build_r1.py $c; done
avail; $J "ucheck $*" --log $S/wpe/r1/ucheck.log -- python3 $S/wpe/r1/ucheck.py "$@"
for c in "$@"; do avail; CD_LIGHT=1 $J "cdecomp-light $c" --log $S/wpe/m/cdecomp_$c.log -- python3 cdecomp.py $c; done
cd $S/wpe/r2 || exit 1
for c in "$@"; do avail; $J "validate $c v1,v2,base,pt" --log $S/wpe/r2/validate_$c.log -- python3 validate.py $c v1,v2,base,pt evaluator,R1tau 4 4; done
echo "$(date +%m-%d\ %T) pipe1 done $*" >> $S/wpe/jobs.log
