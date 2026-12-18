#!/bin/sh
# S-RIG E4: bracket of the D_A strip [-2.0228,-2]: the next node -1.880 (u* -1.88) at s1 and s2, L4, nice 19; then prototype P2
cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/srig
while ! grep -q 'queue2 done' runs.done 2>/dev/null; do sleep 20; done
G0V_NWD=0.5 G0V_SUF=_w5n188 ./runS.sh 1 4 -1.88 H 3e-5,1e-5,3e-6
echo "$(date +%T) queue3 done" >> runs.done
