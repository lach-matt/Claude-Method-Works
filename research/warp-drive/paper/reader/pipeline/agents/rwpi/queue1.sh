#!/bin/bash
# R-WP-I queue 1: one job at a time, each through job.sh (run rules). Waits for test_rho1 to end first.
R=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rwpi
until grep -q '^exit' $R/test_rho1.log; do sleep 5; done
$R/job.sh $R/test/selftest_breakA.log 1500 python3 -I -B $R/code_breakA/s5selftest.py $R/test/selftest_breakA
$R/job.sh $R/test/selftest_fix.log 1700 python3 -I -B $R/code_fix/s5selftest.py $R/test/selftest_fix
$R/job.sh $R/test/selftest_breakB.log 1700 python3 -I -B $R/code_breakB/s5selftest.py $R/test/selftest_breakB
$R/job.sh $R/p2b.log 900 python3 -I -B $R/p2b.py $R/code $R/test/p2b
echo queue1 done
