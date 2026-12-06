#!/bin/bash
cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/irule
# wait until chain1 reaches its last job (tP200), then stop that job (it is rerun below with the norm trace)
until grep -q "seg 0 diag" tP64.log 2>/dev/null; do sleep 20; done
until pgrep -f "rule cells cfg/tP200.cfg" > /dev/null; do sleep 5; done
P1=$(pgrep -f "chain1.sh"); P2=$(pgrep -f "rule cells cfg/tP200.cfg"); kill $P1; kill $P2; echo "stopped chain1 $P1 and its tP200 $P2" > chain2.log
cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/irule/pilot && nice -n 19 /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/irule/build/pilotin p1i0.cfg p1ref0.in 1 > pilotin_ref0.log 2>&1
cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/irule && rm -rf tP200 tP160_80
RULE_NORMS=1 nice -n 19 build/rule cells cfg/tP200.cfg out=tP200 > tP200.log 2>&1
RULE_NORMS=1 nice -n 19 build/rule cells cfg/tP160_80.cfg out=tP160_80 > tP160_80.log 2>&1
mkdir -p segt && cd segt && nice -n 19 /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/irule/src/tests/segtests.sh /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/irule/build /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/irule/src/cfg > ../segtests.log 2>&1
cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/irule && nice -n 19 python3 src/tests/t_resample.py /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/irule/build src/cfg/tS3.cfg > t_resample.log 2>&1
echo done >> chain2.log
