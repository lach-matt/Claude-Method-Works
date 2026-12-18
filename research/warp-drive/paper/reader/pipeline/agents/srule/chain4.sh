#!/bin/bash
cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/srule
while [ ! -f chain3.done ]; do sleep 5; done
OMP_NUM_THREADS=1 nice -n 19 ./fxdc_dbl p1_M160.cfg 5 25 0 0 > dbl_r0_M160.out 2> dbl_r0_M160.err
OMP_NUM_THREADS=1 nice -n 19 ./fxdc_dbl p1_M160.cfg 5 25 0 1 > dbl_r1_M160.out 2> dbl_r1_M160.err
echo done > chain4.done
