#!/bin/bash
# WP-DN1 job wrapper: job.sh <timeout-minutes> <logfile> <command...>
# Rules: autogroup 10, oom 800, nice 19, single thread, start only if > 4000 MB available.
echo 10 > /proc/self/autogroup; echo 800 > /proc/self/oom_score_adj
avail=$(free -m | awk '/^Mem:/{print $7}')
if [ "$avail" -le 4000 ]; then echo "not started: available $avail MB" > "$2"; exit 3; fi
T=$1; L=$2; shift 2
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
start=$(date -u +%s)
( echo "start $(date -u) avail ${avail}MB: $*"; timeout ${T}m nice -n 19 python3 /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpdn1/code/rusage.py "$@" ; echo "exit $?" ) > "$L" 2>&1
echo "end $(date -u) wall $(( $(date -u +%s) - start )) s" >> "$L"
