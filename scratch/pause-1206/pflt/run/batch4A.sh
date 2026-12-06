#!/bin/sh
# PREFLIGHT batch 4A: item 5, full rule: (d) faces on tau-slabs to u* (step,tau,strip); (b) on top of (d), one option per slab of the tau-slabs (step,tau,opt,strip): (b) = T5all - T5d
cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/pflt/run
export PT=2400 C27_PY=levelM_pf7.py
for v in step,tau,strip step,tau,opt,strip; do
  t=$(echo $v | tr ',' '_')
  ./pf.sh 1 -2.0 1e-5 T5$t "PF_TAU=$v"
  ./pf.sh 2 -2.0 3e-5 T5$t "PF_TAU=$v"
done
echo "$(date +%T) batch4A done" >> runs.done
