#!/bin/bash
# WP-DN3 slice: dev_n1.py (R-WP-DN1's fixed copy) at K = 7 on three of the 17 Chebyshev nodes (x03, x08, x12), seed 1
# = (1, D_A)'s development side, N = 40, h = 0.05, rows every 0.01 (nout 5); one job at a time through job.sh.
S=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad
C=$S/wpdn3/code; O=$S/wpdn3/out/dev_s1_K7; K=${K:-7}; mkdir -p $O
declare -A X=( [03]=0.798017227280239503332805112796261369361328736575058982885038
               [08]=2.27569243150856496340752374877331610568296494487501964717525e-77
               [12]=-0.673695643646557211712691912425694615862414657879608706301605 )
for i in ${NODES:-03 08 12}; do
  f=$O/x${i}_K$K.pkl; [ -f $f ] && continue
  $C/base/job.sh 95 $O/x${i}_K$K.log python3 $C/base/dev_n1.py --seed 1 --x ${X[$i]} --N 40 --h 0.05 --K $K --nout 5 --out $f.tmp
  rc=$?; if [ $rc -eq 0 ] && [ -f $f.tmp ]; then mv $f.tmp $f; else echo "node $i failed rc $rc"; [ $rc -eq 3 ] && exit 3; fi
done
du -sh $O
