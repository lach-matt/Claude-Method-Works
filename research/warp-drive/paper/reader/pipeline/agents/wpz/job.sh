#!/bin/bash
# WP-Z job wrapper (copied from R-WP-CPL) (the brief's rules): autogroup 10, oom_score_adj 800, nice 19, one BLAS thread, no bytecode;
# refuses to start unless free -m shows more than 4,000 MB available.  usage: job.sh LOG TIMEOUT_S cmd...
echo 10 > /proc/self/autogroup; echo 800 > /proc/self/oom_score_adj
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
LOG=$1; TO=$2; shift 2
AV=$(free -m | awk '/^Mem:/ {print $7}')
if [ "$AV" -le 4000 ]; then echo "$(date -u +%FT%TZ) refused: $AV MB available" >> $LOG; exit 9; fi
echo "$(date -u +%FT%TZ) start ($AV MB available): $*" >> $LOG
timeout $TO nice -n 19 "$@" >> $LOG 2>&1; rc=$?
echo "$(date -u +%FT%TZ) end rc=$rc" >> $LOG
exit $rc
