#!/bin/bash
R=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rwpdn1/repro
cd $R/code
for t in "ghat_selftest:python3 ghat.py --selftest" "b6_selftest:python3 $R/code/b6.py --selftest" "dev_selftest:python3 $R/code/dev_selftest.py" "b7_selftest:python3 $R/code/b7.py --selftest"; do
  n=${t%%:*}; c=${t#*:}
  bash $R/code/job.sh 30 $R/out/$n.log $c; echo "$n rc=$?" >> $R/out/selftests.status
done
echo done >> $R/out/selftests.status
