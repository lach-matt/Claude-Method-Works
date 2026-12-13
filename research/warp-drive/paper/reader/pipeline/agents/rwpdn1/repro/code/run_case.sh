#!/bin/bash
# WP-DN1: B6 and the B7 pieces for one case, once its production exists (one job at a time, through job.sh).
#   run_case.sh LABEL CASE LAYOUT SEED USTAR
# LABEL   output tag (s1A, pilot, s2S, s1S)
# CASE    the production's output directory holding case.txt (read only), or for the pilot B-SOLV's tab_30_z.pkl
# LAYOUT  1A | 2A | 2S | 1S | pilot   (def:appc-layouts; first xi-element and v-boxes)
# SEED    1 | 2   (selects the development S/wpdn1/out/dev_s1_n17 or dev_s2_n9; the data on N1 depend on the seed only)
# USTAR   u* of the case (-2 for D_A, -1.1 for D*), for the obligation u+ < -1 (R-S-DATA m4)
# Prepared commands for the D* cases (run the moment their productions exist; directories as the production names them):
#   run_case.sh s2S <(2,D*) production out dir> 2S 2 -1.1
#   run_case.sh s1S <(1,D*) production out dir> 1S 1 -1.1
set -u
L=$1; CASE=$2; LAY=$3; SEED=$4; US=$5
C=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rwpdn1/repro/code
O=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rwpdn1/repro/out
if [ "$SEED" = 1 ]; then DEV="$O/dev_s1_n17/x*.pkl"; else DEV="$O/dev_s2_n9/x*.pkl"; fi
$C/job.sh 60 $O/b6_$L.log python3 $C/b6.py --case "$CASE" --layout $LAY --dev "$DEV" --out $O/b6_$L.json || exit $?
python3 $C/assemble.py --b6 $O/b6_$L.json --ustar=$US --out $O/b6_${L}_assembled.json > $O/b6_${L}_assembled.log 2>&1
$C/job.sh 90 $O/b7_$L.log python3 $C/b7.py --case "$CASE" --layout $LAY --nx 17 --vs 0.5:3.5:0.25 --out $O/b7_$L.json
