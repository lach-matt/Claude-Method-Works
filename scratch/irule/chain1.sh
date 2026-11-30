#!/bin/bash
cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/irule/pilot
nice -n 19 /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/irule/build/pilotin p1.cfg p1ref.in 1 > pilotin_ref.log 2>&1
RULE_PILOT_E=pilotE.bin nice -n 19 /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/irule/build/rule pilotcell p1ref.in 200 compat > mine200_compat_injected.out 2>&1
cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/irule
rm -rf tP64 tP200
nice -n 19 build/rule cells cfg/tP64.cfg out=tP64 > tP64.log 2>&1
nice -n 19 build/rule cells cfg/tP200.cfg out=tP200 > tP200.log 2>&1
echo done > chain1.done
