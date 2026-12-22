#!/bin/bash
R=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rwpdn1
J=$R/code_fix/job.sh
st=$R/out/chain2.status; : > $st
cd $R/code_fix
$J 20 $R/out/fix_ghat_selftest.log python3 ghat.py --selftest; echo "fix ghat selftest rc=$?" >> $st
$J 20 $R/out/fix_b6_selftest.log python3 b6.py --selftest; echo "fix b6 selftest rc=$?" >> $st
cd $R/break1/code
$J 30 $R/out/break1_dev_selftest.log python3 dev_selftest.py; echo "break1 dev_selftest rc=$? (expect nonzero)" >> $st
cd $R/break2/code
$J 30 $R/out/break2_b7_selftest.log python3 b7.py --selftest; echo "break2 b7 selftest rc=$? (expect nonzero)" >> $st
OUT=$R/out/rc_test bash $R/code_fix/run_case.sh rctest $R/out/rc_test/no_such_case 1A 1 -2; echo "fix run_case on a missing case rc=$? (expect nonzero; no assemble/b7 logs)" >> $st
ls $R/out/rc_test >> $st
cd $R/tests
$J 20 $R/out/ricci_e4.log python3 ricci_e4.py; echo "ricci_e4 rc=$?" >> $st
echo done >> $st
