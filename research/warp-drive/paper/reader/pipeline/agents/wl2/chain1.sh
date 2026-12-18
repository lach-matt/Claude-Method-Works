#!/bin/bash
# W-L2 chain 1: wait for J1_wpf to end, then the two evaluator runs (one at a time)
W=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wl2
while pgrep -f "var_J1_wpf.json" > /dev/null; do sleep 20; done
bash $W/job.sh EVX 60 sh $W/ev/run1.sh 1 -2.0 1e-05 0.6875 0.03 3e-4 0.99 WB0x "WL2_XROWS=1"
bash $W/job.sh EVXc 60 sh $W/ev/run1.sh 1 -2.0 1e-05 0.6875 0.03 3e-4 0.99 WR1x "WL2_XROWS=1 WPE_PHI=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpe/r1/phi_1A_c2p.npz WPE_PHIMODE=tau"
echo "$(date +%T) chain1 done" >> $W/logs/jobs.done
