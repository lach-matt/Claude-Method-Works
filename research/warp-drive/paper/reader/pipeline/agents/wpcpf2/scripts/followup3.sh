#!/bin/bash
# the window: how fast the unsplit excess falls off above sigma = -1 (v = 1/2), chart j = 1, level-5 leaves of tB2b's
# element (2, 1), at the x leaves that were worst at v = 1/2.  after followup2.sh.
W=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpcpf2
cd $W
until grep -q "followup2 done" logs/followup2_q.log 2>/dev/null; do sleep 20; done
for SG in -0.990 -0.983 -0.970 -0.930 -0.850; do
  ./job.sh logs/split_m0_s$SG.log 3000 python3 vm.py scripts/splitmeas.py pilot/tB2b res/split_m0_s$SG.json 0 "-0.999,-0.5,-0.048,0.999" "1,1;4,1" 0.7442 5 9 $SG
  echo "$(date -u +%FT%TZ) sigma $SG rc $?"
done
echo "$(date -u +%FT%TZ) followup3 done"
