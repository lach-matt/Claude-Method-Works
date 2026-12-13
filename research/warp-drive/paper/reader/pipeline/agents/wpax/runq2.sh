#!/bin/bash
# WP-AX precision queue: each argument "SEED DOM QMIN KM KA AC TAG [VWIN [KAJ]]" (AC, VWIN, KAJ '-' = none); one job at a time
# through job.sh (FLOAT study).
S=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad
W=$S/wpax/wpfx; J=$S/wpax/job.sh; V=$S/wpax/run/vm.py; L=$S/wpax/logs/wpfx.log
cd $W || exit 1
for c in "$@"; do
  set -- $c
  [ -f out/wpfrun_s$1_$2$7.json ] && continue
  ac=$6; [ "$ac" = "-" ] && ac=""
  vw=${8:--}; [ "$vw" = "-" ] && vw=""
  kj=${9:--}; [ "$kj" = "-" ] && kj=""
  WPF_NODES=0 WPF_QMIN=$3 WPAX_KM=$4 WPAX_KA=$5 WPAX_AC=$ac WPAX_TAG=$7 WPAX_VWIN=$vw WPAX_KAJ=$kj bash $J $L 2900 python3 $V wpfrun.py $1 $2 > out/wpfrun_s$1_$2$7.out 2>&1
done
echo "$(date -u +%FT%TZ) runq done: $*" >> $L
