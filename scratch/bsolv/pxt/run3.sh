#!/bin/bash
cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/bsolv/pxt
for c in t_28_30 t_34_30 t_28_36; do [ -f $c.elem ] || nice -n 19 ../solver_qd $c.cfg > $c.run.out 2>&1; done
echo DONE > run3.done
