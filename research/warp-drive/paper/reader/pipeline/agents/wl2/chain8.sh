#!/bin/bash
# W-L2 chain 8 (after chain 7): the proved W on V0 at both leaves, now with covq; then the joint run's spec and H on every case
W=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wl2
bash $W/job.sh W_ad_wpf_V0 45 python3 $W/code/wdrun2.py $W/code/out/var1_ad_wpf_V0.json
bash $W/job.sh W_ad_wpe_V0 45 python3 $W/code/wdrun2.py $W/code/out/var1_ad_wpe_V0.json
bash $W/job.sh H_spec 5 python3 $W/h/mkspec.py $W/h/spec_final.json
bash $W/job.sh H_final 10 python3 $W/h/jointH.py $W/h/spec_final.json $W/h/out_final.json
echo "$(date +%T) chain8 done" >> $W/logs/jobs.done
