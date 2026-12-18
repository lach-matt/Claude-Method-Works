#!/bin/sh
# WPE-K: one job through jr.py, with the rules' preamble.  usage: job.sh TAG LOGFILE CMD ARGS...
echo 10 > /proc/self/autogroup 2>/dev/null; echo 800 > /proc/self/oom_score_adj
W=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rwpek/code; cd $W || exit 1
TAG=$1; LOG=$2; shift 2
OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 nice -n 19 python3 -I $W/jr.py $TAG --log $LOG -- "$@"
