#!/bin/sh
# SCOPE-H: wait for my chain (PID given) to end, then level-four ZS for seed 1 D_A and seed 2 D_A, one at a time.
G=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/scopeh
cd "$G" || exit 1
W=$1
while kill -0 "$W" 2>/dev/null; do sleep 20; done
for a in "1 -2.0 1e-05" "2 -2.0 3e-05"; do
  set -- $a
  echo "$(date +%T) started $1 4 $2 q_dDK $3 ZS (SH_ROT SH_SM SH_SMR SH_YCOL) levelJ $(md5sum levelJ.py | cut -c1-8)" >> runs.done
  G0V_ENV="SH_ROT=1 SH_SM=1 SH_SMR=1 SH_YCOL=1" G0V_SUF=_ZS timeout 1800 ./runJ.sh $1 4 $2 q_dDK $3
done
echo "$(date +%T) chainS4a done" >> runs.done
