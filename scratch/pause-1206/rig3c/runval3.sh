#!/bin/sh
echo 10 > /proc/self/autogroup
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
TA=$(python3 -c "import json;print(json.load(open('../rig2/validate_s1_A.json'))['t_end'])")
for job in "1 dA2 $TA" "1 dense2 $TA" "2 dA2 $TA" "2 dense2 $TA" "1 dS15" "2 dS15"; do
  nice -n 19 python3 val3.py $job > val3_$(echo $job | cut -d' ' -f1,2 | tr ' ' '_').log 2>&1
done
echo ALLDONE
