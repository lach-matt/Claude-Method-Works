#!/bin/bash
# WP-Z: one case of WPF's proved-parts W on the (u, v) weights.  usage: runw1.sh SEED DOM QMIN   (nodes 1000)
S=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad
W=$S/wpz/wpf; cd $W || exit 1
WPF_NODES=1000 WPF_QMIN=$3 bash $S/wpz/job.sh $S/wpz/logs/wpfrun.log 5700 python3 $S/wpz/run/vm.py wpfrun.py $1 $2
