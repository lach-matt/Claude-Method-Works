#!/bin/bash
# final runs with the fixed wpd.py (R-WP-D, 1477e3e6), one at a time: addq couplings / bulk / both on s1x, s2, tB2 (prod),
# bulk on mock, cplcheck after each, the pilot-cell check, the selftest (prodtest.py, which does not use cplmod, ran before)
W=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpcpl
echo 10 > /proc/self/autogroup; echo 800 > /proc/self/oom_score_adj
L=$W/logs/final; mkdir -p $L
MD5=$(md5sum $W/code/cplmod.py | cut -d' ' -f1)
for run in s1x s2 tB2; do
  for pair in "cplc couplings" "cplb bulk" "cpl both"; do
    set -- $pair
    WPCPL_RUN=$W/pilot/$run WPCPL_NAME=$1 $W/job.sh $L/${run}_$1.log 1800 python3 $W/vm.py $W/wpd.py addq $W/pilot/$run $1 $W/code/cplmod.py $2
    $W/job.sh $L/${run}_$1.log 600 python3 $W/code/cplcheck.py $W/pilot/$run $1 $MD5
  done
done
WPCPL_RUN=$W/pilot/mock WPCPL_NAME=cplb $W/job.sh $L/mock_cplb.log 900 python3 $W/vm.py $W/wpd.py addq $W/pilot/mock cplb $W/code/cplmod.py bulk
$W/job.sh $L/mock_cplb.log 600 python3 $W/code/cplcheck.py $W/pilot/mock cplb $MD5
$W/job.sh $L/val936.log 600 python3 $W/code/val936.py
cd $W/code && $W/job.sh $L/selftest.log 1800 python3 $W/vm.py selftest.py
echo "$(date -u +%FT%TZ) chain done" >> $L/chain.log
