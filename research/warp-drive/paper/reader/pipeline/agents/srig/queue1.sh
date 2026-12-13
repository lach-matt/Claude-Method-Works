#!/bin/sh
# S-RIG experiment E0-E2: the D_A strip [-2.188,-2] the grid misses (Lobatto u-nodes), at nice 19, one job at a time
cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/srig
G0V_NWD=0.5 G0V_SUF=_w5chk ./runS.sh 1 4 -2.0 H 1e-5
G0V_NWD=0.5 G0V_SUF=_w5strip ./runS.sh 1 4 -2.0228 H 1e-5
G0V_NWD=0.5 G0V_SUF=_w5strip ./runS.sh 2 4 -2.0228 H 3e-5
echo "$(date +%T) queue1 done" >> runs.done
