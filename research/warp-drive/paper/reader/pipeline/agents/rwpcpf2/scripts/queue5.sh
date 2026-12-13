#!/bin/bash
S=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad
W=$S/rwpcpf2; V=$W/w/addq/vm.py; C=$W/w/code; J=$W/job.sh
while pgrep -f "rwpcpf2/scripts/queue4.sh" > /dev/null; do sleep 10; done
mkdir -p $W/contctl; cd $W/contctl && $J $W/logs/contctl.log 1800 python3 $V $W/scripts/contctl.py $C $W/contctl/contctl.json
echo "$(date -u +%FT%TZ) queue5 done" >> $W/logs/queue5.log
