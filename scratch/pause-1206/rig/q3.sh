#!/bin/sh
# RIG-S1 queue 3 (q2 with lam2 at SX = 1, KX = 2: bounds above): seed-1 lattices for the residual conversion (gres) and the exact terms (mexact, with a check chunk on G0w's
# grid against exactm), then the seed-2 graded-quantity lattice.  Resumable (chunks skipped if done).  usage: q2.sh PART
cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rig || exit 1
echo 10 > /proc/self/autogroup
case "$1" in
  mexchk) MEX_BS=2 MEX_OUT=mexchk nice -n 19 python3 mexact.py 1 g0wchk/grid.npz 200 201 > mexchk.log 2>&1 ;;
  gres1)  GRES_BS=2 nice -n 19 python3 gres.py 1 sub2x.npz 0 70 >> gres_s1.log 2>&1 ;;
  mex1)   MEX_BS=5 nice -n 19 python3 mexact.py 1 sub2f.npz 0 30 >> mex_s1.log 2>&1 ;;
  lam2)   LAMEX_BS=5 LAMEX_OUT=lamexc nice -n 19 python3 lamexc.py 2 sub2f.npz 0 26 3 1 2 4 >> lam_2_sub2f_lamexc.log 2>&1 ;;
  gres2)  GRES_BS=2 nice -n 19 python3 gres.py 2 sub2x.npz 0 70 >> gres_s2.log 2>&1 ;;
  mex2)   MEX_BS=5 nice -n 19 python3 mexact.py 2 sub2f.npz 0 30 >> mex_s2.log 2>&1 ;;
  xeps)   nice -n 19 python3 xeps.py > xeps.out 2>&1 ;;
  prepchk) RIG_PH=0 nice -n 19 python3 prep_nodes.py 1 g0wchk 4 9 10 > g0wchk/prep.log 2>&1 ;;
  zf2)    nice -n 19 python3 zfields.py 2 g0w zf_s2_g0w.npz 7 > zf_s2_g0w.log 2>&1 ;;
esac
echo "$(date +%T) q2 $1 rc $?" >> runs.done
