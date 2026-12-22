#!/bin/bash
# R-WP-L4 job wrapper: job rules of the brief. usage: job.sh LOG TIMEOUT cmd...
echo 10 > /proc/self/autogroup; echo 800 > /proc/self/oom_score_adj
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
LOG=$1; TO=$2; shift 2
AV=$(free -m | awk '/^Mem:/ {print $7}')
if [ "$AV" -le 4000 ]; then echo "only $AV MB available: not started" > $LOG; exit 9; fi
echo "start $(date -u +%FT%TZ) avail $AV MB: $*" > $LOG
timeout $TO nice -n 19 python3 /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rwpl4/tools/run.py "$@" >> $LOG 2>&1
echo "rc $? end $(date -u +%FT%TZ)" >> $LOG
