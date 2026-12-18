#!/bin/bash
# R-WP-CPL: the fixed module on a fresh copy of the s1x fixture, under a store-like wpd.py, then cplcheck and the fixed selftest
X=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rwpcpl/fixrun; A=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rwpcpl/addq; L=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rwpcpl/logs/fixchain.log
M=$X/code/cplmod.py; MD5=$(md5sum $M | cut -d' ' -f1)
for pair in "cplc couplings" "cplb bulk" "cpl both"; do
  set -- $pair
  WPCPL_RUN=$X/pilot/s1x WPCPL_NAME=$1 bash /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rwpcpl/orig/job.sh $L 1200 python3 $A/trace.py $A/wpdlike/wpd.py addq $X/pilot/s1x $1 $M $2
  WPCPL_RUN=$X/pilot/s1x WPCPL_NAME=$1 bash /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rwpcpl/orig/job.sh $L 600 python3 $A/wpdlike/wpd.py addq $X/pilot/s1x $1 $M $2
  bash /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rwpcpl/orig/job.sh $L 600 python3 $X/code/cplcheck.py $X/pilot/s1x $1 $MD5
done
cd $X/code && bash /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rwpcpl/orig/job.sh $L 900 python3 $X/vm.py selftest.py
echo "$(date -u +%FT%TZ) fixchain done" >> $L
