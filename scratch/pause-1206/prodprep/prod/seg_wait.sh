#!/bin/bash
# PROD-PREP: a tracked wait for a running segment (keeps the session busy while it computes): polls its log every
# minute, prints progress (cells done of the segment), and when "segment S done" appears runs seg_finish.sh S.  Exits
# if the process dies without finishing (then rerun seg_launch.sh S, which resumes).  usage: seg_wait.sh [S] [MAXMIN]
P=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/prodprep
S=${1:-0}; SS=$(printf %02d $S); MAXMIN=${2:-95}; RUN=${RUN:-$P/run_s1A}
NCELL=(480 240 120 60 30 30)
for ((m = 0; m < MAXMIN; m++)); do
  if grep -qs "segment $S done" $RUN/seg_$SS.log; then exec $P/prod/seg_finish.sh $S; fi
  pid=$(cat $RUN/seg_$SS.pid 2>/dev/null); kill -0 $pid 2>/dev/null || { echo "segment $S: process $pid not running and not done; rerun seg_launch.sh $S"; exit 1; }
  [ $((m % 10)) -eq 0 ] && echo "$(date -u +%T) segment $S: $(ls $RUN/out/seg_$SS/cell_*.bin 2>/dev/null | wc -l) of ${NCELL[$S]} cells"
  sleep 60
done
echo "still running after $MAXMIN minutes; rerun seg_wait.sh $S"
