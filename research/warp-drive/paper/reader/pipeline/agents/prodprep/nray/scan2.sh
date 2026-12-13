#!/bin/bash
# second N_Ray scan: odd counts and neighbours (is the state at N_Ray >= 20 a fixed point or a 2-cycle?); keep the
# canonical strings of 40 and 41 for n1diff.py
P=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/prodprep
cd $P/nray
while ! grep -q DONE scan.tsv; do sleep 5; done
for N in 21 22 23 25 31 39 43 61 40 41; do
  sed -e "s/^NRay 40/NRay $N/" -e 's/^threads 4/threads 1/' $P/cfg/s1A.cfg > n$N.cfg
  grep -q "^NRay $N\$" n$N.cfg || { echo "NRay $N not set"; exit 1; }
  TIMEFORMAT="time %R s wall %U s user"; { time nice -n 19 $P/build/rule n1handoff n$N.cfg out=$P/nray/o$N > n$N.out 2> n$N.err ; } 2> n$N.time
  echo "N_Ray $N $(grep -o 'digest [0-9a-f]*' n$N.out) $(tail -1 n$N.err) $(cat n$N.time)" >> scan2.tsv
  rm -f o$N/handoff_n1.bin; [ $N = 40 ] || [ $N = 41 ] || rm -f o$N/handoff_n1.txt
done
nice -n 19 python3 n1diff.py o40/handoff_n1.txt o41/handoff_n1.txt > diff40_41.txt 2>&1
echo DONE >> scan2.tsv
