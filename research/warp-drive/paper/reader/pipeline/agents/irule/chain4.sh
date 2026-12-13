#!/bin/bash
cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/irule; export RULE_RHS=/home/user/Claude-Method-Works/research/warp-drive/paper/reader/solver/rhs_gen.h
mkdir -p segt2 && (cd segt2 && nice -n 19 /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/irule/src/tests/segtests.sh /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/irule/build3 /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/irule/src/cfg > ../segtests2.log 2>&1)
rm -rf P1py; nice -n 19 build3/rule cells cfg2/P1py.cfg out=P1py > P1py.log 2>&1
nice -n 19 python3 src/rule_ref.py cfg2/P1py.cfg ref/P1py > ref/P1py.log 2>&1
rm -rf P1dc; nice -n 19 build3/rule cells cfg2/P1dc.cfg out=P1dc > P1dc.log 2>&1
nice -n 19 python3 src/tests/cmp_cells.py P1dc/seg_00/G_0_0.txt pilot/p1ref0.in:Gref > P1dc_vs_qd.txt 2>&1
for c in H_1A H_2D H_1D200 H_1D328; do rm -rf hand_$c; nice -n 19 build3/rule n1handoff cfg2/$c.cfg out=hand_$c > hand_$c.log 2>&1
  for z in "gzip -9" "xz -9e"; do nice -n 19 $z -c hand_$c/handoff_n1.bin | wc -c >> hand_$c.log; nice -n 19 $z -c hand_$c/handoff_n1.txt | wc -c >> hand_$c.log; done; done
rm -rf P160; nice -n 19 build3/rule cells cfg2/P160.cfg out=P160 > P160.log 2>&1
rm -rf PROD; nice -n 19 build3/rule cells cfg2/PROD.cfg out=PROD > PROD.log 2>&1
echo done > chain4.done
