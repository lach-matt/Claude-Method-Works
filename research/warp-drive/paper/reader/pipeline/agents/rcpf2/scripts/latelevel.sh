#!/bin/bash
# R-WP-CPF2, check 10: the cpf2 addq run before a level exists, then the level added (as a later refine or retol would)
# and the same addq line rerun. s1x copy, code_fix, wpd v1, MMAX 1 IMAX 0, split ..,1.5,11.
set -u
R=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rcpf2; S=$(dirname $R)
CODE=$R/code_fix; MD5=$(md5sum $CODE/cpfmod2.py | cut -c1-32); W=$S/wpdp/wpd.py; SP=10.2,7.35,0,16,1.5,11
RUN=$R/runs/s1x_late; rm -rf $RUN; cp -a $R/pilot/s1x $RUN; mkdir -p $RUN/held
mv $RUN/levels/L01.npz $RUN/levels/L01.npz.sha256 $RUN/held/; mv $RUN/store/L01 $RUN/held/storeL01
a() { WPCPF_RUN=$RUN WPCPF_NAME=cpf2 WPCPF_MMAX=1 WPCPF_IMAX=0 WPCPF_SPLIT=$SP python3 $R/vm.py $W addq $RUN cpf2 $CODE/cpfmod2.py F 2>&1 | grep -v "^\[vm\] [a-z]"; }
echo "== pass 1, level 0 only"; a
python3 $CODE/cpfcheck2.py $RUN cpf2 $MD5 1 0 $SP | tail -1 | cut -c1-400
echo "== level 1 added"; mv $RUN/held/L01.npz $RUN/held/L01.npz.sha256 $RUN/levels/; mv $RUN/held/storeL01 $RUN/store/L01
a
python3 $CODE/cpfcheck2.py $RUN cpf2 $MD5 1 0 $SP | tail -1 | cut -c1-400
python3 - $RUN $R/runs/s1x_fix_v1 <<'PY'
import sys, numpy as np, glob, os
for f in sorted(glob.glob(os.path.join(sys.argv[1], 'store', 'L0?', 'c?????.cpf2.npz'))):
    g = f.replace(sys.argv[1], sys.argv[2]); A, B = np.load(f), np.load(g)
    d = [k for k in A.files if k not in ('meta', 'cpf_cpu') and not np.array_equal(A[k], B[k])]
    print(os.path.relpath(f, sys.argv[1]), 'interior', A['cpf_interior'].tolist(), 'differs from the one-pass run in', d[:8])
    if 'F_1_0' in d: print('   F_1_0 late', A['F_1_0'].tolist()[:4], 'one-pass', B['F_1_0'].tolist()[:4])
PY
