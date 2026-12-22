#!/bin/bash
# chart j = 2 (v in [1.96, 3.50]) on the production background, p1A's level-0 plan for element (2, 2) (a copy in res/):
# the band [3, 3.6) has its own budget (1.30 %).  after followup.sh.
W=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpcpf2
cd $W
until grep -q "followup done" logs/followup_q.log 2>/dev/null; do sleep 20; done
export SPLITMEAS_L0=res/p1A_L00.npz SPLITMEAS_ELEM=2,2
for SG in 0.6658 0.8998; do
  ./job.sh logs/split_m0_j2_$SG.log 3000 python3 vm.py scripts/splitmeas.py pilot/tB2b res/split_m0_j2_$SG.json 0 "-0.999,-0.048,0.999" "1,1;4,1" 0.7442 5 9 $SG
  echo "$(date -u +%FT%TZ) j2 sigma $SG rc $?"
done
echo "$(date -u +%FT%TZ) followup2 done"
