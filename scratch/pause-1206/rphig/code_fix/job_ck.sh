#!/bin/bash
# R-PHI-G: the checkpoint and command-line tests for the prodbg.py in code_fix/ (label $1: orig or fix)
L=$1; W=$(cd "$(dirname "$0")" && pwd); cd $W
md5sum prodbg.py
echo "=== t_ck_mine ($L)"; python3 t_ck_mine.py $W
echo "=== t_cli_mine ($L)"; bash t_cli_mine.sh $W
D=$W/ck_$L; mkdir -p $D; cp $W/ck_real/el_2_1_global.json $D/; cp $W/ck_real/el_2_1_global.json $D/el_2_2_global.json
echo "=== CLI resume (2,1) from PHI-G's pilot checkpoint ($L)"
python3 prodbg.py grho --dir $W/tB2 --cfg $W/tB2.cfg --layout 1A --elements "2,1" --batch 4 --batches 1 --out $D 2>&1 | grep -v "^  block" | tail -3; echo "exit ${PIPESTATUS[0]}"
echo "=== CLI (2,2) with (2,1)'s checkpoint ($L)"
python3 prodbg.py grho --dir $W/tB2 --cfg $W/tB2.cfg --layout 1A --elements "2,2" --batch 4 --batches 1 --out $D 2>&1 | grep -v "^  block" | tail -2; echo "exit ${PIPESTATUS[0]}"
if [ "$L" = fix ]; then
  echo "=== t_a ($L)"; python3 t_a.py 2>&1 | tail -2
  echo "=== t_b ($L)"; python3 t_b.py 2>&1 | tail -2
fi
