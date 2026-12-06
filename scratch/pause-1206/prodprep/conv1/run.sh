#!/bin/bash
echo 10 > /proc/self/autogroup; echo 800 > /proc/self/oom_score_adj
P=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/prodprep
cd $P/conv1
for t in T2 T1; do
  echo "$(date -u +%FT%TZ) start $t" >> run.log
  nice -n 5 $P/run_s1A/build/rule run $t.cfg 1 out=$P/conv1/out_$t threads=2 batch=2 ckpt_minutes=30 > $t.log 2>&1
  echo "$(date -u +%FT%TZ) end $t rc=$?" >> run.log
done
echo DONE >> run.log
