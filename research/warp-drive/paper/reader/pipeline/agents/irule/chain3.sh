#!/bin/bash
cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/irule
until grep -q done chain2.log 2>/dev/null; do sleep 30; done
for c in h_s1A h_s1D_200 h_s1D_328 h_s2D; do
  rm -rf hand_$c; nice -n 19 build/rule n1handoff cfg/$c.cfg out=hand_$c > hand_$c.log 2>&1
  for z in "gzip -9" "xz -9e"; do nice -n 19 $z -k -c hand_$c/handoff_n1.bin | wc -c >> hand_$c.log; done
  nice -n 19 xz -9e -k -c hand_$c/handoff_n1.raw48 | wc -c >> hand_$c.log
done
rm -rf tP3t2; nice -n 19 build/rule cells src/cfg/tP3.cfg out=tP3t2 threads=2 > tP3t2.log 2>&1
echo done > chain3.done
