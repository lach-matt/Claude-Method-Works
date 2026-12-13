#!/bin/bash
W=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpcpf2
cd $W
j() { local log=$1; shift; ./job.sh $log 3000 "$@"; local rc=$?; echo "$(date -u +%FT%TZ) $log rc $rc"; }
j logs/axisplus.log python3 vm.py scripts/axisplus.py pilot/tB2b res/split_m0.json res/axisplus.json 10.2,7.35,16,11
j logs/frozen_quick.log python3 cpfmod2_p1A/code/cpfself2.py quick
echo "$(date -u +%FT%TZ) chain3 done"
