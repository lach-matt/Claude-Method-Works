#!/bin/bash
# WP-CPF2, second queue (replaces followup*.sh, stopped 15:06Z): the window fall-off above v = 1/2 (chart 1), chart 2's
# band [3, 3.6), then the float containment on a few pilot cells (ffloat costs about 4.5 CPU-min per cell at m <= 2).
W=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpcpf2
cd $W
j() { local log=$1; shift; ./job.sh $log 3000 "$@"; local rc=$?; echo "$(date -u +%FT%TZ) $log rc $rc"; }
for SG in -0.990 -0.983 -0.970 -0.950 -0.900; do
  j logs/split_m0_s$SG.log python3 vm.py scripts/splitmeas.py pilot/tB2b res/split_m0_s$SG.json 0 "-0.999,-0.5,-0.048,0.999" "1,1;4,1" 0.7442 5 9 $SG
done
for SG in 0.6658 0.8998; do
  SPLITMEAS_L0=res/p1A_L00.npz SPLITMEAS_ELEM=2,2 j logs/split_m0_j2_$SG.log python3 vm.py scripts/splitmeas.py pilot/tB2b res/split_m0_j2_$SG.json 0 "-0.999,-0.048,0.999" "1,1;4,1" 0.7442 5 9 $SG
done
j logs/float_s1x.log python3 scripts/floatcheck.py runs/s1x_v1_cpf2 cpf2 res/float_s1x.json 3 "L00:937;L01:0,4"
j logs/float_s2.log python3 scripts/floatcheck.py runs/s2_v1_cpf2 cpf2 res/float_s2.json 1
echo "$(date -u +%FT%TZ) chain2 done"
