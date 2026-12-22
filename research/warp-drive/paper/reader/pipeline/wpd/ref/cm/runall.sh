#!/bin/bash
# the cost model (cost_wpd.py, FLOAT) over the variants: one process at a time
cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpd/ref/cm
export PYTHONPATH=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpd/code/eng
for seed in 1 2; do for fac in fac_K3route_max.json fac_K3route_med.json; do
  for v in "AS thr 1.25" "AS L1.08 q" "A thr 1.25" "A L1.08 q" "S thr 1.25" "S L1.08 q"; do set -- $v
    echo "=== seed $seed $fac doms $1 rule $2 deep $3"
    WPD_DOMS=$1 WPD_RULE=$2 WPD_DEEP=$3 python3 ../cost_wpd.py $seed $fac iso 278 16.7 72 2>&1 | tail -12
  done; done; done
