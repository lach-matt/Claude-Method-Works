#!/bin/sh
# W-DEC: (2, D_A) after batch 6, one job at a time: the evaluator dump, wdnodes (build + query + nodes), wdnm.
D=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wdec
echo 10 > /proc/self/autogroup 2>/dev/null; echo 800 > /proc/self/oom_score_adj
until grep -q 'end rc' $D/out/wdrun2_b6.log; do sleep 20; done
echo "$(date +%T) chain2A: evaluator" >> $D/out/chain2A.log
sh $D/ev/runW2A.sh >> $D/out/chain2A.log 2>&1 || { echo "$(date +%T) evaluator failed" >> $D/out/chain2A.log; exit 1; }
tail -n 1 $D/ev/runsW.log | grep -q 'end rc 0' || exit 1
ls $D/ev/wdecdump_s2_* >> $D/out/chain2A.log 2>&1 || exit 1
echo "$(date +%T) chain2A: wdnodes" >> $D/out/chain2A.log
$D/runN.sh $D/out/wdnodes_s2.log 3000 $D/wdnodes.py 2 A base
tail -n 1 $D/out/wdnodes_s2.log | grep -q 'end rc 0' || exit 1
echo "$(date +%T) chain2A: wdnm" >> $D/out/chain2A.log
WD_SEED=2 $D/runN.sh $D/out/wdnm_s2.log 1200 $D/wdnm.py
echo "$(date +%T) chain2A: done" >> $D/out/chain2A.log
