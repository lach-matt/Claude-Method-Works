#!/bin/sh
# P-GRD24 chain A: own autogroup at nice 10; one job at a time (each at nice 19 via runI.sh)
echo 10 > /proc/self/autogroup
cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/p24n
for C in "1 6 -2.0 q_d 3e-05,1e-05,3e-06" "1 6 -2.0 q_dDK 3e-05,1e-05,3e-06" "2 6 -2.0 q_dDK 0.0001,3e-05,1e-05" "1 4 -2.0 q_dDK 3e-05,1e-05,3e-06" "2 4 -2.0 q_dDK 0.0001,3e-05,1e-05"; do
  set -- $C
  if [ "$2" = 6 ]; then SBG=1e-3,3e-4,1e-4,1e-6; else SBG=0.01,1e-3,3e-4,1e-4,1e-6; fi
  echo "$(date +%T) started $1 $2 $3 $4 sbw" >> runs.done
  G0V_SB=$SBG G0V_NWD=0.5 G0V_SUF=_w5s sh runI.sh $1 $2 $3 $4 $5
done
echo "$(date +%T) chainA done" >> runs.done
