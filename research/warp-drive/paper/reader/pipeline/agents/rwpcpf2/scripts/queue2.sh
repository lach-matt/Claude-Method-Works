#!/bin/bash
# R-WP-CPF: after modtest: cell 936 floats, aniso at the store's leaf shapes near v = 1/2, route vs recursion at m <= 1
S=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad
W=$S/rwpcpf2; V=$W/w/addq/vm.py; C=$W/w/code; J=$W/job.sh
while pgrep -f "rwpcpf2/scripts/modtest.sh" > /dev/null; do sleep 10; done
mkdir -p $W/c936 $W/aniso $W/route
cd $W/c936 && $J $W/logs/c936.log 1800 python3 $V $W/scripts/c936.py $C $W/c936/c936.json
cd $W/aniso && $J $W/logs/aniso.log 1800 python3 $V $C/aniso.py $W/aniso/leaf.json 1 -0.3005160093307495,-0.984375,-0.5 "7,8,9;7,9,9;7,10,9;8,10,9;7,11,9"
cd $W/route && $J $W/logs/route.log 1800 python3 $V $C/t3.py 1 -0.0625,-0.3125,-0.9375 12 1 cmp
echo "$(date -u +%FT%TZ) queue2 done" >> $W/logs/queue2.log
