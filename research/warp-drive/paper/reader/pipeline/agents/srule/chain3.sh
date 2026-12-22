#!/bin/bash
cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/srule
while pgrep -f "fxdc_l2 p1.cfg 8 8 1 1" > /dev/null; do sleep 5; done
OMP_NUM_THREADS=1 nice -n 19 ./fxdc_l2 p1_M160.cfg 9 8 0 1 > dc_r1_M160_l2_9_8.out 2> dc_r1_M160_l2_9_8.err
OMP_NUM_THREADS=1 nice -n 19 ./fxdc_l2 p1_M160.cfg 6 5 0 0 > dc_r0_M160_l2_6_5.out 2> dc_r0_M160_l2_6_5.err
OMP_NUM_THREADS=1 nice -n 19 ./fxdc_l2 p1_M160.cfg 34 0 0 1 > pic_r1_M160.out 2> pic_r1_M160.err
echo done > chain3.done
