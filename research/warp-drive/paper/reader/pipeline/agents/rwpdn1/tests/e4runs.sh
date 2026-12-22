#!/bin/bash
R=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rwpdn1
J=$R/code_fix/job.sh; cd $R/tests
$J 30 $R/out/e4_x03.log python3 dev_e4.py --seed 1 --x 0.3 --nout 5 --vend 3.5; echo "e4 x0.3 rc=$?" >> $R/out/e4.status
$J 30 $R/out/e4_x09.log python3 dev_e4.py --seed 1 --x 0.9 --nout 5 --vend 3.5; echo "e4 x0.9 rc=$?" >> $R/out/e4.status
WU_SCALE=1.000000000000000000000000000001 $J 30 $R/out/e4_ctrl.log python3 dev_e4.py --seed 1 --x 0.3 --nout 5 --vend 1.5; echo "e4 control rc=$?" >> $R/out/e4.status
echo done >> $R/out/e4.status
