#!/bin/bash
# R-WP-Z: WP-CPL's chain on the fixed module, all three extras by the new module, on a fresh copy of R-WP-CPL's
# s1x_clean (rwpz/run/pilot/s1x_new), store-like wpd.py from rwpz/addq; then cplcheck x3 and WP-CPL's selftest on it.
S=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad
X=$S/rwpz/run; A=$S/rwpz/addq; L=$S/rwpz/logs/fixchain_new.log; J=$S/rwpz/job.sh; F=$X/pilot/s1x_new
M=$X/code/cplmod.py; MD5=$(md5sum $M | cut -d' ' -f1); echo "module md5 $MD5" >> $L
for pair in "cplc couplings" "cplb bulk" "cpl both"; do
  set -- $pair
  WPCPL_RUN=$F WPCPL_NAME=$1 bash $J $L 1500 python3 $X/vm.py $A/wpdlike/wpd.py addq $F $1 $M $2 || exit 1
  bash $J $L 600 python3 $X/code/cplcheck.py $F $1 $MD5 || exit 1
done
cd $X/code && bash $J $L 900 python3 $X/vm.py selftest.py --fixture $F
echo "$(date -u +%FT%TZ) fixchain done rc=$?" >> $L
