#!/bin/sh
# S-RIG E5: the price of an admissibility margin: rates x 1.02, x 1.05 (levelR.py = levelG.py + SRIG_RATE), L4, nice 19, after queue3
cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/srig
while ! grep -q 'queue3 done' runs.done 2>/dev/null; do sleep 20; done
SRIG_RATE=1.02 G0V_NWD=0.5 G0V_SUF=_w5r102 ./runR.sh 1 4 -2.0 H 1e-5
SRIG_RATE=1.05 G0V_NWD=0.5 G0V_SUF=_w5r105 ./runR.sh 1 4 -2.0 H 1e-5
SRIG_RATE=1.05 G0V_NWD=0.5 G0V_SUF=_w5r105 ./runR.sh 2 4 -1.1 H 3e-6
SRIG_RATE=1.05 G0V_NWD=0.5 G0V_SUF=_w5r105 ./runR.sh 2 4 -2.0 H 3e-5
echo "$(date +%T) queue4 done" >> runs.done
