#!/bin/bash
# WP-D pilots, one job at a time through job.sh: (1) G^rho pilot on tB2 against PHI-G's own pilot (grid 9,9,8, batch 4,
# first batch); (2) provisional seed 2, level 0 in chunks of 16, the chunk holding RIG-LIE2's point of L for (2, D_A);
# validate and verify it
W=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpd
cd $W
./job.sh $W/logs/tB2_gphi.log 2400 python3 wpd.py gphi pilot/tB2 2 1 --pilot 1 --grid 9,9,8 --batch 4 > $W/logs/tB2_gphi.out 2>&1
./job.sh $W/logs/s2_init.log 600 python3 wpd.py init pilot/s2 --mode prov --seed 2 --chunk 16 --batch 16 > $W/logs/s2_init.out 2>&1
CH=$(PYTHONPATH=$W/code/eng:$W/code nice -n 19 python3 -c "
import sys, json, numpy as np; sys.argv=['x']; sys.path.insert(0,'$W'); import wpd
P=wpd.load_level('$W/pilot/s2',0); p=json.load(open('$W/ref/finalpts.json'))['2A']['p']
ins=np.all((P['box'][:,:,0]<=np.array(p))&(np.array(p)<=P['box'][:,:,1]),axis=1)
print(int(P['chunk'][np.nonzero(ins)[0][0]]))")
echo "seed 2 chunk holding the 2A point: $CH" >> $W/logs/s2_init.out
./job.sh $W/logs/s2_work.log 4000 python3 wpd.py work pilot/s2 0 $CH > $W/logs/s2_work.out 2>&1
./job.sh $W/logs/s2_val.log 900 python3 wpd.py validate pilot/s2 > $W/logs/s2_val.out 2>&1
./job.sh $W/logs/s2_ver.log 900 python3 wpd.py verify pilot/s2 > $W/logs/s2_ver.out 2>&1
./job.sh $W/logs/tB2all_init.log 900 python3 wpd.py init pilot/tB2all --mode prod --case 1A --case-dir ref/tB2 --cfg ref/tB2.cfg --layout 1A --chunk 32 --batch 32 --no-gphi > $W/logs/tB2all_init.out 2>&1
./job.sh $W/logs/st6.log 1800 python3 wpd.py selftest > $W/logs/st6.out 2>&1
echo chain2 done
