#!/bin/sh
# PREFLIGHT batch 6: item 6: a finer grid of x levels near the level each case needs (mk6.py: XLF + the needed xa + step .01
# between the chosen level's neighbours), with K3 floored at L (as KF1), full rule; and (1, D*) at the record's K3.
cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/pflt/run
export PT=2400 C27_PY=levelM_pf7.py
K=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/pflt/k3scan
for c in "1 -2.0 1e-5 1A" "2 -2.0 3e-5 2A" "1 -1.1 1e-6 1S" "2 -1.1 3e-6 2S"; do
  set -- $c
  XL=$(python3 mk6.py levelV_s$1_4_$2_vq_dDK_KF1.json 2>>mk6.log)
  echo "$(date +%T) XF1 $4 G0L_XL=$XL" >> mk6.log
  ./pf.sh $1 $2 $3 XF1 "PF_K3T=$K/L_$4.json PF_K3FAC=1 G0L_XL=$XL"
done
[ -n "$PF_XF0" ] && XL=$(python3 mk6.py /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/comb27/levelV_s1_4_-1.1_vq_dDK_XSC.json 2>>mk6.log)
[ -n "$PF_XF0" ] && ./pf.sh 1 -1.1 1e-6 XF0 "G0L_XL=$XL"
echo "$(date +%T) batch6 done" >> runs.done
