#!/bin/bash
# WP-L4 (resumed): after chain10 (bash 31799), one job at a time: selftest of wpd5; a C_f slice of 12 cells (fast phic) on
# tB2f12 + verify; val6 --neg on 108 points
# (27 per test cell, corners and centre; N1 zero order-6 jets, N2 other seed); vcf negative controls (drop_q5 mutant, mu 1e-7), one x-node each, adopted and fast phic
cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpl4/meas
while kill -0 31799 2>/dev/null; do sleep 20; done
J=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpl4/job.sh; L=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpl4/logs; M=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpl4/meas
$J $L/st5.log 900 python3 /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpl4/wpd5/wpd.py selftest
$J $L/e2e_cff12.log 3000 python3 /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpl4/wpd5/wpd.py cf /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpl4/runs/tB2f12 2 1
$J $L/e2e_cff12.log 600 python3 /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpl4/wpd5/wpd.py verify /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpl4/runs/tB2f12
$J $L/val6_dense.log 5900 python3 val6.py $M/val6_dense.json $M/j1_full6_4.npz $M/j1_full6_4.npz --seed 1 --tg=-0.1249,-0.0625,-0.0001 --sg=-0.3749,-0.3125,-0.2501 --xg=-0.9999,-0.9375,-0.8751,-0.8749,-0.8125,-0.7501,-0.7499,-0.6875,-0.6251,-0.6249,-0.5625,-0.5001 --neg
$J $L/vcf_neg.log 3000 python3 vcf.py $M/vcf_neg_q5f.json P1 --xi 0 --mutant drop_q5 --phic fast
$J $L/vcf_neg.log 3000 python3 vcf.py $M/vcf_neg_mu7f.json P1 --xi 0 --mu 1e-7 --phic fast
$J $L/vcf_neg.log 3000 python3 vcf.py $M/vcf_neg_q5.json P1 --xi 0 --mutant drop_q5
$J $L/vcf_neg.log 3000 python3 vcf.py $M/vcf_neg_mu7.json P1 --xi 0 --mu 1e-7
echo "$(date -u +%FT%TZ) chain11 done" >> $L/chain11.done
