#!/bin/bash
# usage: job.sh LOGNAME TIMEOUT_S cmd...   (WP-PROV job wrapper: autogroup 10, oom 800, nice 19, 1 thread, no bytecode)
# R-WP-PROV fix: the command's exit status is logged and returned (the original logged $? after a $(date) substitution,
# so every log said "rc 0", and the script itself always exited 0).  124 = timeout; 9 = not started.
echo 10 > /proc/self/autogroup; echo 800 > /proc/self/oom_score_adj
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
P=${WPPROV_HOME:-/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpprov2/prov_p1A2}
L=$P/logs/$1; shift; T=$1; shift
avail=$(free -m | awk '/Mem:/{print $7}')
if [ "$avail" -lt 4000 ]; then echo "not started: only $avail MB available" > $L; exit 9; fi
echo "start $(date -u +%FT%TZ) avail ${avail}MB: $*" > $L
timeout $T nice -n 19 python3 $P/cpurun.py "$@" >> $L 2>&1
rc=$?
echo "end $(date -u +%FT%TZ) rc $rc" >> $L
exit $rc
