#!/bin/bash
# WP-F2 job wrapper: the brief's job rules; usage: job.sh LOG TIMEOUT_S cmd...
LOG="$1"; TO="$2"; shift 2
echo 10 > /proc/self/autogroup; echo 800 > /proc/self/oom_score_adj; ulimit -v 2500000
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
AV=$(free -m | awk '/^Mem:/{print $7}')
if [ "$AV" -le 4000 ]; then echo "REFUSED: free -m available $AV MB <= 4000" | tee -a "$LOG"; exit 9; fi
echo "start $(date -u +%FT%TZ) avail ${AV}MB: $*" >> "$LOG"
timeout "$TO" nice -n 19 python3 /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpf2/code/jobrun.py "$@" >> "$LOG" 2>&1
rc=$?
echo "end $(date -u +%FT%TZ) rc=$rc" >> "$LOG"
exit $rc
