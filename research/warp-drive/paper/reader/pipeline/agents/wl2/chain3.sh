#!/bin/bash
# W-L2 chain 3: after chain 2, the zeta1 cell diagnostic (FLOAT) and ab_wpf (FAM1 + O2 zeta1, REF, no covq)
W=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wl2
while pgrep -f "chain2.sh" > /dev/null; do sleep 20; done
cd $W/code && bash $W/job.sh zcell_wpf 20 python3 $W/code/wdzcell.py wpf zeta1_ev_lJ.npz zeta1_o2_wpf.npz
bash $W/job.sh W_ab_wpf 70 python3 $W/code/wdrun2.py $W/code/out/var1_ab_wpf.json
echo "$(date +%T) chain3 done" >> $W/logs/jobs.done
