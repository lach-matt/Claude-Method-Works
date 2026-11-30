#!/bin/bash
cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/bsolv/pxt
while [ ! -f t_28_36.elem ]; do sleep 30; done
[ -f t_28_30_n1.elem ] || nice -n 19 ../solver_qd_n1 t_28_30_n1.cfg > t_28_30_n1.run.out 2>&1
for c in t_28_36 t_28_30_n1; do [ -s $c.coef ] || OMP_NUM_THREADS=1 nice -n 19 ../coef_qd $c.elem $c.coef > /dev/null 2>&1; done
nice -n 19 python3 ../ana/tailcmp.py t_28_30.coef t_34_30.coef t_28_36.coef t_28_30_n1.coef > tails.out 2>&1
echo DONE > run_n1.done
