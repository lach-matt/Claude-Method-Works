#!/bin/bash
# WP-Z: the fixed cplmod/cpl on a fresh copy of R-WP-CPL's s1x_clean fixture, under the store-like wpd.py (copied), then
# cplcheck and WP-CPL's selftest (R-WP-CPL's fixchain.sh, paths moved to S/wpz)
S=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad
X=$S/wpz/run; A=$S/wpz/addq; L=$S/wpz/logs/fixchain.log; J=$S/wpz/job.sh
M=$X/code/cplmod.py; MD5=$(md5sum $M | cut -d' ' -f1)
for pair in "cplc couplings" "cplb bulk" "cpl both"; do
  set -- $pair
  WPCPL_RUN=$X/pilot/s1x WPCPL_NAME=$1 bash $J $L 1200 python3 $X/vm.py $A/wpdlike/wpd.py addq $X/pilot/s1x $1 $M $2 || exit 1
  bash $J $L 600 python3 $X/code/cplcheck.py $X/pilot/s1x $1 $MD5 || exit 1
done
cd $X/code && bash $J $L 900 python3 $X/vm.py selftest.py
echo "$(date -u +%FT%TZ) fixchain done rc=$?" >> $L
