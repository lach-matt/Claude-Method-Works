#!/bin/bash
# R-WP-AX precision runs (FLOAT): each argument "SEED DOM QMIN KM KA TAG VWIN KAJ" ('-' = none); one at a time via job.sh
R=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rwpax
W=$R/wpfx; J=$R/job.sh; V=$R/run/vm.py; L=$R/logs/wpfx.log
cd $W || exit 1
for c in "$@"; do
  set -- $c
  [ -f out/wpfrun_s$1_$2$6.json ] && continue
  vw=$7; [ "$vw" = "-" ] && vw=""; kj=$8; [ "$kj" = "-" ] && kj=""
  WPF_NODES=0 WPF_QMIN=$3 WPAX_KM=$4 WPAX_KA=$5 WPAX_AC= WPAX_TAG=$6 WPAX_VWIN=$vw WPAX_KAJ=$kj bash $J $L 2900 python3 $V wpfrun.py $1 $2 > out/wpfrun_s$1_$2$6.out 2>&1
done
echo "$(date -u +%FT%TZ) runw done: $*" >> $L
