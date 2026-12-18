#!/bin/bash
# after q10: addq part B, the selftest again (reality control), the anisotropy runs with both bounds recorded
cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpcpf
while pgrep -f "q10.sh" > /dev/null; do sleep 10; done
./addqB.sh
./job.sh logs/self2.log 1800 python3 addq/vm.py code/cpfself.py
B="10,10,10;12,10,10;10,12,10;10,10,12;12,12,12"
./job.sh logs/aniso2.log 1200 python3 code/aniso.py val/an2_ev.json 1 "-0.3005160093307495,-0.984375,-0.5" "$B"
./job.sh logs/aniso2.log 1200 python3 code/aniso.py val/an2_2S.json 2 "-0.6617149710655212,0.6209999918937683,-0.5" "$B"
echo "$(date -u +%FT%TZ) q11 done" >> logs/q11.log
