#!/bin/sh
# one case per call: runcond.sh SEED DOM ["K list", default "3 2 4"]
echo 10 > /proc/self/autogroup
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
KS=${3:-"3 2 4"}
for K in $KS; do
  if [ $K = 3 ]; then OLD=--old; else OLD=; fi
  nice -n 19 python3 t_cond.py $1 $2 $K 100 3 4 5 6 7 8 9 $OLD > cond_s$1_$2_K$K.log 2>&1
done
echo CASEDONE $1 $2
