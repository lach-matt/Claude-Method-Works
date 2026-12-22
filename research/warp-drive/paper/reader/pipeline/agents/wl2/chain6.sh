#!/bin/bash
# W-L2 chain 6: after chain 5, the proved W on WPE-K's V0 at the present pin's leaf (= V0's rule row) and at WPE's leaf
W=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wl2
while pgrep -f "chain5.sh" > /dev/null; do sleep 20; done
bash $W/job.sh W_ad_wpf_V0 45 python3 $W/code/wdrun2.py $W/code/out/var1_ad_wpf_V0.json
bash $W/job.sh W_ad_wpe_V0 45 python3 $W/code/wdrun2.py $W/code/out/var1_ad_wpe_V0.json
echo "$(date +%T) chain6 done" >> $W/logs/jobs.done
