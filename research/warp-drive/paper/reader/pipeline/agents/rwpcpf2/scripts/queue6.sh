#!/bin/bash
# R-WP-CPF: aniso at the store's real maxlev-5 leaf shape (half-widths 2^-7.43 in t, 2^-9 in x) and a level-4 leaf
# (2^-6.43, 2^-8), with sigma split, at the x where sigma alone stalls at t = 2^-7 (x = -0.046875)
S=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad
W=$S/rwpcpf2; V=$W/w/addq/vm.py; C=$W/w/code; J=$W/job.sh
while pgrep -f "rwpcpf2/scripts/queue5.sh" > /dev/null; do sleep 10; done
cd $W/aniso && CPF_CODE=$C $J $W/logs/aniso_d.log 1800 python3 $V $W/scripts/anisof.py $W/aniso/leaf_d.json 1 0.7442479729652405,-0.984375,-0.046875 "7.43,8.27,9;7.43,9.27,9;7.43,10.27,9;7.43,11.27,9;6.43,10.27,8;6.43,12,8;6.43,10.27,9"
echo "$(date -u +%FT%TZ) queue6 done" >> $W/logs/queue6.log
