#!/bin/sh
# WPH: the short runs, one after another, each logged with its CPU-seconds (ev/cpu.py) to cpu_quick.log
W=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wph
cd $W || exit 1
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
nice -n 19 python3 ev/cpu.py cpu_quick.log python3 h_selftest.py > selftest.log 2>&1
nice -n 19 python3 ev/cpu.py cpu_quick.log python3 validate.py > validate.log 2>&1
nice -n 19 python3 ev/cpu.py cpu_quick.log python3 validate_t5.py > validate_t5.log 2>&1
nice -n 19 python3 ev/cpu.py cpu_quick.log python3 cost.py cases/1DA_cr1.json > cost.log 2>&1
nice -n 19 python3 ev/cpu.py cpu_quick.log python3 cost.py cases/2Ds_cr1.json >> cost.log 2>&1
