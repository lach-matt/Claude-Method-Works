#!/bin/bash
R=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rwpdn1
J=$R/code_fix/job.sh; cd $R/tests
$J 20 $R/out/conv_all.log python3 conv_all.py; echo "conv rc=$?" >> $R/out/cb.status
cd $R/bindtest/code && $J 10 $R/bindtest/bind.log python3 bind.py; echo "bind rc=$?" >> $R/out/cb.status
echo done >> $R/out/cb.status
