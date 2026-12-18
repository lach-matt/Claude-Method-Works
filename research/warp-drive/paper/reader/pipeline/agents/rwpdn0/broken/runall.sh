#!/bin/bash
for v in a_nocap b_nocap_noassert c_cp_sign d_T0_double; do
  echo "=== $v"; (cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rwpdn0/broken/$v && python3 seed.py > selftest.log 2>&1; echo "exit $?" >> selftest.log); grep -c '^PASS' /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rwpdn0/broken/$v/selftest.log; grep '^FAIL\|Error\|exit\|SELFTEST' /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rwpdn0/broken/$v/selftest.log | cut -c1-200
done
