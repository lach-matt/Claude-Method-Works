#!/bin/bash
# W-L2 chain 2: after chain 1, the leafown selftest, then the RC7cr rate check (WPE_PHI = WPE's evaluator-rate npz; the run
# prints how far those rates are from its own and exits after rays + LPs)
W=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wl2
while pgrep -f "chain1.sh" > /dev/null; do sleep 20; done
cd $W/code && bash $W/job.sh self_leafown 20 python3 $W/code/wdself4.py leafown
bash $W/job.sh RW0 20 sh $W/ev7/rc7w.sh RW0 0.75 0.99 "WPE_PHI=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpe/r1/phi_1A_ev.npz WL2_RATEEXIT=1"
echo "$(date +%T) chain2 done" >> $W/logs/jobs.done
