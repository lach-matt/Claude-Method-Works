#!/bin/sh
# SLAB-G validation of S_F and S_M in the four cases, one at a time, nice 19, one thread, timeout 1500 s each.
G=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/slabg
C=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/comb27
cd "$G" || exit 1
echo 10 > /proc/self/autogroup 2>/dev/null; echo 800 > /proc/self/oom_score_adj
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
SCRIPT=${SCRIPT:-validate.py}; PFX=${PFX:-sgdump}; KS=${KS:-50 200 800}
ALL="2|-2.0|mu3e-05_t0.00187086 1|-2.0|mu1e-05_t0.00561258 1|-1.1|mu1e-06_t0.0042972 2|-1.1|mu3e-06_t0.00128916"
for c in ${CASES:-$ALL}; do
  set -- $(echo "$c" | tr '|' ' ')
  D=$(ls ev/${PFX}_s$1_$2_$3_*.npz | head -1)
  while :; do AV=$(free -m | awk '/^Mem:/{print $7}'); [ "$AV" -gt 4000 ] && break; echo "$(date +%T) wait mem $AV" >> val.log; sleep 60; done
  echo "$(date +%T) start $SCRIPT $D avail $AV" >> val.log
  timeout ${TMO:-1400} nice -n 19 python3 -u $SCRIPT "$D" "$C/levelV_s$1_4_$2_vq_dDK_XSC.json" $KS > "valw_${SCRIPT%.py}_s$1_$2.log" 2>&1
  echo "$(date +%T) end $SCRIPT $D rc $?" >> val.log
done
echo "$(date +%T) $SCRIPT done" >> val.log
