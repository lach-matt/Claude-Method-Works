#!/bin/bash
# W-L2 chain 7 (started after chain 6): the proved W on V0x at both leaves; lever (d) alone on W-DEC's setting at both
# leaves (first query); the V0x finals now with covq (chain 8: V0 again with covq, then H)
W=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wl2
bash $W/job.sh W_ad_wpf_V0x 40 python3 $W/code/wdrun2.py $W/code/out/var1_ad_wpf_V0x.json
bash $W/job.sh W_ad_wpe_V0x 40 python3 $W/code/wdrun2.py $W/code/out/var1_ad_wpe_V0x.json
bash $W/job.sh W_d_wpf 20 python3 $W/code/wdrun2.py $W/code/out/var1_d_wpf.json
bash $W/job.sh W_d_rc7cr 20 python3 $W/code/wdrun2.py $W/code/out/var1_d_rc7cr.json
echo "$(date +%T) chain7 done" >> $W/logs/jobs.done
