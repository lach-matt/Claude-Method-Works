#!/bin/sh
# L4 q_c, widened s_flat grid; waits for chain3
echo 10 > /proc/self/autogroup
cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/p23n
while pgrep -f "chain[123].sh" >/dev/null; do sleep 10; done
for C in "1 -2.0 3e-05,1e-05,3e-06" "2 -2.0 0.0001,3e-05,1e-05" "1 -1.1 3e-06,1e-06,3e-07" "2 -1.1 3e-05,1e-05,3e-06,1e-06"; do
  set -- $C
  for V in q_c; do
    echo "$(date +%T) started $1 4 $2 $V sbw" >> runs.done
    G0V_SB=0.01,1e-3,3e-4,1e-4,1e-6 G0V_NWD=0.5 G0V_SUF=_w5s sh runH.sh $1 4 $2 $V $3
  done
done
