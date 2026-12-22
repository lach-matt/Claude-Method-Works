#!/bin/sh
# RIG-LIE2: the program's per-node k3 (growth model, as G0x; and RIG-S1's lie5c letters, RIG_LAM) for the four cases, one at a time
cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rig4l2 || exit 1
for spec in "1 -2.0 1e-05 0.0001 0.6875" "2 -2.0 3e-05 0.0001 0.6875" "1 -1.1 1e-06 0.0003 0.75" "2 -1.1 3e-06 0.0001 0.8125"; do
  set -- $spec; SD=$1; U=$2; MU=$3; SB=$4; TH=$5
  for var in base lam; do
    if [ $var = lam ]; then LAMV="../rig/lamexc/s${SD}_sub2*_c*.npz|../rig/sub2f.npz"; else LAMV=""; fi
    OUT=k3n_s${SD}_${U}_${var}.npz
    [ -f $OUT ] && continue
    if [ -n "$LAMV" ]; then export RIG_LAM="$LAMV"; else unset RIG_LAM; fi
    K3N_CASE="$MU|$SB|$TH" K3N_OUT=$OUT G0H_THETAS=$TH G0M_SB=$SB G0V_ONE=1 python3 k3nodes.py $SD 4 $U $MU > k3n_s${SD}_${U}_${var}.log 2>&1
    echo "$(date +%T) $SD $U $var rc $?" >> k3n.done
  done
done
