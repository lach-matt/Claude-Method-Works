#!/bin/sh
# SCOPE-H: wait for my own level-four run (PID given) to end, then the four level-six Z1 runs, one at a time.
G=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/scopeh
cd "$G" || exit 1
W=$1
while kill -0 "$W" 2>/dev/null; do sleep 20; done
for a in "1 -2.0 1e-05" "2 -2.0 3e-05" "1 -1.1 1e-06" "2 -1.1 3e-06"; do
  set -- $a
  echo "$(date +%T) started $1 6 $2 q_dDK $3 Z (SH_ROT) levelJ $(md5sum levelJ.py | cut -c1-8) runJ sb+nw0.5" >> runs.done
  G0V_ENV="SH_ROT=1" G0V_SUF=_Z timeout 1800 ./runJ.sh $1 6 $2 q_dDK $3
done
echo "$(date +%T) chainZ6 done" >> runs.done
