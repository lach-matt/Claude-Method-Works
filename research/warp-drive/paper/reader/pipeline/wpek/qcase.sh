#!/bin/sh
# WPE-K: the whole pipeline for one case, one job at a time.  usage: qcase.sh CASE SPEC
echo 10 > /proc/self/autogroup 2>/dev/null; echo 800 > /proc/self/oom_score_adj
cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpek || exit 1
C=$1; SP=$2; ST=${3:-all}
B="r/cov_${C}_cand_${C}_${SP}_x1.npz"
if [ "$ST" != ev ]; then
[ -f "r/cand_${C}_$SP.npz" ] || ./job.sh cand_$C out/cand.log python3 cand.py $C "$SP"
[ -f "r/cand_${C}_$SP.npz" ] || { echo "$(date '+%m-%d %T') qcase $C: no candidate, stop" >> jobs.log; exit 2; }
./job.sh an7_$C out/an7.log python3 an7.py $C 4 "r/cand_${C}_$SP.npz" lin,geo,cubv,cub "$SP"
./job.sh cov_$C out/cov.log python3 r2cover.py $C "r/cand_${C}_$SP.npz" 1.0 --dmax 12
F=$(python3 -c "import json,sys; d=json.load(open(sys.argv[1])); print(d['fail'])" "out/cov_${C}_cand_${C}_${SP}_x1.json")
[ "$F" = 0 ] || { echo "$(date '+%m-%d %T') qcase $C: cover failed ($F cells), stop" >> jobs.log; exit 2; }
./job.sh r2_${C}_V0 out/r2.log python3 r2check.py $C "$B" own chol
./job.sh r2_${C}_V0u out/r2.log python3 r2check.py $C "$B" d1,d2,pt8
./job.sh r2_${C}_V0x out/r2.log python3 r2check.py $C "$B" own 1.01
./job.sh r2_${C}_R1pt out/r2.log python3 r2check.py $C wpe:t pt8
./job.sh mkphi_$C out/mkphi.log python3 mkphi.py $C "$B" r/phi_${C}_V0.npz 1.0
./job.sh mkphix_$C out/mkphi.log python3 mkphi.py $C "$B" r/phi_${C}_V0x.npz 1.01
echo "$(date '+%m-%d %T') qcase $C prep done" >> jobs.log
fi
[ "$ST" = prep ] && exit 0
cd ev || exit 1
./evq.sh V0 "/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpek/r/phi_%c_V0.npz" $C
./evq.sh V0x "/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpek/r/phi_%c_V0x.npz" $C
echo "$(date '+%m-%d %T') qcase $C done" >> /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpek/jobs.log
