#!/bin/bash
cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/irule; until [ -f chain4.done ]; do sleep 20; done
cd pilot && nice -n 19 /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/irule/build/pilotin p1L.cfg p1refL.in 1 > pilotin_refL.log 2>&1; cd ..
nice -n 19 python3 src/tests/cmp_cells.py P1dc/seg_00/G_0_0.txt pilot/p1refL.in:Gref > P1dc_vs_qdL.txt 2>&1
rm -rf r3_ref r3_kill; nice -n 19 build4/rule run src/cfg/tR3.cfg out=r3_ref > r3_ref.log 2>&1; nice -n 19 build4/rule assemble src/cfg/tR3.cfg out=r3_ref 2>/dev/null
( nice -n 19 build4/rule run src/cfg/tR3.cfg out=r3_kill ckpt_minutes=0 > r3_kill1.log 2>&1 & P=$!; sleep 8; kill -9 $P 2>/dev/null; wait $P 2>/dev/null )
echo "killed: $(ls r3_kill/seg_*/cell_*.bin 2>/dev/null | wc -l) cell files, checkpoints: $(ls r3_kill/seg_*/batch.ckpt 2>/dev/null | wc -l)" > r3.txt
nice -n 19 build4/rule run src/cfg/tR3.cfg out=r3_kill threads=2 > r3_kill2.log 2>&1; nice -n 19 build4/rule assemble src/cfg/tR3.cfg out=r3_kill 2>/dev/null
grep -c resumed r3_kill2.log >> r3.txt; cmp r3_ref/case.txt r3_kill/case.txt && diff -q r3_ref/digests.txt r3_kill/digests.txt && echo "PASS tR3: killed mid-batch and resumed with 2 threads == uninterrupted" >> r3.txt
echo done > chain5.done
