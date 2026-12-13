#!/bin/sh
cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/slabg || exit 1
echo 10 > /proc/self/autogroup 2>/dev/null; echo 800 > /proc/self/oom_score_adj
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
for c in "s1_-2.0_mu1e-05_t0.00561258" "s2_-2.0_mu3e-05_t0.00187086" "s1_-1.1_mu1e-06_t0.0042972" "s2_-1.1_mu3e-06_t0.00128916"; do
  D=$(ls ev/sgdump_${c}_*.npz | head -1); J=$(basename $D .npz)_valw.json
  [ -f "$J" ] || continue
  while :; do AV=$(free -m | awk '/^Mem:/{print $7}'); [ "$AV" -gt 4000 ] && break; sleep 60; done
  echo "$(date +%T) diag_mix $c" >> val.log
  KSM="50 200" timeout 1500 nice -n 19 python3 -u diag_mix.py "$D" "$J" > "diagmix_${c%%_mu*}.log" 2>&1
  case $c in s1_-2.0*)
    echo "$(date +%T) diag_smu $c" >> val.log
    MIXES=1 NODEC=1 timeout 1500 nice -n 19 python3 -u diag_smu.py "$D" "$J" 50 > "diagsmu_${c%%_mu*}.log" 2>&1 ;;
  esac
done
echo "$(date +%T) rundiag done" >> val.log
