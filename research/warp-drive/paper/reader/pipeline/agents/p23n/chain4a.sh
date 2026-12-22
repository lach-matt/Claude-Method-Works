#!/bin/sh
echo 10 > /proc/self/autogroup
cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/p23n
while ps -p 25966 >/dev/null 2>&1; do sleep 10; done
echo "$(date +%T) started 2 6 -1.1 q_d sbw" >> runs.done
G0V_SB=1e-3,3e-4,1e-4,1e-6 G0V_NWD=0.5 G0V_SUF=_w5s sh runH.sh 2 6 -1.1 q_d 1e-05,3e-06,1e-06
echo "$(date +%T) started 1 4 -2.0 q_d sbw" >> runs.done
G0V_SB=0.01,1e-3,3e-4,1e-4,1e-6 G0V_NWD=0.5 G0V_SUF=_w5s sh runH.sh 1 4 -2.0 q_d 3e-05,1e-05,3e-06
