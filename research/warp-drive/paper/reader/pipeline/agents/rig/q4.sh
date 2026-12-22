#!/bin/sh
# RIG-S1 queue 4: the residual factor's row at u = -2 (D_A's end), both seeds.  usage: q4.sh PART
cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rig || exit 1
echo 10 > /proc/self/autogroup
case "$1" in
  g2row1) GRES_BS=2 GRES_OUT=gres2row nice -n 19 python3 gres.py 1 g2row.npz 0 5 >> gres_g2row.log 2>&1 ;;
  g2row2) GRES_BS=2 GRES_OUT=gres2row nice -n 19 python3 gres.py 2 g2row.npz 0 5 >> gres_g2row.log 2>&1 ;;
esac
echo "$(date +%T) q4 $1 rc $?" >> runs.done
