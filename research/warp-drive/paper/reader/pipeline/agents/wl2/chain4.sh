#!/bin/bash
# W-L2 chain 4: after chain 3, the old-setting check (W-DEC's z0cbR switches: first query and one REF step, which must
# equal R-W-DEC's fixed figures to the last bit), then levers (a) and (b) alone at RC7cr's leaf
W=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wl2
while pgrep -f "chain3.sh" > /dev/null; do sleep 20; done
bash $W/job.sh W_z0cb_chk 25 python3 $W/code/wdrun2.py $W/code/out/var1_z0cb_chk.json
bash $W/job.sh W_a_rc7cr 35 python3 $W/code/wdrun2.py $W/code/out/var1_a_rc7cr.json
bash $W/job.sh W_b_rc7cr 30 python3 $W/code/wdrun2.py $W/code/out/var1_b_rc7cr.json
echo "$(date +%T) chain4 done" >> $W/logs/jobs.done
