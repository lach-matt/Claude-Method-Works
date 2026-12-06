#!/bin/bash
# Coordinator's watcher (2026-12-05): when segment 0 (PID 375) ends, check and push it (with the element file), then
# start segment 1 beside s1C_r at the settings of segment 0 (threads 2, batch 2, autogroup nice 10). Gated: segment 1
# starts only if seg_finish.sh succeeds.
P=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/prodprep
L=$P/run_s1A/auto_0to1.log
echo "$(date -u +%FT%TZ) watching PID 375" >> $L
while kill -0 375 2>/dev/null && tr '\0' ' ' < /proc/375/cmdline | grep -q 'rule run'; do sleep 30; done
sleep 10
echo "$(date -u +%FT%TZ) PID 375 gone; tail of seg_00.log:" >> $L; tail -3 $P/run_s1A/seg_00.log >> $L
cd $P/prod
if PUSH_ELEM=1 ./seg_finish.sh 0 >> $L 2>&1; then
  echo "$(date -u +%FT%TZ) seg_finish 0 ok; launching segment 1" >> $L
  FORCE=1 THREADS=2 BATCH=2 ./seg_launch.sh 1 >> $L 2>&1
  echo "$(date -u +%FT%TZ) seg_launch 1 rc=$?" >> $L
else
  echo "$(date -u +%FT%TZ) seg_finish 0 FAILED (rc=$?); segment 1 not started" >> $L
fi
