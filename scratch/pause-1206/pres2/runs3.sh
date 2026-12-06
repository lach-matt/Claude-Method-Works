#!/bin/sh
# P-RES2: seed 2 conversions (element charts only; RIG-S1's own chunks are the v0g baseline) and the level computations
cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/pres2 || exit 1
echo 10 > /proc/self/autogroup
for v in v0 v2 v3 v4 v4w; do
  nice -n 19 python3 -B conv.py 2 A $v A cv/2A_${v}e || exit 1
  nice -n 19 python3 -B conv.py 2 X $v S2 cv/2D_${v}e || exit 1
done
M=""; for v in v0 v2 v3 v4 v4w; do M="$M;cv/2A_${v}e/s2_sub2xA_c*.npz|sub2xA.npz"; done
./guard2.sh ./runC.sh 2 -2.0 3e-5 "../rig/gres/s2_sub2x_c*.npz|sub2x.npz" res_2A.json "${M#;}"
M=""; for v in v0 v2 v3 v4 v4w; do M="$M;cv/2D_${v}e/s2_sub2x_c*.npz|sub2x.npz"; done
./guard2.sh ./runC.sh 2 -1.1 3e-6 "../rig/gres/s2_sub2x_c*.npz|sub2x.npz" res_2D.json "${M#;}"
