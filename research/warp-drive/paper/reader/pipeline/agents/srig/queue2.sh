#!/bin/sh
# S-RIG experiment E3: sensitivity of the L4 targets to the growth model's continued orders (scale x2, x10), nice 19, after queue1
cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/srig
while ! grep -q 'queue1 done' runs.done 2>/dev/null; do sleep 20; done
SCL=2 G0V_NWD=0.5 G0V_SUF=_w5g2 ./runS2.sh 1 4 -2.0 H 1e-5
SCL=10 G0V_NWD=0.5 G0V_SUF=_w5g10 ./runS2.sh 1 4 -2.0 H 1e-5
SCL=10 G0V_NWD=0.5 G0V_SUF=_w5g10 ./runS2.sh 2 4 -1.1 H 3e-6
echo "$(date +%T) queue2 done" >> runs.done
