#!/bin/sh
cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/p23n
for V in H q_c q_d q_a q_b; do
  echo "$(date +%T) started 1 6 -2.0 $V" >> runs.done
  G0V_NWD=0.5 G0V_SUF=_w5 sh runH.sh 1 6 -2.0 $V 3e-05,1e-05,3e-06
done
