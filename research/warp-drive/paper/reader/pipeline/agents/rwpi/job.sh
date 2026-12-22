#!/bin/bash
# R-WP-I job wrapper: run rules of brief_rwpi.txt; usage: job.sh LOG TIMEOUT_S cmd...
echo 10 > /proc/self/autogroup; echo 800 > /proc/self/oom_score_adj; ulimit -v 2500000
log=$1; tmo=$2; shift 2
avail=$(free -m | awk '/Mem:/{print $7}'); [ "$avail" -gt 4000 ] || { echo "not enough memory: $avail" >> $log; exit 3; }
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
{ date -u; echo "avail $avail MB; $*"; } >> $log
( time nice -n 19 timeout $tmo "$@" ) >> $log 2>&1
echo "exit $?" >> $log; date -u >> $log
