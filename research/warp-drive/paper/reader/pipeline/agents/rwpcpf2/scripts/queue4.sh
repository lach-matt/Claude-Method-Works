#!/bin/bash
# R-WP-CPF: after queue3: aniso at the store's leaf shapes at the x where the 2^-8 cube is loosest (t = 0.7442, x = 0.5
# and x = -0.046875; vv9: F_0_0 1.47 % and 1.44 % over the sampled max at 2^-8)
S=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad
W=$S/rwpcpf2; V=$W/w/addq/vm.py; C=$W/w/code; J=$W/job.sh
while pgrep -f "rwpcpf2/scripts/queue3.sh" > /dev/null; do sleep 10; done
cd $W/aniso && $J $W/logs/aniso_b.log 1800 python3 $V $C/aniso.py $W/aniso/leaf_b.json 1 0.7442479729652405,-0.984375,0.5 "7,8,9;7,9,9;7,10,9;7,11,9;8,10,9;7,10,10;10,10,10"
cd $W/aniso && $J $W/logs/aniso_c.log 1800 python3 $V $C/aniso.py $W/aniso/leaf_c.json 1 0.7442479729652405,-0.984375,-0.046875 "7,8,9;7,9,9;7,10,9;7,11,9;8,10,9;7,10,10;10,10,10"
echo "$(date -u +%FT%TZ) queue4 done" >> $W/logs/queue4.log
