#!/bin/sh
echo 10 > /proc/self/autogroup
cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/p23n
for C in "2 -2.0 0.0001,3e-05,1e-05" "1 -1.1 3e-06,1e-06,3e-07" "2 -1.1 3e-05,1e-05,3e-06,1e-06"; do
  set -- $C
  echo "$(date +%T) started $1 4 $2 q_d sbw" >> runs.done
  G0V_SB=0.01,1e-3,3e-4,1e-4,1e-6 G0V_NWD=0.5 G0V_SUF=_w5s sh runH.sh $1 4 $2 q_d $3
done
