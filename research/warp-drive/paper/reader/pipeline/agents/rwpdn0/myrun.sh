#!/bin/bash
# R-WP-DN0 job wrapper per brief: myrun.sh <logfile> <timeout-seconds> <cmd...>
echo 10 > /proc/self/autogroup; echo 800 > /proc/self/oom_score_adj; ulimit -v 2500000
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
avail=$(free -m | awk '/^Mem:/{print $7}')
if [ "$avail" -le 4000 ]; then echo "REFUSED: only $avail MB available" > "$1"; exit 3; fi
log=$1; shift; to=$1; shift
{ echo "start $(date -u)"; time timeout $to nice -n 19 "$@" ; echo "exit $?" ; echo "end $(date -u)"; } > $log 2>&1
