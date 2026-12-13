#!/bin/bash
# one validation case per call (each well under 100 minutes): runval1.sh SEED DOM
cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rig2
echo 10 > /proc/self/autogroup 2>/dev/null
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
nice -n 19 python3 validate.py $1 $2 2 2 > val_$1$2.log 2>&1
echo "exit $?" >> val_$1$2.log
