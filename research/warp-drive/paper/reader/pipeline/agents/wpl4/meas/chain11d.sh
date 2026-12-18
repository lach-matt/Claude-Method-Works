#!/bin/bash
# WP-L4 (resumed): after chain11b: val6's negative controls on the 4-point grid of val6_s1 (N1: the engine with the
# order-six jet coefficients zeroed must disagree with lie5c; N2: lie5c on the other seed's table must disagree)
cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpl4/meas
J=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpl4/job.sh; L=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpl4/logs; M=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpl4/meas
$J $L/val6_neg.log 5700 python3 val6.py $M/val6_neg.json $M/j1_full6_4.npz $M/j1_full6_4.npz --seed 1 --tg=-0.06 --sg=-0.31 --xg=-0.93,-0.81,-0.69,-0.56 --neg
echo "$(date -u +%FT%TZ) chain11d done" >> $L/chain11d.done
