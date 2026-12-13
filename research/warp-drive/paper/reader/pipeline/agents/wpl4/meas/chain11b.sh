#!/bin/bash
# WP-L4 (resumed): after chain11c (bash 11895): val6 on 108 points (27 per test cell, near the corners and at the centre),
# without the negative controls (those run on the 4-point grid in chain11d, to keep each job well under its timeout)
cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpl4/meas
while kill -0 11895 2>/dev/null; do sleep 20; done
J=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpl4/job.sh; L=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpl4/logs; M=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpl4/meas
$J $L/val6_dense.log 5700 python3 val6.py $M/val6_dense.json $M/j1_full6_4.npz $M/j1_full6_4.npz --seed 1 --tg=-0.1249,-0.0625,-0.0001 --sg=-0.3749,-0.3125,-0.2501 --xg=-0.9999,-0.9375,-0.8751,-0.8749,-0.8125,-0.7501,-0.7499,-0.6875,-0.6251,-0.6249,-0.5625,-0.5001
echo "$(date -u +%FT%TZ) chain11b done" >> $L/chain11b.done
