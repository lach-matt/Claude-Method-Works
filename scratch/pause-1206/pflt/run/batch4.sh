#!/bin/sh
# PREFLIGHT batch 4: item 5, full rule, four cases: (d) faces on tau-slabs to u* (step,tau,strip); (b) one option per slab
# (step,opt); both (step,tau,opt,strip). 'step' = upper sums over slabs of the face suprema (PF_SLABM per cell).
cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/pflt/run
export PT=2400 C27_PY=levelM_pf5.py
for v in ${PF_VARIANTS:-step,tau,strip step,opt step,tau,opt,strip}; do
  t=$(echo $v | tr ',' '_')
  ./pf.sh 1 -2.0 1e-5 T5$t "PF_TAU=$v"
  ./pf.sh 2 -2.0 3e-5 T5$t "PF_TAU=$v"
  ./pf.sh 1 -1.1 1e-6 T5$t "PF_TAU=$v"
  ./pf.sh 2 -1.1 3e-6 T5$t "PF_TAU=$v"
done
echo "$(date +%T) batch4 done" >> runs.done
