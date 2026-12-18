#!/bin/bash
cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rphic
waitmem() { until [ $(free -m | awk '/Mem:/{print $7}') -gt 4000 ]; do sleep 20; done; }
waitmem; (cd code_fix && ../run.sh ../out/chk_grid_fix.log 300 ../chk_grid.py)
waitmem; (cd code_fix && ../run.sh ../out/selftest_fix.log 1200 phic.py --selftest)
waitmem; (cd code_fix && ../run.sh ../out/t11_fix.log 1800 t11.py)
waitmem; ./run.sh out/exp_irho_code.log 1500 exp_irho.py out/exp_irho_code.json
waitmem; PHIC_IRHO=rinv4 ./run.sh out/exp_irho_rinv4.log 1500 exp_irho.py out/exp_irho_rinv4.json
echo done > out/queue2.done
