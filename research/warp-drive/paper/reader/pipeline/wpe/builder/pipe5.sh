#!/bin/sh
# WPE pipeline 5, in stages (each started on its own with a timeout under 100 min, one job at a time):
#   d: the evaluator with the R1c2 rates x 1.01 (a 1 % margin on every cell): the f/rho cost of 1 % of rate margin
#   a: ucheck 1A; R1c depth 1 for 2A 1S 2S     b: R1c depth 2 for all four     c: evaluator chain R1c2 (phi from the depth-2 rates)
S=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad
echo 10 > /proc/self/autogroup 2>/dev/null; echo 800 > /proc/self/oom_score_adj
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
avail() { A=$(free -m | awk 'NR==2{print $7}'); while [ "$A" -le 4000 ]; do echo "$(date +%T) avail $A MB: waiting" >> $S/wpe/jobs.log; sleep 60; A=$(free -m | awk 'NR==2{print $7}'); done; }
case $1 in
 a) avail; python3 $S/wpe/jr.py "nodecheck 1A 1S" --log $S/wpe/m/nodecheck.log -- python3 $S/wpe/m/nodecheck.py 1A 1S
    cd $S/wpe/r1 && python3 $S/wpe/jr.py "ucheck 1A" --log $S/wpe/r1/ucheck_1A.log -- python3 ucheck.py 1A
    sh $S/wpe/pipe4.sh 1 2A 1S 2S ;;
 b) sh $S/wpe/pipe4.sh 2 ${2:-1A 2A 1S 2S} ;;
 c) for c in ${2:-1A 2A 1S 2S}; do python3 $S/wpe/r1/mkpairs.py $c c2; done
    avail; cd $S/wpe/ev && nice -n 19 sh ./chainR.sh R1c2p "WPE_PHI=$S/wpe/r1/phi_%c_c2p.npz WPE_PHIMODE=tau" ${2:-1A 2A 1S 2S} ;;
 d) for c in ${2:-1A 2A 1S 2S}; do python3 $S/wpe/r1/scalephi.py $c c2p 1.01; done
    avail; cd $S/wpe/ev && nice -n 19 sh ./chainR.sh R1c2px "WPE_PHI=$S/wpe/r1/phi_%c_c2px1.01.npz WPE_PHIMODE=tau" ${2:-1A 2A 1S 2S} ;;
esac
echo "$(date +%m-%d\ %T) pipe5 $1 done" >> $S/wpe/jobs.log
