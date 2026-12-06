#!/bin/bash
cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rphic
waitmem() { until [ $(free -m | awk '/Mem:/{print $7}') -gt 4000 ]; do sleep 20; done; }
waitmem; (cd code_fix && ../run.sh ../out/chk_grid_fix2.log 300 ../chk_grid.py)
waitmem; (cd code_fix && PHIC_IRHO=rinv4 ../run.sh ../out/selftest_rinv4.log 1200 phic.py --selftest)
echo done > out/queue3.done
