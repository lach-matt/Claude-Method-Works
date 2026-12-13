#!/bin/sh
# SLAB-G: validation of S_F, S_M (4 cases), then the second dump chain, then the validation of r, eps, eps_M; one job at a time.
G=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/slabg
cd "$G" || exit 1
echo 10 > /proc/self/autogroup 2>/dev/null; echo 800 > /proc/self/oom_score_adj
echo "$(date +%T) master start" >> val.log
./runval.sh
cd ev && ./chainE.sh "2|-2.0|3e-05|0.01,1e-4,0.75,0.25,1" "1|-2.0|1e-05|0.03,3e-4,0.6875,0.2,1" "1|-1.1|1e-06|0.1,1e-3,0.75,0.65,1" "2|-1.1|3e-06|0.03,1e-4,0.875,0.45,1"; cd ..
SCRIPT=validate_r.py PFX=sgdump2 ./runval.sh
echo "$(date +%T) master done" >> val.log
