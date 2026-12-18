#!/bin/sh
# (2, D*) validation, then the refined quadratures T for all four cases (retroT.py), one job at a time
cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/slabg || exit 1
echo 10 > /proc/self/autogroup 2>/dev/null; echo 800 > /proc/self/oom_score_adj
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
CASES="2|-1.1|mu3e-06_t0.00128916" MIX=0.2 SMKMAX=200 TMO=2900 ./runvalW.sh
for c in "s1_-2.0_mu1e-05_t0.00561258" "s2_-2.0_mu3e-05_t0.00187086" "s1_-1.1_mu1e-06_t0.0042972" "s2_-1.1_mu3e-06_t0.00128916"; do
  D=$(ls ev/sgdump_${c}_*.npz | head -1); J=$(basename $D .npz)_valw.json
  [ -f "$J" ] || continue
  while :; do AV=$(free -m | awk '/^Mem:/{print $7}'); [ "$AV" -gt 4000 ] && break; sleep 60; done
  echo "$(date +%T) retroT $c" >> val.log
  timeout 600 nice -n 19 python3 -u retroT.py "$D" "$J" > "retroT_${c%%_mu*}.log" 2>&1
  echo "$(date +%T) retroT $c rc $?" >> val.log
done
echo "$(date +%T) runB done" >> val.log
