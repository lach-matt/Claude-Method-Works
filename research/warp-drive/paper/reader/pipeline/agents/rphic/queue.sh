#!/bin/bash
# wait for vcell r2, then run vdiag, pnodes, fdiag one at a time (each only with > 4000 MB available)
cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rphic
until grep -q '^EXIT' out/vcell_r2.log 2>/dev/null; do sleep 10; done
waitmem() { until [ $(free -m | awk '/Mem:/{print $7}') -gt 4000 ]; do sleep 20; done; }
waitmem; ./run.sh out/vdiag_r1.log 1500 code/vdiag.py 1 out/val_r1k4.json out/vdiag_r1.json 4
waitmem; ./run.sh out/pnodes.log 2700 pnodes.py out/pnodes.json
waitmem; ./run.sh out/fdiag.log 900 fdiag.py
echo QUEUE DONE > out/queue.done
