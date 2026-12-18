#!/bin/bash
cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/g0
until [ -f final_appD_appC_R528_264_40_48.npz.json ]; do sleep 10; done
OMP_NUM_THREADS=1 python3 mu_scan.py appD:appC_R528_264_40_48.npz -1.1 -1.2 > mu_appD_a.out 2>&1 &
OMP_NUM_THREADS=1 python3 mu_scan.py appD:appC_R528_264_40_48.npz -1.3 -1.5 -2.0 > mu_appD_b.out 2>&1 &
OMP_NUM_THREADS=1 python3 chain2.py appD:appC_R528_264_40_48.npz -1.1 1e-4 > chain_appD.out 2>&1 &
wait
