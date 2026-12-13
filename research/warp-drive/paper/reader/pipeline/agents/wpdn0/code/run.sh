#!/bin/bash
# job wrapper per brief rules: run.sh <logfile> <timeout-seconds> <cmd...>
echo 10 > /proc/self/autogroup; echo 800 > /proc/self/oom_score_adj;
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
avail=$(free -m | awk '/^Mem:/{print $7}')
if [ "$avail" -le 4000 ]; then echo "REFUSED: only $avail MB available" ; exit 3; fi
log=$1; shift; to=$1; shift
{ time timeout $to nice -n 19 "$@" ; echo "exit $?" ; } > $log 2>&1
