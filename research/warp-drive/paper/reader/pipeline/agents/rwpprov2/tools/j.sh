#!/bin/bash
# usage: j.sh LOG TIMEOUT cmd...   (job rules of the brief)
echo 10 > /proc/self/autogroup; echo 800 > /proc/self/oom_score_adj; ulimit -v 2500000
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
avail=$(free -m | awk '/^Mem:/ {print $7}')
if [ "$avail" -le 4000 ]; then echo "free $avail MB <= 4000: not started" | tee -a "$1"; exit 99; fi
log=$1; to=$2; shift 2
echo "start $(date -u +%FT%TZ) free $avail: $*" >> "$log"
timeout "$to" nice -n 19 python3 /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rwpprov2/w/cpurun.py "$@" >> "$log" 2>&1
rc=$?
echo "end $(date -u +%FT%TZ) rc $rc" >> "$log"
exit $rc
