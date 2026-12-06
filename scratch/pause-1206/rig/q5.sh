#!/bin/sh
# RIG-S1 queue 5: the dense node set of (1, D_A) against G0w's grid, with the same choices fixed in advance on both.
#   allPsv1  G0w's grid, everything on (allP), its choices saved (save_s1_-2.0_1e-5_allP.npz): the baseline of dallP1
#   dnode1   dense nodes, G0w's choices (save_s1_-2.0_1e-5.npz) interpolated, the program's formulas: baseline w5base (= w5ld)
#   dallP1   dense nodes, everything on, allPsv1's choices interpolated (rates as functions of tau)
# usage: q5.sh PART   (autogroup nice 10, nice 19 inside runL.sh)
cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rig || exit 1
echo 10 > /proc/self/autogroup
LAM='lamexc/s1_sub2*_c*.npz|sub2f.npz'; MX='mexact/s1_sub2f_c*.npz|sub2f.npz'; GR='gres/s1_sub2x_c*.npz|sub2x.npz'
case "$1" in
  allPsv1) env G0V_NWD=0.5 G0V_SUF=_w5allPsv RIG_LAM="$LAM" RIG_MEX="$MX" RIG_Z=zf_s1_g0w.npz RIG_ZPT=1 RIG_TILT=1 RIG_ADM=1 RIG_THR=1 \
             RIG_GRES="$GR" RIG_SAVE=save_s1_-2.0_1e-5_allP.npz ./runL.sh 1 4 -2.0 H 1e-5 ;;
  dnode1)  ./dense.sh run 1 -2.0 1e-5 node RIG_Z= RIG_ADM=1 ;;
  dallP1)  ./dense.sh run 1 -2.0 1e-5 allP RIG_LOAD=save_s1_-2.0_1e-5_allP.npz RIG_TILT=1 RIG_LAM="$LAM" RIG_MEX="$MX" RIG_ZPT=1 \
             RIG_THR=1 RIG_GRES="$GR" RIG_ADM=1 ;;
esac
echo "$(date +%T) q5 $1 rc $?" >> runs.done
