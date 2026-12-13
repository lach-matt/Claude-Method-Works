#!/bin/bash
R=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rwpdn1
J=$R/code_fix/job.sh; cd $R/tests
WUV_SCALE=1.000000000000000000000000000001 $J 30 $R/out/e4_ctrl2.log python3 dev_e4.py --seed 1 --x 0.3 --nout 5 --vend 1.5; echo "ctrl2 rc=$?" >> $R/out/e4c.status
BZ_SCALE=1.000000000000000000000000000001 $J 30 $R/out/e4_ctrl3.log python3 dev_e4.py --seed 1 --x 0.3 --nout 5 --vend 1.5; echo "ctrl3 rc=$?" >> $R/out/e4c.status
echo done >> $R/out/e4c.status
