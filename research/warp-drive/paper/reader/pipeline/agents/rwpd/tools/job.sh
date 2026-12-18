#!/bin/bash
# R-WP-D job wrapper: autogroup 10, oom 800, nice 19, 1 thread, no bytecode; refuses unless > 4000 MB available.
echo 10 > /proc/self/autogroup; echo 800 > /proc/self/oom_score_adj
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
LOG=$1; TO=$2; shift 2
AV=$(free -m | awk '/^Mem:/ {print $7}')
if [ "$AV" -le 4000 ]; then echo "$(date -u +%FT%TZ) refused: $AV MB available" >> $LOG; exit 9; fi
echo "$(date -u +%FT%TZ) start ($AV MB available): $*" >> $LOG
timeout $TO nice -n 19 python3 /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rwpd/tools/rus.py "$@" >> $LOG 2>&1; rc=$?
echo "$(date -u +%FT%TZ) end rc=$rc" >> $LOG
