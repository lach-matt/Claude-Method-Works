#!/bin/bash
# usage: job.sh NAME cmd...   (job rules: autogroup, oom, nice 19, 1 thread, no bytecode; free -m check)
echo 10 > /proc/self/autogroup; echo 800 > /proc/self/oom_score_adj;
S=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad
NAME=$1; shift
AV=$(free -m | awk '/^Mem:/{print $7}')
LOG=$S/rwl2/logs/$NAME.log
if [ "$AV" -le 4000 ]; then echo "$(date -u +%H:%M:%S) NOT STARTED $NAME avail $AV" >> $LOG; exit 3; fi
echo "$(date -u +%H:%M:%S) start $NAME avail $AV: $*" >> $LOG
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
TIMEFORMAT="TIME cpu_user %U cpu_sys %S wall %R"
{ time nice -n 19 "$@" >> $LOG 2>&1 ; } 2>> $LOG
RC=$?
echo "$(date -u +%H:%M:%S) end $NAME rc $RC" >> $LOG
