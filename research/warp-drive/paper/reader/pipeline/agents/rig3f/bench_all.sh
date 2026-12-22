#!/bin/bash
# RIG-FAST: the remaining measurements, one job at a time (each through run.sh: autogroup 10, nice 19, 1 thread)
cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rig3f
for case in "1 A 8" "2 A 8" "1 S 16" "2 S 16"; do
  set -- $case
  for code in rig3f rig3c; do
    ./run.sh bnbbench.py /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/$code $1 $2 3 $3 16 16 0.01 14 dk > bench/${code}_s$1_$2_dk.log 2>&1
    echo "done $code s$1 $2: $(tail -1 bench/${code}_s$1_$2_dk.log)"
  done
done
for K in 2 3 4; do ./run.sh prof.py rig3f $K 8 16 16 128 > bench/prof_rig3f_K$K.log 2>&1; echo "prof K=$K: $(tail -1 bench/prof_rig3f_K$K.log)"; done
./run.sh bnb_demo.py 2 -0.043619990348815918 0.8660249710083008 > bench/bnb_demo_new.log 2>&1; echo "bnb_demo: $(tail -2 bench/bnb_demo_new.log)"
for N in 2 3 4 5; do ./run.sh jetN.py new $N 32 2>&1 | grep RESULT; done
for N in 4 5; do for W in new old; do ./run.sh jetN.py $W $N 8 2>&1 | grep RESULT; done; done
echo ALLDONE
