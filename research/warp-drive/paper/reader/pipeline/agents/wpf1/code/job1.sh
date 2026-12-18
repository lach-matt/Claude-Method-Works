#!/bin/bash
# usage: job1.sh LOGNAME TIMEOUT_S cmd...   (WP-F1 job wrapper, as prov_p1A/job.sh: autogroup 10, oom 800, nice 19,
# one thread, no bytecode, refuses to start under 4,000 MB available; logs to wpf1/out/logs/LOGNAME with CPU and peak RSS)
echo 10 > /proc/self/autogroup; echo 800 > /proc/self/oom_score_adj
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
W=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpf1
L=$W/out/logs/$1; shift; T=$1; shift
avail=$(free -m | awk '/Mem:/{print $7}')
if [ "$avail" -lt 4000 ]; then echo "not started: only $avail MB available" > $L; exit 9; fi
echo "start $(date -u +%FT%TZ) avail ${avail}MB: $*" > $L
timeout $T nice -n 19 python3 $W/code/cpurun.py "$@" >> $L 2>&1
rc=$?
echo "end $(date -u +%FT%TZ) rc $rc" >> $L
exit $rc
