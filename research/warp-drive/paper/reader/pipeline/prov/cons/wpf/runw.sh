#!/bin/bash
# WP-Z: WPF's proved-parts W (wpfrun.py) with PORT-B's letter-free parts on the (u, v) weights (pb/wz.py), the four cases
# one after another with WPF's settings: nodes 1000 everywhere (the stage does not move W), WPF_QMIN 6 in D* as WPF ran it.
S=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad
W=$S/wpz/wpf; J=$S/wpz/job.sh; V=$S/wpz/run/vm.py; L=$S/wpz/logs/wpfrun.log
cd $W || exit 1
for c in "1 A 3" "2 A 3" "1 S 6" "2 S 6"; do
  set -- $c
  WPF_NODES=1000 WPF_QMIN=$3 bash $J $L 5700 python3 $V wpfrun.py $1 $2 > $W/out/wpfrun_s$1_$2.out 2>&1
done
echo "$(date -u +%FT%TZ) runw done" >> $L
