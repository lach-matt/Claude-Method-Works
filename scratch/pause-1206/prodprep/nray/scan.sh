#!/bin/bash
# N_Ray recheck on the production grid of (1, D_A): rule n1handoff with N_Ray = 16..60, one at a time, nice 19.
P=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/prodprep
cd $P/nray
for N in 16 17 18 19 20 24 30 40 41 50 60; do
  sed -e "s/^NRay 40/NRay $N/" -e 's/^threads 4/threads 1/' $P/cfg/s1A.cfg > n$N.cfg
  grep -q "^NRay $N\$" n$N.cfg || { echo "NRay $N not set"; exit 1; }
  TIMEFORMAT="time %R s wall %U s user"; { time nice -n 19 $P/build/rule n1handoff n$N.cfg out=$P/nray/o$N > n$N.out 2> n$N.err ; } 2> n$N.time
  echo "N_Ray $N $(grep -o 'digest [0-9a-f]*' n$N.out) $(tail -1 n$N.err) $(cat n$N.time)" >> scan.tsv
  rm -f o$N/handoff_n1.txt o$N/handoff_n1.bin
done
echo DONE >> scan.tsv
