#!/bin/bash
# NRAY's M = 16 rows (seed 1 and seed 2) at odd and even counts: is the 2-cycle there too?
P=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/prodprep
cd $P/nray/m16
for s in m16 s2; do for N in 21 22 40 41; do
  nice -n 19 $P/build/rule n1handoff ${s}_$N.cfg out=$P/nray/m16/o_${s}_$N > ${s}_$N.out 2>/dev/null
  echo "$s N_Ray $N $(grep -o 'digest [0-9a-f]*' ${s}_$N.out | cut -c1-23)" >> m16.tsv; rm -rf o_${s}_$N
done; done
