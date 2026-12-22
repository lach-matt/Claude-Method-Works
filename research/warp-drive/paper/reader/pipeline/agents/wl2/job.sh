#!/bin/bash
# W-L2 job wrapper: job.sh NAME TIMEOUT_MIN cmd args...   (one job at a time; brief's rules)
echo 10 > /proc/self/autogroup; echo 800 > /proc/self/oom_score_adj
NAME=$1; TMO=$2; shift 2
S=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wl2
LOG=$S/logs/$NAME.log
AV=$(free -m | awk '/^Mem:/{print $7}')
if [ "$AV" -le 4000 ]; then echo "$(date +%T) REFUSED $NAME: available $AV MB" | tee -a $S/logs/jobs.done; exit 3; fi
[ "$TMO" -lt 100 ] || { echo "timeout must be < 100 min"; exit 4; }
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
echo "$(date +%T) start $NAME avail $AV: $*" | tee -a $S/logs/jobs.done > $LOG
timeout ${TMO}m nice -n 19 python3 $S/rusage.py "$@" >> $LOG 2>&1
RC=$?
echo "$(date +%T) end $NAME rc $RC $(grep '^TIME' $LOG | tail -1)" | tee -a $S/logs/jobs.done
