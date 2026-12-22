#!/bin/bash
# usage: rjob.sh LOGNAME TIMEOUT_S cmd...   (R-WP-F1 job wrapper: autogroup 10, oom 800, nice 19, one thread, no bytecode,
# refuses under 4,000 MB available or if the log exists; logs to rwpf1/out/logs/LOGNAME with CPU and peak RSS)
echo 10 > /proc/self/autogroup; echo 800 > /proc/self/oom_score_adj
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
W=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rwpf1
L=$W/out/logs/$1; shift; T=$1; shift
[ -e "$L" ] && { echo "refused: $L exists"; exit 8; }
avail=$(free -m | awk '/Mem:/{print $7}')
if [ "$avail" -lt 4000 ]; then echo "not started: only $avail MB available" > $L; exit 9; fi
echo "start $(date -u +%FT%TZ) avail ${avail}MB cwd $(pwd): $*" > $L
timeout $T nice -n 19 python3 $W/code/cpurun.py "$@" >> $L 2>&1
rc=$?
echo "end $(date -u +%FT%TZ) rc $rc" >> $L
exit $rc
